#!/usr/bin/env python3
"""Ferme la carte : tout pixel libre en contact avec de l'inconnu devient un mur.

Usage : python3 murs.py entree.pgm sortie.pgm
Cartographer n'enregistre pas toujours les bords de murs comme occupés ; sans cette
étape, le planificateur pourrait sortir de la zone explorée.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

OCCUPE, INCONNU, LIBRE = 0, 205, 254


def fermer_frontieres(carte: np.ndarray) -> np.ndarray:
    carte = carte.copy()
    frontiere = (carte == LIBRE) & ndimage.binary_dilation(carte == INCONNU, structure=np.ones((3, 3)))
    carte[frontiere] = OCCUPE
    print(frontiere.sum(), "pixels de frontière transformés en murs")
    return carte


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    Image.fromarray(fermer_frontieres(np.array(Image.open(sys.argv[1])))).save(sys.argv[2])
