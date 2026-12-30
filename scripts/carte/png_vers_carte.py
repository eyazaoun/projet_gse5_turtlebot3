#!/usr/bin/env python3
"""Convertit une image de carte retouchée (PNG, éventuellement agrandie) en carte ROS.
Usage : python3 png_vers_carte.py image_modifiee.png polytech_robot polytech_robot_modif
  - image_modifiee.png : ton image retouchée (Paint...)
  - polytech_robot     : carte de référence (sans extension) -> taille et .yaml
  - polytech_robot_modif : nom de la nouvelle carte (sans extension)
Les fichiers de référence ne sont pas modifiés."""
import sys
import numpy as np
import yaml
from PIL import Image

png, ref, sortie = sys.argv[1], sys.argv[2], sys.argv[3]

# taille et paramètres de la carte de référence
W, H = Image.open(ref + ".pgm").size
meta = yaml.safe_load(open(ref + ".yaml"))

a = np.array(Image.open(png).convert("L")).astype(int)

# 1) ne garder que la zone de la carte : le cadre qui contient le gris "inconnu" (205)
gris = np.abs(a - 205) < 15
lignes, colonnes = np.where(gris.any(1))[0], np.where(gris.any(0))[0]
a = a[lignes.min():lignes.max() + 1, colonnes.min():colonnes.max() + 1]
h, w = a.shape
print(f"zone de carte trouvée : {w} x {h} px -> remise à {W} x {H} px")

# 2) réduction à la taille de la carte : un pixel est un mur dès qu'un trait noir le touche
ys = np.linspace(0, h, H + 1).astype(int)
xs = np.linspace(0, w, W + 1).astype(int)
out = np.full((H, W), 205, np.uint8)
for i in range(H):
    bande = a[ys[i]:max(ys[i + 1], ys[i] + 1)]
    for j in range(W):
        bloc = bande[:, xs[j]:max(xs[j + 1], xs[j] + 1)]
        if (bloc < 100).any():
            out[i, j] = 0            # mur / obstacle
        elif (bloc > 235).mean() >= 0.5:
            out[i, j] = 254          # libre
        # sinon : inconnu (205)

# 3) sauvegarde de la nouvelle carte et de son .yaml
Image.fromarray(out).save(sortie + ".pgm")
meta["image"] = sortie + ".pgm"
yaml.safe_dump(meta, open(sortie + ".yaml", "w"), default_flow_style=None)
v, c = np.unique(out, return_counts=True)
print("créé :", sortie + ".pgm /", sortie + ".yaml")
print("valeurs :", dict(zip(v.tolist(), c.tolist())))
