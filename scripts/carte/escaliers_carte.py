#!/usr/bin/env python3
"""Marque les escaliers par des traits (contour fermé, comme un mur), sur une copie.
Usage : python3 escaliers_carte.py polytech_robot   (sans extension)
Crée polytech_robot_escaliers.pgm / .yaml ; l'original n'est pas modifié."""
import sys
import numpy as np
import yaml
from PIL import Image, ImageDraw

nom = sys.argv[1] if len(sys.argv) > 1 else "polytech_robot"
sortie = nom + "_escaliers"

# Contour de chaque escalier (x1, y1, x2, y2) en pixels, lus sur polytech_robot_grille.png
ESCALIERS = {
    "gauche": (238, 37, 268, 64),
    "milieu": (640, 61, 656, 96),
    "droite": (898, 102, 942, 134),
}
EPAISSEUR = 2   # épaisseur du trait en pixels (1 px = 5 cm), comme les murs

img = Image.open(nom + ".pgm").convert("L")
meta = yaml.safe_load(open(nom + ".yaml"))
if img.size != (1037, 227):
    print("ATTENTION : taille", img.size, "au lieu de 1037 x 227, les zones peuvent être décalées")

d = ImageDraw.Draw(img)
for nom_esc, (x1, y1, x2, y2) in ESCALIERS.items():
    d.rectangle([x1, y1, x2, y2], outline=0, width=EPAISSEUR)   # contour seulement

img.save(sortie + ".pgm")
meta["image"] = sortie + ".pgm"
yaml.safe_dump(meta, open(sortie + ".yaml", "w"), default_flow_style=None)
v, c = np.unique(np.array(img), return_counts=True)
print("créé :", sortie + ".pgm /", sortie + ".yaml")
print("valeurs :", dict(zip(v.tolist(), c.tolist())))
