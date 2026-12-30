#!/usr/bin/env python3
"""Manual edits of the polytech_1 map (lidar-only mapping).

Usage: python3 edit_polytech_1.py polytech_1_walls.pgm polytech_1_final.pgm
- removes the stairs area at the end of the corridor and a stray island (-> unknown);
- replaces the noisy right edge of the corridor with a straight wall.
Pixel coordinates, read with preview_grid.py.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw

UNKNOWN, OCCUPIED = 205, 0
AREAS_TO_ERASE = [
    [(790, 0), (971, 0), (971, 99), (790, 99)],                   # upper stairs
    [(770, 138), (783, 138), (783, 163), (770, 163)],             # stray island
    [(650, 540), (660, 552), (735, 568), (735, 1010), (437, 1010), (437, 955)],  # noisy right edge
]
WALLS = [
    ((800, 100), (884, 100)),     # closes the corridor
    ((651, 535), (436, 957)),     # new straight wall
]
WALL_WIDTH = 2

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    image = Image.open(sys.argv[1]).convert("L")
    draw = ImageDraw.Draw(image)
    for polygon in AREAS_TO_ERASE:
        draw.polygon(polygon, fill=UNKNOWN)
    for start, end in WALLS:
        draw.line([start, end], fill=OCCUPIED, width=WALL_WIDTH)
    values = np.unique(np.array(image))
    print("values:", values.tolist())
    image.save(sys.argv[2])
