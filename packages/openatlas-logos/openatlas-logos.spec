# OpenAtlas logos. Uses Fedora's generic-logos source tree for its file layout
# (so every path other packages look for exists) and overlays OpenAtlas art.
%global gl_version 18.0.0

Name:           openatlas-logos
Version:        1.0.0
Release:        1%{?dist}
Summary:        OpenAtlas icons and pictures
License:        GPL-2.0-only AND MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        https://codeberg.org/fedora-offbrand/generic-logos/archive/generic-logos-%{gl_version}-1.tar.gz#/generic-logos-%{gl_version}.tar.gz
# branding/out from the openatlas-linux repo (make sources)
Source1:        openatlas-branding-%{version}.tar.gz
BuildArch:      noarch

Provides:       system-logos = %{version}-%{release}
Provides:       system-logos-icewm = %{version}-%{release}
Provides:       redhat-logos = %{version}-%{release}
Conflicts:      fedora-logos
Conflicts:      generic-logos
Obsoletes:      generic-logos < 99
BuildRequires:  make
BuildRequires:  fdupes
BuildRequires:  kf6-rpm-macros
BuildRequires:  libicns-utils

%description
OpenAtlas logos and images used by the bootloader, installer, desktop menus
and system tools. Replaces fedora-logos / generic-logos.

%package httpd
Summary:        OpenAtlas "powered by" image for httpd
Provides:       system-logos-httpd = %{version}-%{release}
Provides:       system-logos(httpd-logo-ng)
Conflicts:      fedora-logos-httpd
Conflicts:      generic-logos-httpd

%description httpd
The OpenAtlas "powered by" image used by httpd's default page.

%prep
%setup -q -n generic-logos
tar xzf %{SOURCE1}
# overlay our art onto the generic layout (identical file names / sizes)
cp -a out/logos/. .
cp out/logos/scalable/openatlas-logo-icon.svg pixmaps/fedora-logo-sprite.svg
cp out/logos/scalable/openatlas-logo-icon.svg icons/Fedora/scalable/apps/anaconda.svg
# plymouth "charge" frames stay generic; OpenAtlas ships its own plymouth theme

%build
make

%install
mkdir -p %{buildroot}%{_datadir}/firstboot/themes/generic
install -p -m 644 firstboot/* %{buildroot}%{_datadir}/firstboot/themes/generic

mkdir -p %{buildroot}%{_datadir}/pixmaps/bootloader
install -p -m 644 bootloader/fedora.icns bootloader/fedora.vol bootloader/fedora-media.vol %{buildroot}%{_datadir}/pixmaps/bootloader

mkdir -p %{buildroot}%{_datadir}/pixmaps/splash
install -p -m 644 gnome-splash/* %{buildroot}%{_datadir}/pixmaps/splash

mkdir -p %{buildroot}%{_datadir}/pixmaps
install -p -m 644 pixmaps/* %{buildroot}%{_datadir}/pixmaps

mkdir -p %{buildroot}%{_datadir}/icons/hicolor/scalable/{apps,places} %{buildroot}%{_datadir}/icons/hicolor/48x48/apps
install -p -m 644 icons/Fedora/48x48/apps/* %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/
install -p -m 644 icons/Fedora/scalable/apps/* %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
for n in fedora-logo-icon fedora-logo-sprite start-here openatlas-logo-icon; do
  install -p -m 644 out/logos/scalable/openatlas-logo-icon.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/$n.svg
done
ln -s ../apps/start-here.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/places/start-here.svg
for d in out/icons/*; do
  s=$(basename $d)
  [ -d %{buildroot}%{_datadir}/icons/hicolor/$s/apps ] || mkdir -p %{buildroot}%{_datadir}/icons/hicolor/$s/apps
  install -p -m 644 $d/openatlas-logo-icon.png %{buildroot}%{_datadir}/icons/hicolor/$s/apps/
  ln -sf openatlas-logo-icon.png %{buildroot}%{_datadir}/icons/hicolor/$s/apps/fedora-logo-icon.png
done

mkdir -p %{buildroot}%{_kf6_datadir}/oxygen/48x48/apps/
install -p -m 644 icons/Fedora/48x48/apps/* %{buildroot}%{_kf6_datadir}/oxygen/48x48/apps/

mkdir -p %{buildroot}%{_datadir}/plymouth/themes/charge/
install -p -m 644 plymouth/charge/* %{buildroot}%{_datadir}/plymouth/themes/charge/

(cd anaconda; make DESTDIR=%{buildroot} install)

mkdir -p %{buildroot}%{_datadir}/openatlas/brand
install -p -m 644 out/brand/* %{buildroot}%{_datadir}/openatlas/brand/

%fdupes %{buildroot}/

%files
%license COPYING
%doc README
%{_datadir}/firstboot/themes/*
%{_datadir}/anaconda/boot/*
%{_datadir}/anaconda/pixmaps/*
%{_datadir}/icons/hicolor/*/apps/*
%{_datadir}/icons/hicolor/*/places/*
%{_datadir}/pixmaps/*
%exclude %{_datadir}/pixmaps/poweredby.png
%{_datadir}/plymouth/themes/charge/*
%{_kf6_datadir}/oxygen/
%{_datadir}/openatlas/

%files httpd
%license COPYING
%{_datadir}/pixmaps/poweredby.png

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package: generic-logos layout with OpenAtlas art
