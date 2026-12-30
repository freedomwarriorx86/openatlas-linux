%post --nochroot
# Queue the toolkits picked in the installer; they install on first boot when online.
root=${ANA_INSTALL_PATH:-/mnt/sysroot}
if [ -s /run/openatlas/toolkits ]; then
    { read -r names; read -r nonfree; } < /run/openatlas/toolkits
    chroot "$root" /usr/bin/atlas-toolkit queue --from-installer "$names" "$nonfree"
fi
%end

%post
# KDE's first-run wizard creates the user; skip it when the installer already did.
if getent passwd 1000 >/dev/null; then touch /etc/plasma-setup-done; fi

# The installer and the live-session scripts have no use on an installed system.
rpm -q openatlas-anaconda >/dev/null 2>&1 || exit 0
dnf -y remove --no-autoremove openatlas-anaconda 'anaconda*' livesys-scripts
%end
