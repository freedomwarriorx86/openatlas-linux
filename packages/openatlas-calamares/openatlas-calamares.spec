Name:           openatlas-calamares
Version:        1.0.0
Release:        5%{?dist}
Summary:        OpenAtlas installer configuration and branding for Calamares
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-calamares-%{version}.tar.gz
BuildArch:      noarch
Requires:       calamares >= 3.3
Requires:       openatlas-toolkits
Requires:       openatlas-fonts
Requires:       openatlas-logos
Requires:       livesys-scripts
Requires:       libnotify

%description
Settings, the Toolkits and Software-freedom pages, slideshow and space theme for
the OpenAtlas graphical installer (Calamares). Only needed on live media.

%prep
%setup -q -n openatlas-calamares

%build

%install
install -d %{buildroot}%{_sysconfdir}/calamares/modules
install -pm 0644 etc/settings.conf %{buildroot}%{_sysconfdir}/calamares/settings.conf
install -pm 0644 etc/modules/*.conf %{buildroot}%{_sysconfdir}/calamares/modules/
b=%{buildroot}%{_datadir}/calamares/branding/openatlas
install -d $b
install -pm 0644 branding/openatlas/* $b/
sed -i 's/@VERSION@/%{?fedora}%{!?fedora:45}/g' $b/branding.desc
install -Dpm 0644 install-openatlas.desktop %{buildroot}%{_datadir}/applications/install-openatlas.desktop
install -Dpm 0755 openatlas-install %{buildroot}%{_bindir}/openatlas-install
install -Dpm 0755 fix-boot-entries %{buildroot}%{_libexecdir}/openatlas/fix-boot-entries
# live-session hooks for livesys-scripts (removed from installed systems with this package)
install -Dpm 0644 live/livesys-hyprland %{buildroot}%{_libexecdir}/livesys/sessions.d/livesys-hyprland
install -Dpm 0644 live/livesys-session-extra %{buildroot}%{_sharedstatedir}/livesys/livesys-session-extra

%files
%config(noreplace) %{_sysconfdir}/calamares/settings.conf
%config(noreplace) %{_sysconfdir}/calamares/modules/*.conf
%{_datadir}/calamares/branding/openatlas/
%{_datadir}/applications/install-openatlas.desktop
%{_bindir}/openatlas-install
%{_libexecdir}/openatlas/fix-boot-entries
%{_libexecdir}/livesys/sessions.d/livesys-hyprland
%{_sharedstatedir}/livesys/livesys-session-extra

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
