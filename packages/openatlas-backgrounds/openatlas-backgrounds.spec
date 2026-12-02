Name:           openatlas-backgrounds
Version:        1.0.0
Release:        1%{?dist}
Summary:        OpenAtlas desktop wallpapers
License:        LicenseRef-NASA-Public-Domain AND CC-BY-4.0
URL:            https://github.com/OWNER/openatlas-linux
Source0:        openatlas-backgrounds-%{version}.tar.gz
BuildArch:      noarch

%description
Space wallpapers for OpenAtlas, with metadata for GNOME, KDE Plasma and XFCE.

%prep
%setup -q -n openatlas-backgrounds

%build

%install
d=%{buildroot}%{_datadir}/backgrounds/openatlas
install -d $d
install -pm 0644 src/black-hole.png src/cosmic-cliffs.jpg $d/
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

%files
%doc src/CREDITS
%{_datadir}/backgrounds/openatlas/
%{_datadir}/gnome-background-properties/openatlas.xml
%{_datadir}/wallpapers/OpenAtlas-*/

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
