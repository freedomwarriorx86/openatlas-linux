Name:           openatlas-welcome
Version:        1.0.0
Release:        3%{?dist}
Summary:        OpenAtlas Welcome: a short first-login guide
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-welcome-%{version}.tar.gz
BuildArch:      noarch
Requires:       python3-gobject
Requires:       gtk4
Requires:       libadwaita
Requires:       openatlas-logos

%description
A small window shown on the first login: the desktop's key shortcuts, how to add
software with OpenAtlas Toolkits, and how OpenAtlas handles proprietary software.

%prep
%setup -q -n openatlas-welcome

%build

%install
install -Dpm 0755 openatlas-welcome %{buildroot}%{_bindir}/openatlas-welcome
install -Dpm 0644 org.openatlas.Welcome.desktop %{buildroot}%{_datadir}/applications/org.openatlas.Welcome.desktop
install -Dpm 0644 openatlas-welcome-autostart.desktop %{buildroot}%{_sysconfdir}/xdg/autostart/openatlas-welcome.desktop

%files
%{_bindir}/openatlas-welcome
%{_datadir}/applications/org.openatlas.Welcome.desktop
%config(noreplace) %{_sysconfdir}/xdg/autostart/openatlas-welcome.desktop

%changelog
* Wed Dec 30 2026 OpenAtlas Project - 1.0.0-3
- Plain look with a normal title bar; leave the first login on KDE to its Welcome Center

* Thu Dec 10 2026 OpenAtlas Project - 1.0.0-1
- First version
