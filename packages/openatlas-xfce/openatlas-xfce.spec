Name:           openatlas-xfce
Version:        1.0.0
Release:        2%{?dist}
Summary:        OpenAtlas defaults for the XFCE edition
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-xfce-%{version}.tar.gz
BuildArch:      noarch
Requires:       xfce4-settings
Requires:       greybird-dark-theme
Requires:       greybird-xfwm4-theme
Requires:       openatlas-backgrounds
Requires:       bibata-cursor-themes

%description
New-user defaults for the OpenAtlas XFCE edition: XFCE's own Greybird-dark theme
for apps, panel and window borders, and the OpenAtlas cursor. The wallpaper comes from openatlas-backgrounds.

%prep
%setup -q -n openatlas-xfce

%build

%install
mkdir -p %{buildroot}%{_sysconfdir}/skel
cp -a skel/.config %{buildroot}%{_sysconfdir}/skel/

%files
%config(noreplace) %{_sysconfdir}/skel/.config/xfce4

%changelog
* Thu Dec 10 2026 OpenAtlas Project - 1.0.0-1
- First version
