#!/usr/bin/env python3
"""Drive a headless test VM by hand: boot an ISO with a blank disk, take screenshots,
click and type through QEMU's QMP socket. Opens no window and needs no root.

  build/drive-vm.py start hyprland        # boot _build/iso-hyprland/*.iso, blank 40 GB disk
  build/drive-vm.py boot-disk hyprland    # boot the installed disk (no ISO)
  build/drive-vm.py start-keep hyprland   # live ISO with the installed disk kept as it is
  build/drive-vm.py shot out.png
  build/drive-vm.py click X Y [right|double]   # screen pixels of the last screenshot size
  build/drive-vm.py move X Y
  build/drive-vm.py type "some text" [--tr]   (--tr: guest keyboard is Turkish Q)
  build/drive-vm.py key ret | tab | esc | ctrl-alt-t | meta-ret ...
  build/drive-vm.py stop

OA_SSH_PORT=2223 forwards that port to the guest (start sshd there first); OA_VM_RAM=6G sets its memory.
"""
import glob, json, os, socket, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "_build")
SOCK, PID = os.path.join(B, "drive.qmp"), os.path.join(B, "drive.pid")
SIZE = os.path.join(B, "drive.size")
SSH = os.environ.get("OA_SSH_PORT")  # forward this port on 127.0.0.1 to the guest's sshd


def firmware():
    for c, v in (("/usr/share/qemu/ovmf-x86_64-4m-code.bin", "/usr/share/qemu/ovmf-x86_64-4m-vars.bin"),
                 ("/usr/share/OVMF/OVMF_CODE.fd", "/usr/share/OVMF/OVMF_VARS.fd"),
                 ("/usr/share/edk2/ovmf/OVMF_CODE.fd", "/usr/share/edk2/ovmf/OVMF_VARS.fd")):
        if os.path.exists(c):
            return c, v
    sys.exit("no OVMF firmware found")


def start(ed, with_iso=True, fresh=True):
    code, vars_src = firmware()
    disk, vars_ = os.path.join(B, f"install-{ed}.qcow2"), os.path.join(B, f"install-{ed}-vars.fd")
    if with_iso and fresh:
        for f in (disk, vars_):
            if os.path.exists(f):
                os.remove(f)
        subprocess.run(["qemu-img", "create", "-q", "-f", "qcow2", disk, "40G"], check=True)
        subprocess.run(["cp", vars_src, vars_], check=True)
    cmd = ["nice", "-n", "10", "qemu-system-x86_64", "-enable-kvm", "-machine", "q35", "-cpu", "host",
           "-smp", "4", "-m", os.environ.get("OA_VM_RAM", "4G"),
           "-drive", f"if=pflash,format=raw,readonly=on,file={code}", "-drive", f"if=pflash,format=raw,file={vars_}",
           "-drive", f"file={disk},if=virtio", "-device", "virtio-vga", "-device", "qemu-xhci", "-device", "usb-tablet",
           "-device", "usb-kbd", "-display", "none", "-nic", "user,model=virtio-net-pci" + (f",hostfwd=tcp:127.0.0.1:{SSH}-:22" if SSH else ""),
           "-qmp", f"unix:{SOCK},server,nowait", "-daemonize", "-pidfile", PID]
    if with_iso:
        cmd[cmd.index("-display"):cmd.index("-display")] = ["-cdrom", glob.glob(os.path.join(B, f"iso-{ed}", "*.iso"))[0], "-boot", "order=dc"]
    subprocess.run(cmd, check=True)
    print("started")


def qmp(*cmds):
    s = socket.socket(socket.AF_UNIX); s.connect(SOCK); f = s.makefile("rw")
    json.loads(f.readline())
    out = []
    for c in (({"execute": "qmp_capabilities"},) + cmds):
        f.write(json.dumps(c) + "\n"); f.flush()
        while True:
            r = json.loads(f.readline())
            if "return" in r or "error" in r:
                out.append(r); break
    s.close()
    return out[1:]


def screen_size():
    try:
        return tuple(map(int, open(SIZE).read().split()))
    except Exception:
        return (1280, 800)


def abs_events(x, y):
    w, h = screen_size()
    return [{"type": "abs", "data": {"axis": "x", "value": int(x * 32767 / (w - 1))}},
            {"type": "abs", "data": {"axis": "y", "value": int(y * 32767 / (h - 1))}}]


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "start":
        start(a[1])
    elif a[0] == "boot-disk":
        start(a[1], with_iso=False)
    elif a[0] == "start-keep":  # live ISO, but keep the installed disk as it is
        start(a[1], with_iso=True, fresh=False)
    elif a[0] == "stop":
        try:
            os.kill(int(open(PID).read()), 15)
        except Exception as e:
            print(e)
    elif a[0] == "shot":
        out = os.path.abspath(a[1])
        print(qmp({"execute": "screendump", "arguments": {"filename": out, "format": "png"}}))
        try:
            info = subprocess.run(["magick", "identify", "-format", "%w %h", out], capture_output=True, text=True).stdout
            open(SIZE, "w").write(info)
            print("size", info)
        except Exception:
            pass
    elif a[0] in ("click", "move"):
        x, y = float(a[1]), float(a[2])
        ev = abs_events(x, y)
        cmds = [{"execute": "input-send-event", "arguments": {"events": ev}}]
        if a[0] == "click":
            btn = "right" if len(a) > 3 and a[3] == "right" else "left"
            n = 2 if len(a) > 3 and a[3] == "double" else 1
            for _ in range(n):
                cmds.append({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": True, "button": btn}}]}})
                cmds.append({"execute": "input-send-event", "arguments": {"events": [{"type": "btn", "data": {"down": False, "button": btn}}]}})
        print(qmp(*cmds))
    elif a[0] == "type":
        special = {" ": "spc", "-": "minus", ".": "dot", "/": "slash", ",": "comma", "_": ("shift", "minus"),
                   ":": ("shift", "semicolon"), "@": ("shift", "2"), "!": ("shift", "1"), "$": ("shift", "4"),
                   "=": "equal", "+": ("shift", "equal"), "|": ("shift", "backslash"), "\\": "backslash",
                   "&": ("shift", "7"), ">": ("shift", "dot"), "<": ("shift", "comma"), '"': ("shift", "apostrophe"),
                   "'": "apostrophe", "~": ("shift", "grave_accent"), "*": ("shift", "8"), "(": ("shift", "9"),
                   ")": ("shift", "0"), ";": "semicolon", "[": "bracket_left", "]": "bracket_right", "#": ("shift", "3"),
                   "\n": "ret"}
        if len(a) > 2 and a[2] == "--tr":  # the guest uses the Turkish Q layout
            special.update({"/": ("shift", "7"), ".": "slash", "-": "equal", "i": "apostrophe",
                            "*": "minus", ":": ("shift", "slash"), "_": ("shift", "equal")})
        cmds = []
        for ch in a[1]:
            if ch in special:
                k = special[ch]; keys = list(k) if isinstance(k, tuple) else [k]
            elif ch.isupper():
                keys = ["shift", ch.lower()]
            else:
                keys = [ch]
            cmds.append({"execute": "send-key", "arguments": {"keys": [{"type": "qcode", "data": k} for k in keys], "hold-time": 60}})
        for c in cmds:  # one key at a time; batching makes the guest drop or auto-repeat keys
            r = qmp(c)
            if "error" in r[0]:
                sys.exit("key failed: %s %s" % (c, r))
            time.sleep(0.11)
        print("typed", len(a[1]))
    elif a[0] == "key":
        keys = a[1].split("-")
        print(qmp({"execute": "send-key", "arguments": {"keys": [{"type": "qcode", "data": k} for k in keys]}}))
    time.sleep(0.2)


if __name__ == "__main__":
    main()
