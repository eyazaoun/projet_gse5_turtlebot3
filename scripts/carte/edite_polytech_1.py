#!/usr/bin/env python3
"""Retouches manuelles de la carte polytech_1 (cartographie au lidar seul).

Usage : python3 edite_polytech_1.py polytech_1_murs.pgm polytech_1_final.pgm
- supprime la zone des escaliers en bout de couloir et un îlot parasite (-> inconnu) ;
- remplace le bord droit bruité du couloir par un mur droit.
Coordonnées en pixels, relevées avec apercu.py.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw

INCONNU, OCCUPE = 205, 0
ZONES_A_EFFACER = [
    [(790, 0), (971, 0), (971, 99), (790, 99)],                   # escaliers du haut
    [(770, 138), (783, 138), (783, 163), (770, 163)],             # îlot parasite
    [(650, 540), (660, 552), (735, 568), (735, 1010), (437, 1010), (437, 955)],  # bord droit bruité
]
MURS = [
    ((800, 100), (884, 100)),     # fermeture du couloir
    ((651, 535), (436, 957)),     # nouveau mur droit
]
EPAISSEUR_MUR = 2

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    image = Image.open(sys.argv[1]).convert("L")
    dessin = ImageDraw.Draw(image)
    for polygone in ZONES_A_EFFACER:
        dessin.polygon(polygone, fill=INCONNU)
    for debut, fin in MURS:
        dessin.line([debut, fin], fill=OCCUPE, width=EPAISSEUR_MUR)
    valeurs = np.unique(np.array(image))
    print("valeurs :", valeurs.tolist())
    image.save(sys.argv[2])
