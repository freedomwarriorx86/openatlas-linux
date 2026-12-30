# OpenAtlas live image: shared base for every desktop edition.
# Build: build/vm.sh iso <edition>   (livemedia-creator --no-virt inside the build VM)

lang en_US.UTF-8
keyboard us
timezone UTC --utc
selinux --enforcing
firewall --enabled --service=mdns
zerombr
clearpart --all
part / --size 12288 --fstype ext4
services --enabled=NetworkManager,ModemManager --disabled=sshd
network --bootproto=dhcp --device=link --activate
rootpw --lock
shutdown

# --- repositories -----------------------------------------------------------
url --mirrorlist=https://mirrors.fedoraproject.org/mirrorlist?repo=fedora-45&arch=x86_64
repo --name=updates --mirrorlist=https://mirrors.fedoraproject.org/mirrorlist?repo=updates-released-f45&arch=x86_64
# OpenAtlas packages: local repo while developing (build/build-rpms.sh), Copr once published
repo --name=openatlas --baseurl=file:///work/repo
repo --name=hyprland --baseurl=https://download.copr.fedorainfracloud.org/results/sdegler/hyprland/fedora-45-x86_64/

%packages
# base system
@core
@standard
@base-graphical
@hardware-support
@fonts
# live media check: dracut needs checkisomd5 inside the initramfs
isomd5sum
dracut-live
@multimedia
@printing
@networkmanager-submodules
@guest-desktop-agents
kernel
kernel-modules
kernel-modules-extra
linux-firmware
dracut-live
glibc-all-langpacks
livesys-scripts
memtest86+
# bootloaders: UEFI (with Secure Boot shim) and BIOS, for the ISO and for installed systems
shim-x64
grub2-efi-x64
grub2-efi-x64-cdboot
grub2-efi-x64-modules
grub2-pc
grub2-pc-modules
grub2-tools-efi
efibootmgr
syslinux

# OpenAtlas identity (replaces Fedora's trademarked release + logos)
openatlas-release
openatlas-logos
openatlas-backgrounds
openatlas-backgrounds-compat
openatlas-fonts
openatlas-plymouth
openatlas-toolkits
openatlas-welcome
bibata-cursor-themes
-fedora-release*
-fedora-logos*
-generic-release*
-generic-logos*
-fedora-bookmarks
-fedora-chromium-config*
-fedora-workstation-backgrounds
-f45-backgrounds*
-fedora-flathub-remote
-fedora-third-party
-fedora-workstation-repositories
-desktop-backgrounds-*
-gnome-initial-setup
-anaconda-live
-anaconda-webui
-initial-setup*

# graphical installer (removes itself from the installed system)
openatlas-anaconda

# everyday tools on every edition
firefox
flatpak
fastfetch
btop
git
curl
vim-enhanced
NetworkManager-tui
bash-completion
fish
%end

%post
# --- live-media housekeeping (as in Fedora's live base) ---
systemctl enable livesys.service
systemctl enable livesys-late.service
systemctl enable tmp.mount
cat >> /etc/fstab << EOF
vartmp   /var/tmp    tmpfs   defaults   0  0
EOF
rm -f /var/lib/rpm/__db*
/usr/bin/mandb || :
rm -f /core*
rm -f /var/lib/systemd/random-seed
echo 'File created by kickstart. See systemd-update-done.service(8).' | tee /etc/.updated >/var/.updated
rm -f /boot/*-rescue*
rm -f /etc/machine-id
touch /etc/machine-id

# --- OpenAtlas defaults (these reach installed systems) ---
# Flathub, so toolkits can fetch free apps (proprietary ones stay opt-in)
flatpak remote-add --system --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo || :
plymouth-set-default-theme openatlas || :
cat >> /etc/default/grub << EOF
GRUB_DISTRIBUTOR="OpenAtlas"
EOF
# Bibata cursor by default for every desktop
mkdir -p /usr/share/icons/default
cat > /usr/share/icons/default/index.theme << EOF
[Icon Theme]
Inherits=Bibata-Modern-Classic
EOF

echo "Largest packages in this image:"
rpm -qa --qf '%{size}\t%{name}-%{version}-%{release}.%{arch}\n' | sort -rn | head -40
%end
