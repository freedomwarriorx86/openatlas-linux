Name:           openatlas-toolkits
Version:        1.0.0
Release:        3%{?dist}
Summary:        OpenAtlas toolkits: one-step bundles for gaming, development and more
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-toolkits-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  systemd-rpm-macros
Requires:       python3
Requires:       dnf5
Requires:       flatpak
Requires:       python3-gobject
Requires:       gtk4
Requires:       libadwaita
Requires:       zenity
Requires:       polkit
%{?systemd_requires}

%description
atlas-toolkit installs curated bundles of software ("toolkits"): Gaming,
Development, Creative, Science & Space, Virtualization, Office, Multimedia and
the NVIDIA driver. Free software installs directly; proprietary parts are
clearly marked and only installed when the user agrees.

%prep
%setup -q -n openatlas-toolkits

%build

%install
install -Dpm 0755 atlas-toolkit %{buildroot}%{_bindir}/atlas-toolkit
install -Dpm 0755 atlas-toolkit-gtk %{buildroot}%{_bindir}/atlas-toolkit-gtk
install -d %{buildroot}%{_datadir}/openatlas/toolkits
install -pm 0644 toolkits/*.toolkit %{buildroot}%{_datadir}/openatlas/toolkits/
install -Dpm 0644 atlas-toolkit.desktop %{buildroot}%{_datadir}/applications/atlas-toolkit.desktop
install -Dpm 0644 openatlas-toolkits.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/openatlas-toolkits.svg
install -Dpm 0644 openatlas-toolkits-firstboot.service %{buildroot}%{_unitdir}/openatlas-toolkits-firstboot.service
install -Dpm 0644 90-openatlas-toolkits.preset %{buildroot}%{_presetdir}/90-openatlas-toolkits.preset
install -d %{buildroot}%{_sharedstatedir}/openatlas/toolkits

%post
%systemd_post openatlas-toolkits-firstboot.service

%preun
%systemd_preun openatlas-toolkits-firstboot.service

%files
%{_bindir}/atlas-toolkit
%{_bindir}/atlas-toolkit-gtk
%{_datadir}/openatlas/toolkits/
%{_datadir}/applications/atlas-toolkit.desktop
%{_datadir}/icons/hicolor/scalable/apps/openatlas-toolkits.svg
%{_unitdir}/openatlas-toolkits-firstboot.service
%{_presetdir}/90-openatlas-toolkits.preset
%dir %{_sharedstatedir}/openatlas
%dir %{_sharedstatedir}/openatlas/toolkits

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
