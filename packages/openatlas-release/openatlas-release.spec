# OpenAtlas release identity. Forked from Fedora's generic-release, which exists
# precisely so remixes can drop the Fedora trademark.
%global release_name Event Horizon
%global dist_version %{?fedora}%{!?fedora:45}
%global copr_owner %{?openatlas_copr_owner}%{!?openatlas_copr_owner:openatlas}

Name:           openatlas-release
Version:        %{dist_version}
Release:        1
Summary:        OpenAtlas release files
License:        MIT
URL:            https://github.com/freedomwarriorx86/openatlas-linux
Source0:        LICENSE
Source1:        openatlas.repo
BuildArch:      noarch

Provides:       system-release
Provides:       system-release(%{version})
Provides:       openatlas-release-identity = %{version}-%{release}
Conflicts:      system-release
Conflicts:      fedora-release
Conflicts:      fedora-release-identity
Conflicts:      generic-release
Requires:       openatlas-release-common = %{version}-%{release}
Requires:       distribution-systemd-presets

%description
Release files that identify the system as OpenAtlas, a free (as in freedom)
Fedora-based distribution for developers and gamers.

%package common
Summary:        OpenAtlas release files common to all desktops
Requires:       fedora-repos(%{version})
Conflicts:      fedora-release-common
Conflicts:      generic-release-common
Requires:       openatlas-release = %{version}-%{release}

%description common
Release files common to all OpenAtlas desktops, plus the OpenAtlas package
repository definition.

%prep
%build

%install
install -d %{buildroot}%{_prefix}/lib %{buildroot}%{_sysconfdir}
echo "OpenAtlas release %{version} (%{release_name})" > %{buildroot}%{_prefix}/lib/fedora-release
echo "cpe:/o:openatlas:openatlas:%{version}" > %{buildroot}%{_prefix}/lib/system-release-cpe
ln -s ../usr/lib/fedora-release %{buildroot}%{_sysconfdir}/fedora-release
ln -s ../usr/lib/system-release-cpe %{buildroot}%{_sysconfdir}/system-release-cpe
ln -s fedora-release %{buildroot}%{_sysconfdir}/redhat-release
ln -s fedora-release %{buildroot}%{_sysconfdir}/system-release

cat > %{buildroot}%{_prefix}/lib/os-release <<OSR
NAME="OpenAtlas"
VERSION="%{dist_version} (%{release_name})"
ID=openatlas
ID_LIKE=fedora
VERSION_ID=%{dist_version}
PLATFORM_ID="platform:f%{dist_version}"
PRETTY_NAME="OpenAtlas %{dist_version} (%{release_name})"
ANSI_COLOR="38;2;94;234;212"
LOGO=openatlas-logo-icon
CPE_NAME="cpe:/o:openatlas:openatlas:%{dist_version}"
HOME_URL="https://github.com/freedomwarriorx86/openatlas-linux"
BUG_REPORT_URL="https://github.com/freedomwarriorx86/openatlas-linux/issues"
OSR
ln -s ../usr/lib/os-release %{buildroot}%{_sysconfdir}/os-release

printf '\\S\nKernel \\r on \\m (\\l)\n\n' > %{buildroot}%{_prefix}/lib/issue
printf '\\S\nKernel \\r on \\m (\\l)\n' > %{buildroot}%{_prefix}/lib/issue.net
ln -s ../usr/lib/issue %{buildroot}%{_sysconfdir}/issue
ln -s ../usr/lib/issue.net %{buildroot}%{_sysconfdir}/issue.net

install -d %{buildroot}%{_rpmconfigdir}/macros.d
cat > %{buildroot}%{_rpmconfigdir}/macros.d/macros.dist <<EOF2
# dist macros.
%%fedora                %{dist_version}
%%openatlas             %{dist_version}
%%dist                %%{?distprefix}.fc%{dist_version}%%{?with_bootstrap:~bootstrap}
%%fc%{dist_version}                1
EOF2

install -d %{buildroot}%{_datadir}/dnf5/libdnf.conf.d
cat > %{buildroot}%{_datadir}/dnf5/libdnf.conf.d/20-defaults.conf <<EOF2
[main]
allow_vendor_change=False
best=False
pkg_gpgcheck=True
skip_if_unavailable=True
EOF2
install -d %{buildroot}%{_datadir}/dnf5/vendors.d
cat > %{buildroot}%{_datadir}/dnf5/vendors.d/allow-cmdline.conf <<EOF2
version = '1.1'

[[incoming_packages]]
filters = [
  { filter = 'cmdline_repo', value = 'true' }
]
EOF2
install -d %{buildroot}%{_datadir}/dnf/plugins
cat > %{buildroot}%{_datadir}/dnf/plugins/copr.vendor.conf <<EOF2
[main]
distribution = fedora
releasever = %{dist_version}
EOF2

install -d %{buildroot}%{_sysconfdir}/yum.repos.d
sed 's/@OWNER@/%{copr_owner}/g' %{SOURCE1} > %{buildroot}%{_sysconfdir}/yum.repos.d/openatlas.repo

mkdir -p licenses && install -pm 0644 %{SOURCE0} licenses/LICENSE

%files
%{_prefix}/lib/os-release

%files common
%license licenses/LICENSE
%{_prefix}/lib/fedora-release
%{_prefix}/lib/system-release-cpe
%{_sysconfdir}/os-release
%{_sysconfdir}/fedora-release
%{_sysconfdir}/redhat-release
%{_sysconfdir}/system-release
%{_sysconfdir}/system-release-cpe
%attr(0644,root,root) %{_prefix}/lib/issue
%config(noreplace) %{_sysconfdir}/issue
%attr(0644,root,root) %{_prefix}/lib/issue.net
%config(noreplace) %{_sysconfdir}/issue.net
%attr(0644,root,root) %{_rpmconfigdir}/macros.d/macros.dist
%dir %{_datadir}/dnf5
%dir %{_datadir}/dnf5/libdnf.conf.d
%{_datadir}/dnf5/libdnf.conf.d/20-defaults.conf
%dir %{_datadir}/dnf5/vendors.d
%{_datadir}/dnf5/vendors.d/*.conf
%dir %{_datadir}/dnf/plugins
%{_datadir}/dnf/plugins/copr.vendor.conf
%config(noreplace) %{_sysconfdir}/yum.repos.d/openatlas.repo

%changelog
* Wed Dec 02 2026 OpenAtlas Project - 45-1
- Initial OpenAtlas release package, forked from generic-release
