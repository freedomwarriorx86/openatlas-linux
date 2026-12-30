Name:           openatlas-kde
Version:        1.0.0
Release:        1%{?dist}
Summary:        OpenAtlas defaults for the KDE Plasma edition
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-kde-%{version}.tar.gz
BuildArch:      noarch
Requires:       plasma-desktop
Requires:       plasma-breeze
Requires:       openatlas-logos
Requires:       openatlas-backgrounds
Requires:       bibata-cursor-themes

%description
New-user defaults for the OpenAtlas KDE edition: Breeze in neutral greys with one
accent colour, a plain bottom panel, and the OpenAtlas wallpaper and cursor.
Everything can be changed in System Settings as usual.

%prep
%setup -q -n openatlas-kde

%build

%install
install -Dpm 0644 OpenAtlasDark.colors %{buildroot}%{_datadir}/color-schemes/OpenAtlasDark.colors
install -d %{buildroot}%{_datadir}/plasma/look-and-feel/org.openatlas.desktop
cp -a lnf/. %{buildroot}%{_datadir}/plasma/look-and-feel/org.openatlas.desktop/
install -Dpm 0644 kdeglobals %{buildroot}%{_sysconfdir}/xdg/kdeglobals
install -Dpm 0644 kcminputrc %{buildroot}%{_sysconfdir}/xdg/kcminputrc
# text for KDE's Welcome Center
install -Dpm 0644 intro-customization.desktop %{buildroot}%{_datadir}/plasma/plasma-welcome/intro-customization.desktop

%files
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals
%config(noreplace) %{_sysconfdir}/xdg/kcminputrc
%{_datadir}/color-schemes/OpenAtlasDark.colors
%{_datadir}/plasma/look-and-feel/org.openatlas.desktop/
%{_datadir}/plasma/plasma-welcome/intro-customization.desktop

%changelog
* Wed Dec 30 2026 OpenAtlas Project - 1.0.0-1
- First version
