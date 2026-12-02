# OpenAtlas Linux

A free (as in freedom) Fedora-based distribution for developers and gamers.
Space-themed, no corporate affiliation, built on Fedora 45.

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
build/             Containerfile, build-rpms.sh, build-iso.sh, test-vm.sh
```

## Building

Requires podman (or docker) and root for the ISO step. Everything runs in a
Fedora 45 container.

```sh
build/build-rpms.sh                 # -> repo/ (local dnf repo)
sudo build/build-iso.sh hyprland    # -> _build/iso-hyprland/OpenAtlas-hyprland-45-x86_64.iso
build/test-vm.sh hyprland           # boot it in QEMU (UEFI) with a blank disk
```

Changing art: edit `branding/render.py`, run `python3 branding/render.py`, commit
`branding/out/`. Changing toolkits: edit `packages/openatlas-toolkits/toolkits/*.toolkit`,
then run `packages/openatlas-calamares/gen-toolkit-pages.py` to refresh the installer pages.

## Trademarks and licences

OpenAtlas is *based on* Fedora but is not Fedora: Fedora's trademarked release and
logo packages are replaced by `openatlas-release` (forked from `generic-release`)
and `openatlas-logos`. OpenAtlas packaging is MIT; bundled art and fonts keep
their own licences (see each package).

## Roadmap

- [ ] First ISO build + VM test of every edition
- [ ] Publish packages on Copr (set `COPR_OWNER`), replace `OWNER` URLs
- [ ] OpenAtlas Atomic (bootc image on Fedora Atomic)
- [ ] OpenAtlas Edu (smartboards, teachers)
