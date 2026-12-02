#!/usr/bin/env python3
"""Render every OpenAtlas raster asset from the SVG mark + Unbounded wordmark.

Uses headless Chrome (fonts load from branding/fonts via @font-face), so output
looks exactly like the website. Results go to branding/out/ and are committed,
so RPM builds never need Chrome.

    python3 branding/render.py            # render everything
    python3 branding/render.py logos/     # only targets whose path starts with logos/
"""
import os, subprocess, sys, tempfile, pathlib, shutil

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
FONTS = HERE / "fonts"
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "chromium-browser"

BG, STAR, TEAL, AMBER, VIOLET = "#060912", "#EAF0FB", "#5EEAD4", "#FFB86B", "#A78BFA"

MARK = f"""<svg viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
<circle cx="14" cy="14" r="12" stroke="{TEAL}" stroke-width="2"/>
<g transform="rotate(-25 14 14)"><ellipse cx="14" cy="14" rx="12" ry="5" stroke="{TEAL}" stroke-width="1.5"/>
<circle cx="25.05" cy="12.05" r="2.5" fill="{AMBER}"/></g></svg>"""

CSS = f"""
@font-face {{ font-family: Unbounded; src: url('file://{FONTS}/Unbounded.ttf'); font-weight: 200 900; }}
@font-face {{ font-family: Departure; src: url('file://{FONTS}/DepartureMono-Regular.otf'); }}
html,body {{ margin:0; width:100vw; height:100vh; overflow:hidden; }}
body {{ display:flex; align-items:center; justify-content:center; }}
.word {{ font-family: Unbounded; font-weight:600; letter-spacing:-0.03em; color:{STAR}; white-space:nowrap; }}
.sub {{ font-family: Departure; color:{TEAL}; letter-spacing:.2em; text-transform:uppercase; opacity:.8; }}
.space {{ background:
   radial-gradient(1px 1px at 12% 22%, #fff9 50%, transparent 51%),
   radial-gradient(1px 1px at 31% 71%, #fff7 50%, transparent 51%),
   radial-gradient(1.5px 1.5px at 58% 18%, #fffb 50%, transparent 51%),
   radial-gradient(1px 1px at 77% 63%, #fff6 50%, transparent 51%),
   radial-gradient(1px 1px at 88% 30%, #fff8 50%, transparent 51%),
   radial-gradient(1px 1px at 44% 88%, #fff5 50%, transparent 51%),
   radial-gradient(120% 90% at 85% 110%, {VIOLET}22, transparent 60%),
   radial-gradient(90% 70% at 0% 0%, {TEAL}14, transparent 55%), {BG}; }}
"""

def mark(px):
    return f'<div style="width:{px}px;height:{px}px">{MARK.replace("<svg ", f"<svg width={px} height={px} ")}</div>'

def lockup(h, sub=None):
    s = f'<div class="sub" style="font-size:{h*0.22:.1f}px;margin-top:{h*0.08:.1f}px">{sub}</div>' if sub else ""
    return (f'<div style="display:flex;align-items:center;gap:{h*0.32:.1f}px">{mark(h)}'
            f'<div><div class="word" style="font-size:{h*0.62:.1f}px;line-height:1">OpenAtlas</div>{s}</div></div>')

def stack(h):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:{h*0.12:.1f}px">{mark(h)}'
            f'<div class="word" style="font-size:{h*0.30:.1f}px">OpenAtlas</div></div>')

# path -> (width, height, body_class, inner_html)
def targets():
    t = {}
    sq = lambda p, s, f=0.86: t.__setitem__(p, (s, s, "", mark(int(s * f))))
    # --- logos overlay (same paths as generic-logos so its spec logic is reused) ---
    sq("logos/anaconda/sidebar-logo.png", 128)
    sq("logos/pixmaps/fedora-logo-small.png", 128)
    sq("logos/firstboot/workstation.png", 48)
    sq("logos/icons/Fedora/48x48/apps/anaconda.png", 49)
    t["logos/pixmaps/fedora-logo.png"] = (240, 310, "", stack(150))
    t["logos/pixmaps/system-logo-white.png"] = (240, 310, "", stack(150))
    t["logos/pixmaps/poweredby.png"] = (88, 31, "space", lockup(17))
    t["logos/ksplash/SolarComet-kde.png"] = (180, 60, "", lockup(34))
    for p, w, h, lh in [("anaconda/anaconda_header.png", 800, 88, 46), ("anaconda/topbar-bg.png", 1040, 132, 0),
                        ("anaconda/sidebar-bg.png", 406, 767, 0), ("anaconda/splash.png", 416, 265, 64),
                        ("anaconda/progress_first.png", 416, 265, 64), ("anaconda/syslinux-splash.png", 640, 300, 70),
                        ("anaconda/syslinux-vesa-splash.png", 640, 480, 80), ("firstboot/firstboot-left.png", 160, 600, 0),
                        ("gnome-splash/gnome-splash.png", 420, 293, 64)]:
        t["logos/" + p] = (w, h, "space", lockup(lh, "free as in freedom") if lh else "")
    # --- scalable icons ---
    t["logos/scalable/openatlas-logo-icon.svg"] = None  # written directly
    # --- extra brand renders used by other packages ---
    for s in (16, 22, 24, 32, 48, 64, 128, 256, 512):
        sq(f"icons/{s}x{s}/openatlas-logo-icon.png", s, 0.92)
    t["brand/openatlas-lockup.png"] = (1200, 300, "", lockup(180))
    t["brand/openatlas-lockup-dark.png"] = (1200, 300, "space", lockup(180, "free as in freedom"))
    t["brand/openatlas-stack.png"] = (600, 600, "", stack(300))
    t["brand/plymouth-logo.png"] = (520, 140, "", lockup(110))
    t["brand/calamares-welcome.png"] = (800, 260, "", lockup(150, "free as in freedom"))
    # --- installer cards (Calamares packagechooser screenshots) ---
    cards = {"none": ("Just the desktop", "add toolkits later"), "gaming": ("Gaming", "lutris · heroic · wine · gamescope"),
             "development": ("Development", "c · python · go · rust · node · podman"),
             "creative": ("Creative", "gimp · krita · blender · obs"), "science": ("Science & Space", "stellarium · kstars · astropy"),
             "virtualization": ("Virtualization", "kvm · libvirt · virt-manager"), "office": ("Office", "libreoffice · thunderbird"),
             "multimedia": ("Multimedia", "ffmpeg-free · gstreamer · vlc"), "nvidia": ("NVIDIA driver", "proprietary · rpm fusion"),
             "freedom-free": ("Free software only", "free as in freedom"), "freedom-nonfree": ("+ Proprietary apps", "steam · discord · nvidia")}
    for k, (title, sub) in cards.items():
        name = k if k.startswith("freedom") else f"toolkit-{k}"
        accent = AMBER if k in ("nvidia", "freedom-nonfree") else TEAL
        t[f"calamares/{name}.png"] = (640, 360, "space",
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px">{mark(84)}'
            f'<div class="word" style="font-size:40px">{title}</div>'
            f'<div class="sub" style="font-size:15px;color:{accent}">{sub}</div></div>')
    return t

def render(path, spec):
    dst = OUT / path
    dst.parent.mkdir(parents=True, exist_ok=True)
    if spec is None:
        dst.write_text(MARK.replace("<svg ", '<svg width="256" height="256" '))
        return
    w, h, cls, inner = spec
    html = f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body class='{cls}'>{inner}</body>"
    with tempfile.TemporaryDirectory() as td:
        f = pathlib.Path(td) / "a.html"
        f.write_text(html)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--default-background-color=00000000", f"--window-size={w},{h}",
                        "--virtual-time-budget=2000", f"--screenshot={dst}", f.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    for p, s in targets().items():
        if p.startswith(only):
            render(p, s)
            print("rendered", p)
