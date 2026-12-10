Name:           openatlas-plymouth
Version:        1.0.0
Release:        1%{?dist}
Summary:        OpenAtlas boot splash (Plymouth theme)
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        openatlas.plymouth
Source1:        watermark.png
BuildArch:      noarch
BuildRequires:  plymouth-theme-spinner
Requires:       plymouth-theme-spinner
Requires:       plymouth-scripts
Requires(post): plymouth-scripts

%description
OpenAtlas boot splash: the Fedora spinner animation with the OpenAtlas mark and
wordmark on the OpenAtlas deep-space background.

%prep

%build

%install
d=%{buildroot}%{_datadir}/plymouth/themes/openatlas
install -d $d
install -pm 0644 %{SOURCE0} $d/openatlas.plymouth
install -pm 0644 %{SOURCE1} $d/watermark.png
# reuse the spinner/throbber frames from plymouth-theme-spinner
for f in %{_datadir}/plymouth/themes/spinner/*.png; do
  b=$(basename $f)
  [ "$b" = watermark.png ] || ln -s ../spinner/$b $d/$b
done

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
* Wed Dec 02 2026 OpenAtlas Project - 1.0.0-1
- Initial package
