# OpenAtlas Linux

A free (as in freedom) Fedora-based distribution for developers and gamers.
Space-themed, no corporate affiliation, built on Fedora 45.

**Status:** in development, with no public download yet. [Project page](https://freedomwarriorx86.github.io/openatlas-site/linux/)

![The OpenAtlas Hyprland desktop](docs/desktop.jpg)

| Edition   | Desktop                                   | Login screen        |
|-----------|-------------------------------------------|---------------------|
| Hyprland  | The OpenAtlas Hyprland desktop (flagship) | SDDM, OpenAtlas theme |
| KDE       | KDE Plasma, Breeze Dark                   | SDDM, OpenAtlas theme |
| XFCE      | XFCE                                      | LightDM             |
| GNOME     | GNOME, dark + teal accent                 | GDM                 |

Every edition uses the same graphical installer (Calamares) with two extra pages:

- **Toolkits**: optional bundles (Gaming, Development, Creative, Science & Space,
  Virtualization, Office, Multimedia, NVIDIA driver). They install on first boot
  when the computer is online.
- **Software freedom**: "free software only" (the default) or "also allow
  proprietary apps" (Steam, Discord, the NVIDIA driver). OpenAtlas itself is
  always 100% free software; proprietary parts are opt-in and clearly labelled.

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
  openatlas-hyprland      the Hyprland desktop: configs in /etc/skel + dependencies
  openatlas-toolkits      atlas-toolkit CLI/GUI, toolkit definitions, first-boot service
  openatlas-calamares     installer settings, toolkit pages, branding, live-session hooks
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
build/vm.sh depcheck hyprland      # resolve an edition's packages (fast)
build/vm.sh iso hyprland           # build ISO in the VM, copy to _build/iso-hyprland/
build/test-vm.sh hyprland          # boot the ISO in QEMU (UEFI) with a blank disk
```

Inside the VM the work is done by `build/native-build.sh`.

Changing art: edit `branding/render.py`, run `python3 branding/render.py`, commit
`branding/out/`. Changing toolkits: edit `packages/openatlas-toolkits/toolkits/*.toolkit`,
then run `packages/openatlas-calamares/gen-toolkit-pages.py` to refresh the installer pages.

## Trademarks and licences

OpenAtlas is *based on* Fedora but is not Fedora: Fedora's trademarked release and
logo packages are replaced by `openatlas-release` (forked from `generic-release`)
and `openatlas-logos`. OpenAtlas packaging is MIT (see [LICENSE](LICENSE)); bundled art and fonts keep
their own licences (see each package).

## Testing

```sh
build/smoke-vm.sh hyprland            # boot an ISO headlessly, save screenshots to _build/
build/install-test.sh hyprland        # unattended install to a blank VM disk, then boot it and log in
build/build-editions.sh hyprland kde  # build several editions and boot-test each
```

All of these run QEMU with no window and need no root.

## Roadmap

- [x] First ISO build + VM boot test of every edition (Hyprland, KDE, XFCE, GNOME)
- [x] Hyprland edition installs end to end and boots on its own
- [x] First-login Welcome window; Toolkits as a real GTK window
- [ ] Install-test the KDE, XFCE and GNOME editions
- [ ] Test on real hardware
- [ ] Publish packages on Copr (set `COPR_OWNER`; `@OWNER@` in openatlas.repo)
- [ ] OpenAtlas Atomic (bootc image on Fedora Atomic)
- [ ] OpenAtlas Edu (smartboards, teachers)
