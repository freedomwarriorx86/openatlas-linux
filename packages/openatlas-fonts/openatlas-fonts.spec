Name:           openatlas-fonts
Version:        1.0.0
Release:        1%{?dist}
Summary:        Fonts used by the OpenAtlas brand and desktop
License:        OFL-1.1
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas-fonts-%{version}.tar.gz
BuildArch:      noarch
Requires:       fontconfig

%description
Unbounded (wordmark), Big Shoulders Stencil (headings), Doto (dot-matrix
clock) and Departure Mono (readouts and terminal). All SIL Open Font License.

%prep
%setup -q -n openatlas-fonts

%build

%install
install -d %{buildroot}%{_datadir}/fonts/openatlas
install -pm 0644 src/*.ttf src/*.otf %{buildroot}%{_datadir}/fonts/openatlas/

%files
%license src/OFL-*.txt
%{_datadir}/fonts/openatlas/

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
