Name:           openatlas-welcome
Version:        1.0.0
Release:        2%{?dist}
Summary:        OpenAtlas Welcome: a short first-login guide
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-welcome-%{version}.tar.gz
BuildArch:      noarch
Requires:       python3-gobject
Requires:       gtk4
Requires:       libadwaita
Requires:       openatlas-logos
Requires:       openatlas-fonts

%description
A small window shown on the first login: the desktop's key shortcuts, how to add
software with OpenAtlas Toolkits, and how OpenAtlas handles proprietary software.

%prep
%setup -q -n openatlas-welcome

%build

%install
install -Dpm 0755 openatlas-welcome %{buildroot}%{_bindir}/openatlas-welcome
install -Dpm 0644 openatlas-welcome.desktop %{buildroot}%{_datadir}/applications/openatlas-welcome.desktop
install -Dpm 0644 openatlas-welcome-autostart.desktop %{buildroot}%{_sysconfdir}/xdg/autostart/openatlas-welcome.desktop

%files
%{_bindir}/openatlas-welcome
%{_datadir}/applications/openatlas-welcome.desktop
%config(noreplace) %{_sysconfdir}/xdg/autostart/openatlas-welcome.desktop

%changelog
* Thu Dec 10 2026 OpenAtlas Project - 1.0.0-1
- First version
