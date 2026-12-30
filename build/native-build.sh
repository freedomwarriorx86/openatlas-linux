#!/bin/bash
# Build OpenAtlas RPMs and ISOs directly on a Fedora 45 machine (the build VM).
# Never run this on your own computer: livemedia-creator installs packages
# whose scriptlets talk to the running kernel (e.g. SELinux policy loads).
#
#   build/native-build.sh setup            # install build tools (once)
#   build/native-build.sh rpms [pkg...]    # -> repo/
#   build/native-build.sh iso <edition>    # -> _build/iso-<edition>/*.iso
#   build/native-build.sh depcheck <edition>
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
VER=45
grep -q '^ID=fedora' /etc/os-release || { echo "refusing: not a Fedora build machine" >&2; exit 1; }

# openatlas-hyprland is paused: build it by name (rpms openatlas-hyprland)
ALL=(openatlas-release openatlas-fonts openatlas-backgrounds openatlas-logos openatlas-plymouth
     bibata-cursor-themes openatlas-sddm-theme openatlas-toolkits openatlas-anaconda openatlas-welcome openatlas-kde openatlas-xfce)

cmd=${1:?usage: native-build.sh setup|rpms|iso|depcheck}; shift

case "$cmd" in
setup)
  sudo dnf -y install rpm-build rpmdevtools dnf-plugins-core createrepo_c lorax lorax-lmc-novirt \
       pykickstart anaconda-tui make fdupes kf6-rpm-macros libicns-utils systemd-rpm-macros \
       plymouth-theme-spinner python3 git rsync
  # lorax --no-virt needs SELinux permissive on the build machine (this VM only)
  sudo setenforce 0
  sudo sed -i 's/^SELINUX=enforcing/SELINUX=permissive/' /etc/selinux/config
  ;;

rpms)
  PKGS=("${@:-${ALL[@]}}")
  SRC=~/rpmbuild/SOURCES; mkdir -p "$SRC" "$ROOT/repo/SRPMS"
  tarpkg() { local n=$1 v=$2; shift 2; tar -C "$ROOT/packages" -czf "$SRC/$n-$v.tar.gz" "${@/#/$n/}"; }
  tarpkg openatlas-fonts       1.0.0 src openatlas-fonts.spec
  tarpkg openatlas-backgrounds 1.0.0 src openatlas-backgrounds.spec
  tarpkg openatlas-hyprland    1.0.0 skel sddm openatlas-apply-hyprland waybar-logo.png openatlas-hyprland.spec
  tarpkg openatlas-toolkits    1.0.0 atlas-toolkit atlas-toolkit-gtk openatlas-toolkits.svg toolkits atlas-toolkit.desktop \
                                     openatlas-toolkits-firstboot.service 90-openatlas-toolkits.preset openatlas-toolkits.spec
  tarpkg openatlas-xfce        1.0.0 skel openatlas-xfce.spec
  tarpkg openatlas-welcome     1.0.0 openatlas-welcome org.openatlas.Welcome.desktop openatlas-welcome-autostart.desktop openatlas-welcome.spec
  tarpkg openatlas-anaconda    1.0.0 addon live openatlas.conf openatlas.css openatlas-install liveinst.desktop openatlas-post.ks openatlas-anaconda.spec
  tarpkg openatlas-kde         1.0.0 lnf OpenAtlasDark.colors kdeglobals kcminputrc intro-customization.desktop openatlas-kde.spec
  tar -C "$ROOT/branding" -czf "$SRC/openatlas-branding-1.0.0.tar.gz" out
  for d in "$ROOT"/packages/*/; do find "$d" -maxdepth 1 -type f ! -name '*.spec' -exec cp {} "$SRC/" \; ; done
  for p in "${PKGS[@]}"; do
    spec="$ROOT/packages/$p/$p.spec"
    echo "=== $p"
    spectool -g -C "$SRC" "$spec" >/dev/null
    sudo dnf -y -q builddep "$spec"
    rpmbuild -ba --quiet --define "openatlas_copr_owner ${COPR_OWNER:-openatlas}" "$spec"
  done
  cp ~/rpmbuild/RPMS/*/*.rpm "$ROOT/repo/"
  cp ~/rpmbuild/SRPMS/*.rpm "$ROOT/repo/SRPMS/"
  createrepo_c -q --update "$ROOT/repo"
  ls "$ROOT/repo"/*.rpm
  ;;

depcheck|iso)
  ED=${1:?edition: hyprland|kde|xfce|gnome}
  mkdir -p "$ROOT/_build"
  # kickstarts expect the local repo at /work/repo
  sudo mkdir -p /work && sudo ln -sfn "$ROOT/repo" /work/repo
  ksflatten -c "$ROOT/kickstarts/openatlas-$ED.ks" -o "$ROOT/_build/flat-$ED.ks" 2>/dev/null
  if [ "$cmd" = depcheck ]; then
    read -r inc exc < <(python3 - "$ROOT/_build/flat-$ED.ks" <<'PY'
import sys
from pykickstart.parser import KickstartParser
from pykickstart.version import makeVersion
p = KickstartParser(makeVersion()); p.readKickstart(sys.argv[1]); k = p.handler.packages
print(",".join(['@' + g.name for g in k.groupList] + list(k.packageList)), ",".join(k.excludedList))
PY
)
    cat > /tmp/oa-repos.repo <<REPO
[fedora]
name=fedora
metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-$VER&arch=x86_64
[updates]
name=updates
metalink=https://mirrors.fedoraproject.org/metalink?repo=updates-released-f$VER&arch=x86_64
[openatlas]
name=openatlas
baseurl=file:///work/repo
gpgcheck=0
[hyprland]
name=hyprland
baseurl=https://download.copr.fedorainfracloud.org/results/sdegler/hyprland/fedora-$VER-x86_64/
gpgcheck=0
REPO
    sudo dnf --installroot=/tmp/oa-root --releasever=$VER --use-host-config --setopt=reposdir=/tmp \
      --setopt=install_weak_deps=True --assumeno --exclude="$exc" install ${inc//,/ } \
      2>&1 | tee "$ROOT/_build/depcheck-$ED.txt" | grep -E 'Problem|nothing provides|Installing:|Transaction Summary' -A2 | head -40 || true
  else
    sudo rm -rf "$ROOT/_build/iso-$ED"
    # --no-virt runs Anaconda inside this VM: a shutdown/poweroff/reboot directive
    # would power the build VM off at "Finalizing installation". Drop it.
    sed -i -E '/^(shutdown|poweroff|halt|reboot)\b/d' "$ROOT/_build/flat-$ED.ks"
    # Without a shutdown directive, Anaconda finishes and then waits for Enter on its stdin
    # (a pipe from livemedia-creator). Answer it once the log says the install is done.
    ( while sleep 15; do
        pgrep -x livemedia-creat >/dev/null || pgrep -f livemedia-creator >/dev/null || break
        if sudo grep -q "The installation has finished" /tmp/anaconda.log 2>/dev/null; then
          for pid in $(pgrep -f "sbin/anaconda --kickstart"); do echo | sudo tee /proc/$pid/fd/0 >/dev/null 2>&1; done
        fi
      done ) &
    sudo livemedia-creator --make-iso --no-virt --iso-only \
      --ks "$ROOT/_build/flat-$ED.ks" --resultdir "$ROOT/_build/iso-$ED" \
      --project OpenAtlas --releasever $VER --volid "OpenAtlas-${ED^}-$VER" \
      --iso-name "OpenAtlas-$ED-$VER-x86_64.iso" --logfile "$ROOT/_build/lmc-$ED.log"
    sudo chown -R "$(id -u):$(id -g)" "$ROOT/_build"
    # The live boot menu defaults to "Test this media", which needs a checksum in the ISO.
    command -v implantisomd5 >/dev/null || sudo dnf -y install isomd5sum
    implantisomd5 --force "$ROOT/_build/iso-$ED"/*.iso
    ls -lh "$ROOT/_build/iso-$ED"/*.iso
  fi
  ;;
esac
