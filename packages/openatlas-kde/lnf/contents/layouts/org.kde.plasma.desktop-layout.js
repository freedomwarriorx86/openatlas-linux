// One plain panel along the bottom: menu, open apps, tray, clock.
var panel = new Panel;
panel.location = "bottom";
panel.height = 2 * Math.ceil(gridUnit * 2.2 / 2);
panel.floating = false;
panel.opacity = "opaque";

var menu = panel.addWidget("org.kde.plasma.kickoff");
menu.currentConfigGroup = ["General"];
menu.writeConfig("icon", "openatlas-logo-icon");

var tasks = panel.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", ["preferred://filemanager", "preferred://browser", "applications:org.kde.konsole.desktop"]);

panel.addWidget("org.kde.plasma.marginsseparator");
panel.addWidget("org.kde.plasma.systemtray");

var clock = panel.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("dateDisplayFormat", "BesideTime");
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd d MMM");
clock.writeConfig("autoFontAndSize", false);
clock.writeConfig("fontSize", 10);

var all = desktopsForActivity(currentActivity());
for (var i = 0; i < all.length; i++) {
    all[i].wallpaperPlugin = "org.kde.image";
}
