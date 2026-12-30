# SPDX-License-Identifier: GPL-2.0-or-later
"""Toolkits: pick optional bundles of apps, and whether they may include proprietary parts.

The choice is written to /run/openatlas/toolkits (line 1: ids, line 2: free or nonfree).
post-scripts/90-openatlas.ks queues it on the new system.
"""
import configparser
import glob
import os

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

from pyanaconda.ui.categories.software import SoftwareCategory
from pyanaconda.ui.gui.spokes import NormalSpoke

__all__ = ["ToolkitsSpoke"]

DEFS = "/usr/share/openatlas/toolkits/*.toolkit"
CHOICE = "/run/openatlas/toolkits"


def has_nvidia():
    for dev in glob.glob("/sys/bus/pci/devices/*"):
        try:
            with open(dev + "/vendor") as v, open(dev + "/class") as c:
                if v.read().strip() == "0x10de" and c.read().startswith("0x03"):
                    return True
        except OSError:
            pass
    return False


def load_toolkits():
    found = []
    for path in sorted(glob.glob(DEFS)):
        cp = configparser.ConfigParser(interpolation=None)
        cp.read(path)
        s = cp["Toolkit"]
        if "nvidia-gpu" in s.get("Requires", "").split() and not has_nvidia():
            continue
        found.append({
            "id": os.path.basename(path)[:-len(".toolkit")],
            "name": s.get("Name", path),
            "description": s.get("Description", ""),
            "only_nonfree": not (s.get("Packages") or s.get("Flatpaks")),
        })
    return found


def label(text, dim=False):
    w = Gtk.Label(label=text, xalign=0, wrap=True, max_width_chars=90)
    if dim:
        w.get_style_context().add_class("dim-label")
    return w


class ToolkitsSpoke(NormalSpoke):
    builderObjects = ["toolkitsWindow"]
    mainWidgetName = "toolkitsWindow"
    uiFile = "toolkits.glade"
    icon = "package-x-generic-symbolic"
    title = "_Toolkits"
    category = SoftwareCategory

    @staticmethod
    def get_screen_id():
        return "openatlas-toolkits"

    @classmethod
    def should_run(cls, environment, data):
        return bool(glob.glob(DEFS))

    def __init__(self, *args):
        super().__init__(*args)
        self._toolkits = load_toolkits()
        self._names = []
        self._nonfree = False
        self._checks = {}

    def initialize(self):
        super().initialize()
        box = self.builder.get_object("contentBox")
        box.add(label("Pick what you want to use this computer for. Toolkits are installed on the first start, "
                      "when you are online. You can add or remove them later."))
        for tk in self._toolkits:
            check = Gtk.CheckButton()
            text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1, margin_start=6)
            text.add(label(tk["name"]))
            text.add(label(tk["description"], dim=True))
            check.add(text)
            self._checks[tk["id"]] = check
            box.add(check)
        box.add(Gtk.Separator(margin_top=6, margin_bottom=6))
        self._nonfree_check = Gtk.CheckButton()
        text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1, margin_start=6)
        text.add(label("Also allow proprietary apps"))
        text.add(label("Off by default. Lets the toolkits above include parts that are not free software, "
                       "such as Steam, Discord or the NVIDIA driver.", dim=True))
        self._nonfree_check.add(text)
        self._nonfree_check.connect("toggled", self._on_nonfree)
        box.add(self._nonfree_check)
        box.show_all()
        self._on_nonfree()

    def _on_nonfree(self, *_args):
        allowed = self._nonfree_check.get_active()
        for tk in self._toolkits:
            if tk["only_nonfree"]:
                self._checks[tk["id"]].set_sensitive(allowed)
                if not allowed:
                    self._checks[tk["id"]].set_active(False)

    def refresh(self):
        self._nonfree_check.set_active(self._nonfree)
        for name, check in self._checks.items():
            check.set_active(name in self._names)

    def apply(self):
        self._nonfree = self._nonfree_check.get_active()
        self._names = [tk["id"] for tk in self._toolkits if self._checks[tk["id"]].get_active()]
        os.makedirs(os.path.dirname(CHOICE), exist_ok=True)
        with open(CHOICE, "w") as f:
            if self._names:
                f.write("%s\n%s\n" % (",".join(self._names), "nonfree" if self._nonfree else "free"))

    def execute(self):
        pass

    @property
    def ready(self):
        return True

    @property
    def completed(self):
        return True

    @property
    def mandatory(self):
        return False

    @property
    def status(self):
        names = [tk["name"] for tk in self._toolkits if tk["id"] in self._names]
        if not names:
            return "None selected"
        text = ", ".join(names) if len(names) < 3 else "%d selected" % len(names)
        return text + (" (proprietary apps allowed)" if self._nonfree else "")
