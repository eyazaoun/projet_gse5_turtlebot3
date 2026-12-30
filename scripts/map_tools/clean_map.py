#!/usr/bin/env python3
"""Automatic cleaning of an occupancy map (.pgm, values 0 / 205 / 254).

Usage: python3 clean_map.py input.pgm output.pgm [min_obstacle_size]
1) removes small isolated obstacle blobs (lidar noise) -> set back to unknown;
2) fills small unknown holes inside free space -> free.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

OCCUPIED, UNKNOWN, FREE = 0, 205, 254


def clean(grid: np.ndarray, min_size: int) -> np.ndarray:
    grid = grid.copy()
    occupied = grid < 50
    labels, count = ndimage.label(occupied, structure=np.ones((3, 3)))
    sizes = ndimage.sum(occupied, labels, index=np.arange(1, count + 1))
    small_blobs = np.isin(labels, np.where(sizes < min_size)[0] + 1)
    grid[small_blobs] = UNKNOWN

    free = grid > 240
    closed_free = ndimage.binary_closing(free, structure=np.ones((3, 3)))
    holes = closed_free & (grid == UNKNOWN)
    grid[holes] = FREE
    print(f"{small_blobs.sum()} noise pixels removed, {holes.sum()} holes filled")
    return grid


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    min_size = int(sys.argv[3]) if len(sys.argv) > 3 else 15
    source = np.array(Image.open(sys.argv[1]))
    Image.fromarray(clean(source, min_size)).save(sys.argv[2])
