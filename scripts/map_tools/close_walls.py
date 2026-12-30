#!/usr/bin/env python3
"""Closes the map: every free pixel touching an unknown pixel becomes a wall.

Usage: python3 close_walls.py input.pgm output.pgm
Cartographer does not always store wall edges as occupied; without this step,
the planner could leave the explored area.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

OCCUPIED, UNKNOWN, FREE = 0, 205, 254


def close_borders(grid: np.ndarray) -> np.ndarray:
    grid = grid.copy()
    border = (grid == FREE) & ndimage.binary_dilation(grid == UNKNOWN, structure=np.ones((3, 3)))
    grid[border] = OCCUPIED
    print(border.sum(), "border pixels turned into walls")
    return grid


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    Image.fromarray(close_borders(np.array(Image.open(sys.argv[1])))).save(sys.argv[2])
