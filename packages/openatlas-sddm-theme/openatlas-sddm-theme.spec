%global commit abb3163c724935af888ba5ea9ac0c4f22afd8048
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           openatlas-sddm-theme
Version:        1.4^20260918git%{shortcommit}
Release:        1%{?dist}
Summary:        OpenAtlas login screen (SDDM), based on sddm-astronaut-theme
License:        GPL-3.0-or-later
URL:            https://github.com/Keyitdev/sddm-astronaut-theme
Source0:        %{url}/archive/%{commit}/sddm-astronaut-theme-%{commit}.tar.gz
Source1:        openatlas.conf
Source2:        10-openatlas.conf
BuildArch:      noarch
Requires:       sddm >= 0.21
Requires:       qt6-qtsvg
Requires:       qt6-qtvirtualkeyboard
Requires:       qt6-qtmultimedia
Requires:       openatlas-backgrounds
Requires:       openatlas-fonts

%description
The OpenAtlas SDDM login theme: Keyitdev's astronaut theme with the OpenAtlas
palette, fonts and the NASA black-hole background. Upstream's bundled
backgrounds and fonts are not shipped (mixed licensing).

%prep
%autosetup -n sddm-astronaut-theme-%{commit}

%build

%install
t=%{buildroot}%{_datadir}/sddm/themes/openatlas
install -d $t/Themes
cp -a Main.qml Components Assets $t/
install -pm 0644 %{SOURCE1} $t/Themes/openatlas.conf
# brand rule: the "OpenAtlas" wordmark is always Unbounded 600, tracking -0.03em
sed -i '/id:headerTextLabel/a\        font.family: "Unbounded"\n        font.weight: Font.DemiBold\n        font.letterSpacing: -1.2' $t/Components/Clock.qml
# the clock uses Doto (dot-matrix), as on the lock screen and Waybar
sed -i '/id: timeLabel/a\        font.family: "Doto"\n        font.weight: Font.Black' $t/Components/Clock.qml
sed -e 's/^Name=.*/Name=OpenAtlas/' -e 's|^ConfigFile=.*|ConfigFile=Themes/openatlas.conf|' \
    -e '/^Screenshot=/d' metadata.desktop > $t/metadata.desktop
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_prefix}/lib/sddm/sddm.conf.d/10-openatlas.conf

%files
%license LICENSE
%{_datadir}/sddm/themes/openatlas/
%{_prefix}/lib/sddm/sddm.conf.d/10-openatlas.conf

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.4^20260918gitabb3163-1
- Initial package
