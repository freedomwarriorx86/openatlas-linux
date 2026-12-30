Name:           openatlas-backgrounds
Version:        1.0.0
Release:        3%{?dist}
Summary:        OpenAtlas desktop wallpapers
License:        LicenseRef-NASA-Public-Domain AND CC-BY-4.0
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-backgrounds-%{version}.tar.gz
BuildRequires:  libjxl-utils
BuildArch:      noarch

%description
Space wallpapers for OpenAtlas, with metadata for GNOME, KDE Plasma and XFCE.

%package compat
Summary:        OpenAtlas wallpaper under the generic "default" file names
Requires:       %{name} = %{version}-%{release}
Provides:       desktop-backgrounds-compat = 99:%{version}-%{release}
Provides:       system-backgrounds-compat = %{version}-%{release}
Provides:       system-backgrounds-kde = %{version}-%{release}
Provides:       system-backgrounds-gnome = %{version}-%{release}
Conflicts:      desktop-backgrounds-compat < 99

%description compat
Provides /usr/share/backgrounds/default.* (used by SDDM, LightDM and other
desktops) pointing at the OpenAtlas wallpaper, in place of Fedora's
trademarked desktop-backgrounds-compat.

%prep
%setup -q -n openatlas-backgrounds

%build
# Fedora's XFCE (xfdesktop) looks for images/default.jxl: make a JPEG XL copy
cjxl src/black-hole.png black-hole.jxl -d 1 --quiet

%install
d=%{buildroot}%{_datadir}/backgrounds/openatlas
install -d $d
install -pm 0644 src/black-hole.png src/cosmic-cliffs.jpg src/saturn-cassini.jpg black-hole.jxl $d/
ln -s black-hole.png $d/default.png

# GNOME
install -d %{buildroot}%{_datadir}/gnome-background-properties
cat > %{buildroot}%{_datadir}/gnome-background-properties/openatlas.xml <<EOF2
<?xml version="1.0"?>
<!DOCTYPE wallpapers SYSTEM "gnome-wp-list.dtd">
<wallpapers>
  <wallpaper deleted="false"><name>OpenAtlas Black Hole</name>
    <filename>%{_datadir}/backgrounds/openatlas/black-hole.png</filename>
    <options>zoom</options><shade_type>solid</shade_type><pcolor>#000000</pcolor></wallpaper>
  <wallpaper deleted="false"><name>OpenAtlas Cosmic Cliffs</name>
    <filename>%{_datadir}/backgrounds/openatlas/cosmic-cliffs.jpg</filename>
    <options>zoom</options><shade_type>solid</shade_type><pcolor>#000000</pcolor></wallpaper>
</wallpapers>
EOF2

# KDE Plasma: one package per wallpaper
for w in black-hole:png cosmic-cliffs:jpg; do
  n=${w%%:*}; e=${w##*:}
  k=%{buildroot}%{_datadir}/wallpapers/OpenAtlas-$n
  install -d $k/contents/images
  ln -s ../../../../backgrounds/openatlas/$n.$e $k/contents/images/1920x1080.$e
  cat > $k/metadata.json <<EOF2
{ "KPlugin": { "Id": "OpenAtlas-$n", "Name": "OpenAtlas $n", "License": "see %{_datadir}/doc/openatlas-backgrounds/CREDITS" } }
EOF2
done

# generic default names (compat subpackage)
b=%{buildroot}%{_datadir}/backgrounds
install -d $b/images
for n in default default-dark images/default images/default-5_4 images/default-16_9 images/default-16_10; do
  ln -s %{_datadir}/backgrounds/openatlas/black-hole.png $b/$n.png
done
for n in images/default images/default-dark; do
  ln -s %{_datadir}/backgrounds/openatlas/black-hole.jxl $b/$n.jxl
done
# KDE's default wallpaper package name (kde-settings expects wallpapers/Default)
ln -s OpenAtlas-black-hole %{buildroot}%{_datadir}/wallpapers/Default
cat > $b/default.xml <<EOF2
<background>
  <static><duration>8640000.0</duration><file>%{_datadir}/backgrounds/openatlas/black-hole.png</file></static>
</background>
EOF2

%files compat
%dir %{_datadir}/backgrounds/images
%{_datadir}/backgrounds/images/default*
%{_datadir}/backgrounds/default.png
%{_datadir}/backgrounds/default-dark.png
%{_datadir}/backgrounds/default.xml
%{_datadir}/wallpapers/Default

%files
%doc src/CREDITS
%{_datadir}/backgrounds/openatlas/
%{_datadir}/gnome-background-properties/openatlas.xml
%{_datadir}/wallpapers/OpenAtlas-*/
%exclude %{_datadir}/wallpapers/Default

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
