#!/usr/bin/env python3
"""Génère un aperçu PNG d'une carte (.pgm) avec une grille de coordonnées en pixels.

Usage : python3 apercu.py carte.pgm apercu.png
Lignes rouges tous les 100 px (avec l'abscisse/ordonnée), roses tous les 50 px.
Sert à relever les coordonnées des zones à corriger (1 px = 5 cm).
"""
import sys
from PIL import Image, ImageDraw

PAS_FIN, PAS_GROS = 50, 100
ROUGE, ROSE = (255, 0, 0), (255, 180, 180)


def dessiner_grille(chemin_carte: str, chemin_sortie: str) -> None:
    image = Image.open(chemin_carte).convert("RGB")
    dessin = ImageDraw.Draw(image)
    largeur, hauteur = image.size
    for x in range(0, largeur, PAS_FIN):
        couleur = ROUGE if x % PAS_GROS == 0 else ROSE
        dessin.line([(x, 0), (x, hauteur)], fill=couleur, width=1)
        if x % PAS_GROS == 0:
            dessin.text((x + 2, 2), str(x), fill=ROUGE)
    for y in range(0, hauteur, PAS_FIN):
        couleur = ROUGE if y % PAS_GROS == 0 else ROSE
        dessin.line([(0, y), (largeur, y)], fill=couleur, width=1)
        if y % PAS_GROS == 0:
            dessin.text((2, y + 2), str(y), fill=ROUGE)
    image.save(chemin_sortie)
    print(chemin_sortie, image.size)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    dessiner_grille(sys.argv[1], sys.argv[2])
