#!/usr/bin/env python3
"""Ajoute les obstacles connus et retire le bruit sur une copie de la carte.
Usage : python3 corrige_carte.py polytech_robot   (sans extension)
Crée polytech_robot_corrigee.pgm / .yaml ; l'original n'est pas modifié."""
import sys
import numpy as np
import yaml
from PIL import Image, ImageDraw
from scipy import ndimage

nom = sys.argv[1] if len(sys.argv) > 1 else "polytech_robot"
sortie = nom + "_corrigee"

# Rectangles (x1, y1, x2, y2) en pixels, relevés sur polytech_robot_grille.png
OBSTACLES = {
    "canapes": [
        (62, 29, 89, 45), (320, 39, 346, 57), (350, 41, 377, 58),
        (420, 45, 448, 61), (654, 63, 682, 82), (684, 66, 712, 86),
        (40, 74, 66, 92), (87, 77, 114, 95), (400, 92, 429, 110),
        (956, 114, 998, 145),
    ],
    "escaliers": [(636, 60, 654, 97), (895, 93, 946, 143)],
    "barriere": [(573, 55, 589, 89)],
    "encadrement": [(253, 36, 317, 63)],
}
# Zones de bruit à ignorer : remises en "inconnu"
BRUIT = [
    [(1001, 158), (1023, 158), (1023, 185), (1001, 185)],      # rectangle rouge
    [(848, 163), (935, 163), (935, 206), (848, 206)],          # zone entourée
]

img = np.array(Image.open(nom + ".pgm").convert("L"))
meta = yaml.safe_load(open(nom + ".yaml"))
if img.shape != (227, 1037):
    print("ATTENTION : taille", img.shape[::-1], "au lieu de 1037 x 227, les rectangles peuvent être décalés")

pil = Image.fromarray(img)
d = ImageDraw.Draw(pil)
# 1) bruit -> inconnu (205)
for poly in BRUIT:
    d.polygon(poly, fill=205)
# 2) obstacles -> occupé (0), remplis
for rects in OBSTACLES.values():
    for (x1, y1, x2, y2) in rects:
        d.rectangle([x1, y1, x2, y2], fill=0)
out = np.array(pil)

# 3) refermer la carte : tout pixel libre qui touche de l'inconnu devient un mur
libre = out == 254
front = libre & ndimage.binary_dilation(out == 205, structure=np.ones((3, 3)))
out[front] = 0

Image.fromarray(out).save(sortie + ".pgm")
meta["image"] = sortie + ".pgm"
yaml.safe_dump(meta, open(sortie + ".yaml", "w"), default_flow_style=None)
v, c = np.unique(out, return_counts=True)
print("créé :", sortie + ".pgm /", sortie + ".yaml")
print("valeurs :", dict(zip(v.tolist(), c.tolist())))
