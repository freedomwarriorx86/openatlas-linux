Name:           openatlas-plymouth
Version:        1.0.0
Release:        2%{?dist}
Summary:        OpenAtlas boot splash (Plymouth theme)
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas.plymouth
Source1:        openatlas.script
Source2:        ring.png
Source3:        planet.png
Source4:        wordmark.png
Source5:        dot.png
BuildArch:      noarch
Requires:       plymouth-plugin-script
Requires:       plymouth-plugin-label
Requires:       plymouth-scripts
Requires(post): plymouth-scripts

%description
OpenAtlas boot splash: the logo completes itself as the computer boots. The amber
planet draws its orbit around the OpenAtlas ring as boot progresses, on the OpenAtlas
deep-space background. Handles disk-encryption passwords and boot messages.

%prep

%build

%install
d=%{buildroot}%{_datadir}/plymouth/themes/openatlas
install -d $d
install -pm 0644 %{SOURCE0} %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} $d/

%post
if [ $1 -eq 1 ]; then
  %{_sbindir}/plymouth-set-default-theme openatlas || :
fi

%postun
if [ $1 -eq 0 ] && [ "$(%{_sbindir}/plymouth-set-default-theme)" = openatlas ]; then
  %{_sbindir}/plymouth-set-default-theme --reset || :
fi

%files
%{_datadir}/plymouth/themes/openatlas/

%changelog
* Fri Dec 11 2026 OpenAtlas Project - 1.0.0-2
- Script theme: the planet draws its orbit with boot progress; no clipping; password prompt

* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
