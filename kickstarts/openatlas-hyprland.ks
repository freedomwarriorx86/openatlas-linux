# OpenAtlas Hyprland edition (paused: build packages/openatlas-hyprland by name first)
%include openatlas-base.ks

%packages
openatlas-hyprland
openatlas-sddm-theme
sddm
sddm-wayland-generic
nautilus
file-roller
loupe
gnome-text-editor
network-manager-applet
blueman
xdg-user-dirs
%end

%post
cat > /etc/sysconfig/livesys << LIVESYS
livesys_session="hyprland"
LIVESYS
systemctl enable sddm.service
systemctl set-default graphical.target
%end
