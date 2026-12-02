# OpenAtlas GNOME edition
%include openatlas-base.ks

%packages
@gnome-desktop
@workstation-product
gnome-tweaks
-gnome-tour
%end

%post
cat > /etc/sysconfig/livesys << LIVESYS
livesys_session="gnome"
LIVESYS

# OpenAtlas look for new users: dark style, wallpaper, cursor, fonts, dash
cat > /usr/share/glib-2.0/schemas/90_openatlas.gschema.override << SCHEMA
[org.gnome.desktop.background]
picture-uri='file:///usr/share/backgrounds/openatlas/default.png'
picture-uri-dark='file:///usr/share/backgrounds/openatlas/default.png'
primary-color='#060912'

[org.gnome.desktop.screensaver]
picture-uri='file:///usr/share/backgrounds/openatlas/cosmic-cliffs.jpg'

[org.gnome.desktop.interface]
color-scheme='prefer-dark'
accent-color='teal'
cursor-theme='Bibata-Modern-Classic'
monospace-font-name='Departure Mono 11'

[org.gnome.shell]
favorite-apps=['org.mozilla.firefox.desktop', 'org.gnome.Nautilus.desktop', 'org.gnome.Ptyxis.desktop', 'atlas-toolkit.desktop', 'org.gnome.Software.desktop']
SCHEMA
glib-compile-schemas /usr/share/glib-2.0/schemas

systemctl enable gdm.service
systemctl set-default graphical.target
%end
