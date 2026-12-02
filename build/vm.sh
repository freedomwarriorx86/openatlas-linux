#!/bin/bash
# Run OpenAtlas builds inside the headless Fedora build VM (never on this host).
#
#   build/vm.sh start                 # boot the VM (headless, as your user)
#   build/vm.sh setup                 # install build tools in the VM (once)
#   build/vm.sh rpms [pkg...]         # sync project, build RPMs in the VM
#   build/vm.sh depcheck <edition>
#   build/vm.sh iso <edition>         # build ISO in the VM, copy it to _build/iso-<edition>/
#   build/vm.sh ssh                   # shell in the VM
#   build/vm.sh stop
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
VMDIR=${OPENATLAS_VM_DIR:-$HOME/VMs/openatlas-builder}
SSHOPTS=(-p 2222 -i "$VMDIR/id_builder" -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR)
S() { ssh "${SSHOPTS[@]}" builder@127.0.0.1 "$@"; }
sync_in() {
  rsync -a --delete -e "ssh ${SSHOPTS[*]}" --exclude _build --exclude repo --exclude upstream --exclude .git \
    "$ROOT/" builder@127.0.0.1:openatlas-linux/
}

cmd=${1:?usage: vm.sh start|setup|rpms|depcheck|iso|ssh|stop}; shift || true
case "$cmd" in
  start) "$VMDIR/start.sh"; until S true 2>/dev/null; do sleep 3; done; echo "VM up" ;;
  stop)  S 'sudo systemctl poweroff' || true ;;
  ssh)   S ;;
  setup) sync_in; S 'openatlas-linux/build/native-build.sh setup' ;;
  rpms|depcheck)
         sync_in; S "openatlas-linux/build/native-build.sh $cmd $*"
         [ "$cmd" = depcheck ] && rsync -a -e "ssh ${SSHOPTS[*]}" "builder@127.0.0.1:openatlas-linux/_build/depcheck-$1.txt" "$ROOT/_build/" || true ;;
  iso)   ED=${1:?edition}; sync_in
         S "openatlas-linux/build/native-build.sh iso $ED"
         mkdir -p "$ROOT/_build/iso-$ED"
         rsync -a --progress -e "ssh ${SSHOPTS[*]}" "builder@127.0.0.1:openatlas-linux/_build/iso-$ED/*.iso" \
               "builder@127.0.0.1:openatlas-linux/_build/lmc-$ED.log" "$ROOT/_build/iso-$ED/" ;;
  *) echo "unknown command $cmd" >&2; exit 1 ;;
esac
