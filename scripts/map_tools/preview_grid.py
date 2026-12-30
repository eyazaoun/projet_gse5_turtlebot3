#!/usr/bin/env python3
"""Creates a PNG preview of a map (.pgm) with a pixel coordinate grid.

Usage: python3 preview_grid.py map.pgm preview.png
Red lines every 100 px (labelled with x / y), pink lines every 50 px.
Used to read the coordinates of the areas to correct (1 px = 5 cm).
"""
import sys
from PIL import Image, ImageDraw

FINE_STEP, COARSE_STEP = 50, 100
RED, PINK = (255, 0, 0), (255, 180, 180)


def draw_grid(map_path: str, output_path: str) -> None:
    image = Image.open(map_path).convert("RGB")
    draw = ImageDraw.Draw(image)
    width, height = image.size
    for x in range(0, width, FINE_STEP):
        colour = RED if x % COARSE_STEP == 0 else PINK
        draw.line([(x, 0), (x, height)], fill=colour, width=1)
        if x % COARSE_STEP == 0:
            draw.text((x + 2, 2), str(x), fill=RED)
    for y in range(0, height, FINE_STEP):
        colour = RED if y % COARSE_STEP == 0 else PINK
        draw.line([(0, y), (width, y)], fill=colour, width=1)
        if y % COARSE_STEP == 0:
            draw.text((2, y + 2), str(y), fill=RED)
    image.save(output_path)
    print(output_path, image.size)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    draw_grid(sys.argv[1], sys.argv[2])
