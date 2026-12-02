#!/bin/bash
# Build every OpenAtlas RPM inside the Fedora 45 container and publish them as
# a local dnf repo in ./repo (used by the kickstarts as file:///work/repo).
#
#   build/build-rpms.sh              # all packages
#   build/build-rpms.sh openatlas-toolkits openatlas-calamares
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
IMG=openatlas-builder:45
ENGINE=${ENGINE:-$(command -v podman || command -v docker)}

ALL=(openatlas-release openatlas-fonts openatlas-backgrounds openatlas-logos openatlas-plymouth
     bibata-cursor-themes openatlas-sddm-theme openatlas-hyprland openatlas-toolkits openatlas-calamares)
PKGS=("${@:-${ALL[@]}}")

"$ENGINE" build -t "$IMG" -f "$ROOT/build/Containerfile" "$ROOT/build"

# --- source tarballs (one top-level dir named after the package) ---
SRC="$ROOT/_build/SOURCES"; rm -rf "$SRC"; mkdir -p "$SRC"
tarpkg() {  # tarpkg <name> <version> <paths relative to packages/<name>...>
  local n=$1 v=$2; shift 2
  tar -C "$ROOT/packages" --transform "s|^$n|$n|" -czf "$SRC/$n-$v.tar.gz" "${@/#/$n/}"
}
tarpkg openatlas-fonts       1.0.0 src openatlas-fonts.spec
tarpkg openatlas-backgrounds 1.0.0 src openatlas-backgrounds.spec
tarpkg openatlas-hyprland    1.0.0 skel openatlas-apply-hyprland waybar-logo.png openatlas-hyprland.spec
tarpkg openatlas-toolkits    1.0.0 atlas-toolkit toolkits atlas-toolkit.desktop \
                                   openatlas-toolkits-firstboot.service 90-openatlas-toolkits.preset openatlas-toolkits.spec
tarpkg openatlas-calamares   1.0.0 etc branding live install-openatlas.desktop openatlas-calamares.spec
tar -C "$ROOT/branding" -czf "$SRC/openatlas-branding-1.0.0.tar.gz" out
for d in "$ROOT"/packages/*/; do
  find "$d" -maxdepth 1 -type f ! -name '*.spec' -exec cp {} "$SRC/" \;
done

# --- build in the container ---
"$ENGINE" run --rm -v "$ROOT:/work:Z" "$IMG" bash -euo pipefail -c '
  mkdir -p /work/repo ~/rpmbuild/SOURCES
  cp /work/_build/SOURCES/* ~/rpmbuild/SOURCES/
  for p in '"${PKGS[*]}"'; do
    spec=/work/packages/$p/$p.spec
    echo "=== $p ==="
    spectool -g -C ~/rpmbuild/SOURCES "$spec" >/dev/null
    dnf -y builddep "$spec" >/dev/null
    rpmbuild -ba --define "openatlas_copr_owner ${COPR_OWNER:-openatlas}" "$spec"
  done
  cp ~/rpmbuild/RPMS/*/*.rpm /work/repo/
  mkdir -p /work/repo/SRPMS && cp ~/rpmbuild/SRPMS/*.rpm /work/repo/SRPMS/
  createrepo_c --update /work/repo >/dev/null
  echo; ls /work/repo/*.rpm
'
