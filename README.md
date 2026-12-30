# OpenAtlas Linux

A free (as in freedom) Fedora-based distribution for developers and gamers.
Space-themed, no corporate affiliation, built on Fedora 45.

**Status:** in development, with no public download yet. [Project page](https://freedomwarriorx86.github.io/openatlas-site/linux/)

![The OpenAtlas KDE Plasma desktop, running live from the installer image](docs/desktop.jpg)

| Edition   | Desktop                                   | Login screen        |
|-----------|-------------------------------------------|---------------------|
| KDE       | KDE Plasma, Breeze in neutral greys (flagship) | Plasma Login Manager |
| XFCE      | XFCE                                      | LightDM             |
| GNOME     | GNOME, dark + teal accent                 | GDM                 |
| Hyprland  | Paused for now, see [Credits](#credits)   | SDDM, OpenAtlas theme |

Every edition uses the same graphical installer: Fedora's classic Anaconda, where
everything is on one menu, with an OpenAtlas theme and one extra page:

- **Toolkits**: optional bundles (Gaming, Development, Creative, Science & Space,
  Virtualization, Office, Multimedia, NVIDIA driver). They install on first boot
  when the computer is online. "Also allow proprietary apps" (Steam, Discord, the
  NVIDIA driver) is off by default. OpenAtlas itself is always 100% free software.

![The installer's main menu](docs/installer.jpg)

After installation: run `atlas-toolkit list`, `atlas-toolkit install gaming` or
open the **OpenAtlas Toolkits** app.

## Repository layout

```
branding/          logo SVG, fonts, render.py -> branding/out/ (all raster art)
packages/          one directory + .spec per RPM
  openatlas-release       os-release, dnf repo for OpenAtlas + Hyprland Copr
  openatlas-logos         replaces fedora-logos (generic-logos layout + our art)
  openatlas-backgrounds   NASA / ESA-Webb wallpapers (see CREDITS)
  openatlas-fonts         Unbounded, Big Shoulders Stencil, Doto, Departure Mono (OFL)
  openatlas-plymouth      boot splash
  openatlas-sddm-theme    login screen (based on sddm-astronaut-theme, GPL-3)
  bibata-cursor-themes    cursor theme (not in Fedora)
  openatlas-hyprland      the Hyprland desktop (paused, see its CREDITS.md)
  openatlas-toolkits      atlas-toolkit CLI/GUI, toolkit definitions, first-boot service
  openatlas-kde           KDE Plasma defaults: colours, panel, cursor
  openatlas-anaconda      installer: profile, theme, Toolkits page, live-session hooks
kickstarts/        openatlas-base.ks + one per edition
build/             vm.sh (host side), native-build.sh (inside the VM), test-vm.sh
```

## Building

Builds run **only inside a Fedora 45 build VM**, never on your own machine:
livemedia-creator installs packages whose scripts talk to the running kernel
(for example, loading an SELinux policy).

```sh
build/vm.sh start                  # headless Fedora 45 VM (~/VMs/openatlas-builder)
build/vm.sh setup                  # once: build tools inside the VM
build/vm.sh rpms                   # build all packages -> VM repo
build/vm.sh depcheck kde           # resolve an edition's packages (fast)
build/vm.sh iso kde                # build ISO in the VM, copy to _build/iso-kde/
build/test-vm.sh kde               # boot the ISO in QEMU (UEFI) with a blank disk
```

Inside the VM the work is done by `build/native-build.sh`.

Changing art: edit `branding/render.py`, run `python3 branding/render.py`, commit
`branding/out/`. Changing toolkits: edit `packages/openatlas-toolkits/toolkits/*.toolkit`;
the installer page and the app read them directly.

## Trademarks and licences

OpenAtlas is *based on* Fedora but is not Fedora: Fedora's trademarked release and
logo packages are replaced by `openatlas-release` (forked from `generic-release`)
and `openatlas-logos`. OpenAtlas packaging is MIT (see [LICENSE](LICENSE)); bundled art and fonts keep
their own licences (see each package). The Hyprland configuration is partly based on
work by cviper13 and is not fully covered by MIT: see
[its credits](packages/openatlas-hyprland/CREDITS.md).

## Credits

The Hyprland desktop grew out of [cviper13's dotfiles](https://github.com/cviper13/dotfiles).
Thank you! [What came from where](packages/openatlas-hyprland/CREDITS.md).

## Testing

```sh
build/smoke-vm.sh kde                 # boot an ISO headlessly, save screenshots to _build/
build/install-test.sh hyprland        # unattended install test; written for Hyprland, needs adapting for KDE
build/build-editions.sh kde xfce      # build several editions and boot-test each
```

All of these run QEMU with no window and need no root.

## Roadmap

- [x] First ISO build + VM boot test of every edition (Hyprland, KDE, XFCE, GNOME)
- [x] Hyprland edition installs end to end and boots on its own
- [x] First-login Welcome window; Toolkits as a real GTK window
- [ ] Install-test the KDE edition (flagship), then XFCE and GNOME
- [ ] Test on real hardware
- [ ] Publish packages on Copr (set `COPR_OWNER`; `@OWNER@` in openatlas.repo)
- [ ] OpenAtlas Atomic (bootc image on Fedora Atomic)
- [ ] OpenAtlas Edu (smartboards, teachers)
- [ ] Bring back the Hyprland edition
