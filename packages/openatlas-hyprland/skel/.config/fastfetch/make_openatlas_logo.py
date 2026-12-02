#!/usr/bin/env python3
"""Rasterise the OpenAtlas mark (geometry from openatlas-site/index.html .brand svg)
into Braille characters for fastfetch.  $1 = teal ring/orbit, $2 = amber moon.
Usage: make_openatlas_logo.py [rows] [xstretch] > openatlas.txt
       rows = text lines (default 16); xstretch = horizontal widening for narrow fonts (default 1.15)"""
import math, sys

ROWS = int(sys.argv[1]) if len(sys.argv) > 1 else 16
XS = float(sys.argv[2]) if len(sys.argv) > 2 else 1.15
DOT_H = ROWS * 4                 # braille: 4 dots tall, 2 wide per cell; dots ~square in a 1:2 cell
DOT_W = round(DOT_H * XS / 2) * 2   # logo is square; XS compensates for narrow font cells
COLS = DOT_W // 2
S = DOT_H / 28.0                 # svg viewBox is 28x28 (vertical scale)
SX = DOT_W / 28.0                # horizontal scale

C = 14.0
R_RING, W_RING = 12.0, 2.0       # <circle r=12 stroke-width=2>
RX, RY, W_ORB = 12.0, 5.0, 1.5   # <ellipse rx=12 ry=5 stroke-width=1.5> rotated -25deg
ROT = math.radians(-25)
MOON = (25.05, 12.05)            # in the rotated frame
R_MOON = 2.5
GAP = 0.9                        # dark halo around the moon so it reads as in front of the ring

def to_rot(x, y):
    # svg point -> rotated frame (inverse of rotate(-25 14 14))
    dx, dy = x - C, y - C
    c, s = math.cos(-ROT), math.sin(-ROT)
    return C + dx * c - dy * s, C + dx * s + dy * c

def sample(x, y):
    """0 = empty, 1 = teal, 2 = amber"""
    xr, yr = to_rot(x, y)
    dm = math.hypot(xr - MOON[0], yr - MOON[1])
    if dm <= R_MOON:
        return 2
    if dm <= R_MOON + GAP:
        return 0
    if abs(math.hypot(x - C, y - C) - R_RING) <= W_RING / 2:
        return 1
    ex, ey = xr - C, yr - C
    f = (ex / RX) ** 2 + (ey / RY) ** 2 - 1
    g = math.hypot(2 * ex / RX ** 2, 2 * ey / RY ** 2) or 1e-9
    if abs(f) / g <= W_ORB / 2:
        return 1
    return 0

def dot(px, py):
    # supersample each dot 3x3 for smoother edges
    votes = [0, 0, 0]
    for i in range(3):
        for j in range(3):
            x = (px + (i + 0.5) / 3) / SX
            y = (py + (j + 0.5) / 3) / S
            votes[sample(x, y)] += 1
    if votes[2] >= 3:
        return 2
    if votes[1] >= 3:
        return 1
    return 0

BITS = [(0, 0, 0x01), (0, 1, 0x02), (0, 2, 0x04), (1, 0, 0x08),
        (1, 1, 0x10), (1, 2, 0x20), (0, 3, 0x40), (1, 3, 0x80)]

lines = []
for row in range(ROWS):
    out, cur = [], None
    for col in range(COLS):
        mask, amber = 0, False
        for dx, dy, b in BITS:
            v = dot(col * 2 + dx, row * 4 + dy)
            if v:
                mask |= b
                amber |= v == 2
        if not mask:
            out.append(" ")
            continue
        want = "$2" if amber else "$1"
        if want != cur:
            out.append(want)
            cur = want
        out.append(chr(0x2800 + mask))
    lines.append("".join(out).rstrip())
print("\n".join(lines))
