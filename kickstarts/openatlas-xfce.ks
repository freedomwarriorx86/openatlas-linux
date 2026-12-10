# OpenAtlas XFCE edition
%include openatlas-base.ks

%packages
@xfce-desktop
@xfce-apps
@xfce-extra-plugins
@xfce-media
lightdm
lightdm-gtk
openatlas-xfce
%end

%post
cat > /etc/sysconfig/livesys << LIVESYS
livesys_session="xfce"
LIVESYS

# login screen: OpenAtlas wallpaper, dark theme
cat > /etc/lightdm/lightdm-gtk-greeter.conf << GREETER
[greeter]
background=/usr/share/backgrounds/openatlas/default.png
theme-name=Adwaita-dark
cursor-theme-name=Bibata-Modern-Classic
font-name=Departure Mono 11
clock-format=%H:%M
GREETER

# desktop: OpenAtlas wallpaper for new users
xml=/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-desktop.xml
[ -f "$xml" ] && sed -i 's|/usr/share/backgrounds/[^<"]*|/usr/share/backgrounds/openatlas/default.png|g' "$xml"

systemctl enable lightdm.service
systemctl set-default graphical.target
%end
