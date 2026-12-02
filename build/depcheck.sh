#!/bin/bash
# Resolve an edition's full package set with dnf (no install) to catch
# dependency problems before a long ISO build.
#   build/depcheck.sh hyprland
set -euo pipefail
ED=${1:?usage: depcheck.sh hyprland|kde|xfce|gnome}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
ENGINE=${ENGINE:-$(command -v podman || command -v docker)}
"$ENGINE" run --rm -v "$ROOT:/work:Z" openatlas-builder:45 bash -euo pipefail -c "
cd /work/kickstarts
ksflatten -c openatlas-$ED.ks -o /tmp/flat.ks 2>/dev/null
python3 - > /tmp/args <<'PY'
from pykickstart.parser import KickstartParser
from pykickstart.version import makeVersion
p = KickstartParser(makeVersion()); p.readKickstart('/tmp/flat.ks')
pk = p.handler.packages
inc = ['@' + g.name for g in pk.groupList] + list(pk.packageList)
exc = list(pk.excludedList)
print(' '.join(inc)); print(' '.join('--exclude=' + e for e in exc))
PY
inc=\$(sed -n 1p /tmp/args); exc=\$(sed -n 2p /tmp/args)
cat > /tmp/extra.repo <<REPO
[fedora]
name=fedora
metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-45&arch=x86_64
gpgcheck=0
[updates]
name=updates
metalink=https://mirrors.fedoraproject.org/metalink?repo=updates-released-f45&arch=x86_64
gpgcheck=0
[openatlas]
name=openatlas
baseurl=file:///work/repo
gpgcheck=0
[hyprland]
name=hyprland
baseurl=https://download.copr.fedorainfracloud.org/results/sdegler/hyprland/fedora-45-x86_64/
gpgcheck=0
REPO
dnf --installroot=/tmp/root --releasever=45 --use-host-config --setopt=reposdir=/tmp \
    --setopt=install_weak_deps=True -y --assumeno \$exc install \$inc 2>&1 | tee /work/_build/depcheck-$ED.txt | tail -5 || true
"
