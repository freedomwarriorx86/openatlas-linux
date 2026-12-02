Name:           bibata-cursor-themes
Version:        2.0.7
Release:        1%{?dist}
Summary:        Bibata cursor themes (Modern Classic, Ice, Amber)
License:        GPL-3.0-only
URL:            https://github.com/ful1e5/Bibata_Cursor
Source0:        %{url}/releases/download/v%{version}/Bibata-Modern-Classic.tar.xz
Source1:        %{url}/releases/download/v%{version}/Bibata-Modern-Ice.tar.xz
Source2:        %{url}/releases/download/v%{version}/Bibata-Modern-Amber.tar.xz
Source3:        https://raw.githubusercontent.com/ful1e5/Bibata_Cursor/v%{version}/LICENSE
BuildArch:      noarch

%description
Open source, compact and material designed cursor set (prebuilt X11 cursors).

%prep
%setup -q -c -T
for s in %{SOURCE0} %{SOURCE1} %{SOURCE2}; do tar xJf $s; done
cp %{SOURCE3} .

%build

%install
install -d %{buildroot}%{_datadir}/icons
cp -a Bibata-Modern-* %{buildroot}%{_datadir}/icons/

%files
%license LICENSE
%{_datadir}/icons/Bibata-Modern-*/

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 2.0.7-1
- Initial package
