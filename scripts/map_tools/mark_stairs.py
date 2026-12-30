#!/usr/bin/env python3
"""Marks the stairs with lines (closed outline, like a wall), on a copy of the map.
Usage: python3 mark_stairs.py polytech_robot   (no extension)
Creates polytech_robot_stairs.pgm / .yaml; the original is not modified."""
import sys
import numpy as np
import yaml
from PIL import Image, ImageDraw

name = sys.argv[1] if len(sys.argv) > 1 else "polytech_robot"
output = name + "_stairs"

# Outline of each staircase (x1, y1, x2, y2) in pixels, read on polytech_robot_grid.png
STAIRS = {
    "left": (238, 37, 268, 64),
    "middle": (640, 61, 656, 96),
    "right": (898, 102, 942, 134),
}
LINE_WIDTH = 2   # line width in pixels (1 px = 5 cm), like the walls

img = Image.open(name + ".pgm").convert("L")
meta = yaml.safe_load(open(name + ".yaml"))
if img.size != (1037, 227):
    print("WARNING: size", img.size, "instead of 1037 x 227, areas may be shifted")

draw = ImageDraw.Draw(img)
for label, (x1, y1, x2, y2) in STAIRS.items():
    draw.rectangle([x1, y1, x2, y2], outline=0, width=LINE_WIDTH)   # outline only

img.save(output + ".pgm")
meta["image"] = output + ".pgm"
yaml.safe_dump(meta, open(output + ".yaml", "w"), default_flow_style=None)
v, c = np.unique(np.array(img), return_counts=True)
print("created:", output + ".pgm /", output + ".yaml")
print("values:", dict(zip(v.tolist(), c.tolist())))
