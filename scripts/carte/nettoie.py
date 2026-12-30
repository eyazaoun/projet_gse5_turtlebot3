#!/usr/bin/env python3
"""Nettoyage automatique d'une carte d'occupation (.pgm, valeurs 0 / 205 / 254).

Usage : python3 nettoie.py entree.pgm sortie.pgm [taille_min_obstacle]
1) supprime les petits amas d'obstacles isolés (bruit lidar) -> remis en inconnu ;
2) comble les petits trous d'inconnu situés dans l'espace libre -> libre.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

OCCUPE, INCONNU, LIBRE = 0, 205, 254


def nettoyer(carte: np.ndarray, taille_min: int) -> np.ndarray:
    carte = carte.copy()
    occupe = carte < 50
    etiquettes, nb = ndimage.label(occupe, structure=np.ones((3, 3)))
    tailles = ndimage.sum(occupe, etiquettes, index=np.arange(1, nb + 1))
    petits_amas = np.isin(etiquettes, np.where(tailles < taille_min)[0] + 1)
    carte[petits_amas] = INCONNU

    libre = carte > 240
    libre_ferme = ndimage.binary_closing(libre, structure=np.ones((3, 3)))
    trous = libre_ferme & (carte == INCONNU)
    carte[trous] = LIBRE
    print(f"{petits_amas.sum()} pixels de bruit supprimés, {trous.sum()} trous comblés")
    return carte


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    taille_min = int(sys.argv[3]) if len(sys.argv) > 3 else 15
    entree = np.array(Image.open(sys.argv[1]))
    Image.fromarray(nettoyer(entree, taille_min)).save(sys.argv[2])
