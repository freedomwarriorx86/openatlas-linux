Name:           openatlas-anaconda
Version:        1.0.0
Release:        1%{?dist}
Summary:        OpenAtlas installer: classic Anaconda with an OpenAtlas theme
License:        MIT AND GPL-2.0-or-later
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-anaconda-%{version}.tar.gz
BuildArch:      noarch
Requires:       anaconda-gui
Requires:       anaconda-install-env-deps
Requires:       adwaita-icon-theme
Requires:       polkit
Requires:       openatlas-toolkits
Requires:       openatlas-logos
Requires:       livesys-scripts
# both ship liveinst.desktop; anaconda-live would also bring in the web interface
Conflicts:      anaconda-live

%description
Starts Fedora's classic graphical installer on OpenAtlas live images, with an
OpenAtlas profile, theme and a Toolkits page. Only needed on live media.

%prep
%setup -q -n openatlas-anaconda

%build

%install
install -Dpm 0644 openatlas.conf %{buildroot}%{_sysconfdir}/anaconda/profile.d/openatlas.conf
install -Dpm 0644 openatlas.css %{buildroot}%{_datadir}/anaconda/pixmaps/openatlas.css
install -Dpm 0644 90-openatlas.ks %{buildroot}%{_datadir}/anaconda/post-scripts/90-openatlas.ks
install -d %{buildroot}%{_datadir}/anaconda/addons/org_openatlas_toolkits
cp -a addon/. %{buildroot}%{_datadir}/anaconda/addons/org_openatlas_toolkits/
install -Dpm 0755 openatlas-install %{buildroot}%{_bindir}/openatlas-install
# this name, because the installer window identifies itself as "liveinst"
install -Dpm 0644 liveinst.desktop %{buildroot}%{_datadir}/applications/liveinst.desktop
# live-session hooks for livesys-scripts (removed from installed systems with this package)
install -Dpm 0644 live/livesys-hyprland %{buildroot}%{_libexecdir}/livesys/sessions.d/livesys-hyprland
install -Dpm 0644 live/livesys-session-extra %{buildroot}%{_sharedstatedir}/livesys/livesys-session-extra

%files
%config(noreplace) %{_sysconfdir}/anaconda/profile.d/openatlas.conf
%{_datadir}/anaconda/pixmaps/openatlas.css
%{_datadir}/anaconda/post-scripts/90-openatlas.ks
%{_datadir}/anaconda/addons/org_openatlas_toolkits/
%{_bindir}/openatlas-install
%{_datadir}/applications/liveinst.desktop
%{_libexecdir}/livesys/sessions.d/livesys-hyprland
%{_sharedstatedir}/livesys/livesys-session-extra

%changelog
* Wed Dec 30 2026 OpenAtlas Project - 1.0.0-1
- First version; replaces openatlas-calamares
