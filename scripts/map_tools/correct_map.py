#!/usr/bin/env python3
"""Adds the known obstacles and removes noise, on a copy of the map.
Usage: python3 correct_map.py polytech_robot   (no extension)
Creates polytech_robot_corrected.pgm / .yaml; the original is not modified."""
import sys
import numpy as np
import yaml
from PIL import Image, ImageDraw
from scipy import ndimage

name = sys.argv[1] if len(sys.argv) > 1 else "polytech_robot"
output = name + "_corrected"

# Rectangles (x1, y1, x2, y2) in pixels, read on polytech_robot_grid.png
OBSTACLES = {
    "sofas": [
        (62, 29, 89, 45), (320, 39, 346, 57), (350, 41, 377, 58),
        (420, 45, 448, 61), (654, 63, 682, 82), (684, 66, 712, 86),
        (40, 74, 66, 92), (87, 77, 114, 95), (400, 92, 429, 110),
        (956, 114, 998, 145),
    ],
    "stairs": [(636, 60, 654, 97), (895, 93, 946, 143)],
    "corridor_barrier": [(573, 55, 589, 89)],
    "door_frame": [(253, 36, 317, 63)],
}
# Noise areas to ignore: set back to "unknown"
NOISE = [
    [(1001, 158), (1023, 158), (1023, 185), (1001, 185)],
    [(848, 163), (935, 163), (935, 206), (848, 206)],
]

img = np.array(Image.open(name + ".pgm").convert("L"))
meta = yaml.safe_load(open(name + ".yaml"))
if img.shape != (227, 1037):
    print("WARNING: size", img.shape[::-1], "instead of 1037 x 227, rectangles may be shifted")

pil = Image.fromarray(img)
draw = ImageDraw.Draw(pil)
# 1) noise -> unknown (205)
for polygon in NOISE:
    draw.polygon(polygon, fill=205)
# 2) obstacles -> occupied (0), filled
for rects in OBSTACLES.values():
    for (x1, y1, x2, y2) in rects:
        draw.rectangle([x1, y1, x2, y2], fill=0)
out = np.array(pil)

# 3) close the map: every free pixel touching unknown becomes a wall
free = out == 254
border = free & ndimage.binary_dilation(out == 205, structure=np.ones((3, 3)))
out[border] = 0

Image.fromarray(out).save(output + ".pgm")
meta["image"] = output + ".pgm"
yaml.safe_dump(meta, open(output + ".yaml", "w"), default_flow_style=None)
v, c = np.unique(out, return_counts=True)
print("created:", output + ".pgm /", output + ".yaml")
print("values:", dict(zip(v.tolist(), c.tolist())))
