#!/usr/bin/env python3
"""Converts an edited map image (PNG, possibly enlarged) back into a ROS map.
Usage: python3 png_to_map.py edited_image.png polytech_robot polytech_robot_edited
  - edited_image.png      : the image edited by hand (Paint...)
  - polytech_robot        : reference map (no extension) -> size and .yaml
  - polytech_robot_edited : name of the new map (no extension)
The reference files are not modified."""
import sys
import numpy as np
import yaml
from PIL import Image

png, ref, output = sys.argv[1], sys.argv[2], sys.argv[3]

# size and parameters of the reference map
W, H = Image.open(ref + ".pgm").size
meta = yaml.safe_load(open(ref + ".yaml"))

a = np.array(Image.open(png).convert("L")).astype(int)

# 1) keep only the map area: the frame that contains the "unknown" grey (205)
grey = np.abs(a - 205) < 15
rows, cols = np.where(grey.any(1))[0], np.where(grey.any(0))[0]
a = a[rows.min():rows.max() + 1, cols.min():cols.max() + 1]
h, w = a.shape
print(f"map area found: {w} x {h} px -> resized to {W} x {H} px")

# 2) downsample to the map size: a pixel is a wall as soon as a black line touches it
ys = np.linspace(0, h, H + 1).astype(int)
xs = np.linspace(0, w, W + 1).astype(int)
out = np.full((H, W), 205, np.uint8)
for i in range(H):
    band = a[ys[i]:max(ys[i + 1], ys[i] + 1)]
    for j in range(W):
        block = band[:, xs[j]:max(xs[j + 1], xs[j] + 1)]
        if (block < 100).any():
            out[i, j] = 0            # wall / obstacle
        elif (block > 235).mean() >= 0.5:
            out[i, j] = 254          # free
        # otherwise: unknown (205)

# 3) save the new map and its .yaml
Image.fromarray(out).save(output + ".pgm")
meta["image"] = output + ".pgm"
yaml.safe_dump(meta, open(output + ".yaml", "w"), default_flow_style=None)
v, c = np.unique(out, return_counts=True)
print("created:", output + ".pgm /", output + ".yaml")
print("values:", dict(zip(v.tolist(), c.tolist())))
