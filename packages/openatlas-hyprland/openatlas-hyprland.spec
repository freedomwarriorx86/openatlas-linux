Name:           openatlas-hyprland
Version:        1.0.0
Release:        5%{?dist}
Summary:        OpenAtlas Hyprland desktop (configs and dependencies)
# Partly based on cviper13/dotfiles, which has no licence file: see CREDITS.md. Not in the default build.
License:        MIT AND LicenseRef-cviper13-dotfiles
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-hyprland-%{version}.tar.gz
BuildArch:      noarch

# compositor stack (sdegler/hyprland Copr, enabled by openatlas-release)
Requires:       hyprland >= 0.57
Requires:       hyprlock
Requires:       hypridle
Requires:       hyprpolkitagent
Requires:       xdg-desktop-portal-hyprland
Requires:       xdg-desktop-portal-gtk
# shell
Requires:       waybar
Requires:       swaybg
Requires:       mako
Requires:       wofi
Requires:       kitty
Requires:       fastfetch
Requires:       btop
# helpers used by keybinds / bar modules
Requires:       grim
Requires:       slurp
Requires:       wl-clipboard
Requires:       brightnessctl
Requires:       playerctl
Requires:       pulseaudio-utils
Requires:       pavucontrol
Requires:       jq
Requires:       NetworkManager-tui
Requires:       bluez
Requires:       gnome-keyring
Requires:       qt6ct
# look
Requires:       openatlas-fonts
Requires:       openatlas-backgrounds >= 1.0.0-3
Requires:       openatlas-logos
Requires:       fontawesome-fonts-all
Requires:       google-noto-emoji-fonts
Recommends:     bibata-cursor-themes

%description
The OpenAtlas Hyprland desktop (paused edition): Hyprland with the OpenAtlas Waybar, HUD lock
screen, idle handling, launcher, notifications and terminal theme. New users
get it from /etc/skel; existing users can run openatlas-apply-hyprland.

%prep
%setup -q -n openatlas-hyprland

%build

%install
mkdir -p %{buildroot}%{_sysconfdir}/skel
cp -a skel/.config %{buildroot}%{_sysconfdir}/skel/
chmod 0755 %{buildroot}%{_sysconfdir}/skel/.config/hypr/scripts/*.sh \
           %{buildroot}%{_sysconfdir}/skel/.config/waybar/*.sh \
           %{buildroot}%{_sysconfdir}/skel/.config/hypr/lockscreen/build.sh
install -Dpm 0755 openatlas-apply-hyprland %{buildroot}%{_bindir}/openatlas-apply-hyprland
install -Dpm 0644 waybar-logo.png %{buildroot}%{_datadir}/openatlas/brand/waybar-logo.png
install -Dpm 0644 sddm/20-openatlas-hyprland.conf %{buildroot}%{_prefix}/lib/sddm/sddm.conf.d/20-openatlas-hyprland.conf

%files
%config(noreplace) %{_sysconfdir}/skel/.config/hypr
%config(noreplace) %{_sysconfdir}/skel/.config/waybar
%config(noreplace) %{_sysconfdir}/skel/.config/fastfetch
%config(noreplace) %{_sysconfdir}/skel/.config/kitty
%config(noreplace) %{_sysconfdir}/skel/.config/mako
%config(noreplace) %{_sysconfdir}/skel/.config/wofi
%{_prefix}/lib/sddm/sddm.conf.d/20-openatlas-hyprland.conf
%{_bindir}/openatlas-apply-hyprland
%{_datadir}/openatlas/brand/waybar-logo.png

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package, from the original OpenAtlas Hyprland setup
