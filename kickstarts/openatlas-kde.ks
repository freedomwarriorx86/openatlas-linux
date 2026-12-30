# OpenAtlas KDE Plasma edition (flagship)
%include openatlas-base.ks

%packages
@kde-desktop
@kde-apps
@kde-media
-plasma-welcome-fedora
%end

%post
cat > /etc/sysconfig/livesys << LIVESYS
livesys_session="kde"
LIVESYS

# OpenAtlas look for new users: Breeze Dark, OpenAtlas wallpaper, Bibata cursor
cat >> /etc/xdg/kdeglobals << KDEG
[KDE]
LookAndFeelPackage=org.kde.breezedark.desktop

[Icons]
Theme=breeze-dark
KDEG
cat > /etc/xdg/kcminputrc << KCM
[Mouse]
cursorTheme=Bibata-Modern-Classic
KCM
# default Plasma wallpaper -> OpenAtlas black hole
main=/usr/share/plasma/wallpapers/org.kde.image/contents/config/main.xml
if [ -f "$main" ]; then
  sed -i 's|<default>[^<]*</default>|<default>file:///usr/share/backgrounds/openatlas/default.png</default>|' "$main"
fi

# Fedora 45 KDE uses Plasma Login Manager (wallpaper comes from wallpapers/Default = OpenAtlas)
systemctl enable plasmalogin.service || systemctl enable sddm.service
systemctl set-default graphical.target
%end
