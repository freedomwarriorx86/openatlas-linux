/* OpenAtlas install slideshow (Calamares slideshow API 2) */
import QtQuick 2.15
import calamares.slideshow 1.0

Presentation {
    id: presentation
    Rectangle { anchors.fill: parent; color: "#0B1222"; z: -1 }  // no white frame around the slides
    function nextSlide() { presentation.goToNextSlide() }
    Timer { id: advance; interval: 9000; repeat: true; running: presentation.activatedInCalamares; onTriggered: nextSlide() }

    component AtlasSlide: Slide {
        property string title
        property string body
        property string accent: "#5EEAD4"
        Rectangle { anchors.fill: parent; color: "#060912" }
        Image { anchors.fill: parent; source: "space.png"; fillMode: Image.PreserveAspectCrop; opacity: 0.55 }
        Column {
            anchors.centerIn: parent; width: parent.width * 0.72; spacing: 18
            Image { source: "logo.png"; width: 72; height: 72; anchors.horizontalCenter: parent.horizontalCenter }
            Text { text: title; color: "#EAF0FB"; font.family: "Unbounded"; font.weight: Font.DemiBold; font.pixelSize: 30
                   anchors.horizontalCenter: parent.horizontalCenter }
            Text { text: body; color: "#97A6C2"; font.family: "Departure Mono"; font.pixelSize: 15; wrapMode: Text.WordWrap
                   width: parent.width; horizontalAlignment: Text.AlignHCenter; lineHeight: 1.3 }
            Rectangle { width: 60; height: 2; color: accent; anchors.horizontalCenter: parent.horizontalCenter }
        }
    }

    AtlasSlide { title: "Welcome aboard"; body: "OpenAtlas is free software: you can use, study, share and change all of it. No ads, no tracking, no company behind it." }
    AtlasSlide { title: "Toolkits"; body: "Open \"OpenAtlas Toolkits\" or run  atlas-toolkit list  to add bundles for gaming, development, creative work, science and more in one step." }
    AtlasSlide { title: "Made for play"; accent: "#FFB86B"; body: "GameMode, MangoHud, Gamescope, Lutris and Heroic are one toolkit away. Steam is offered too, clearly marked as proprietary." }
    AtlasSlide { title: "Made for code"; body: "Compilers, Podman, Toolbox and Distrobox, VSCodium and every major language. Built on Fedora, so everything is current." }
    AtlasSlide { title: "Almost there"; accent: "#A78BFA"; body: "Toolkits you picked install automatically the first time you start OpenAtlas with an internet connection." }

    function onActivate() { presentation.currentSlide = 0 }
    function onLeave() { }
}
