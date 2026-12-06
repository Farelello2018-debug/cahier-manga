#!/usr/bin/env python3
"""Fabrique un cahier de coloriage prêt pour Amazon KDP (livre broché).

Produit dans le dossier « sortie » :
  - interieur.pdf   : les pages du livre, 8,5 x 11 pouces, sans fond perdu
  - couverture.pdf  : la couverture complète (dos + tranche + devant)
  - apercu_*.png    : des aperçus pour vérifier avant d'envoyer

Utilisation :
  python3 fabriquer_cahier.py               (fabrique le livre)
  python3 fabriquer_cahier.py --brouillon   (remplace les images manquantes
                                             par une page « image manquante »)

Les réglages (titre, textes, couleurs, liste des pages) sont dans livre.json.
Les dessins vont dans le dossier « images » : 01.png, 02.png, ... 50.png
(PNG ou JPG). L'illustration en couleur du devant : images/couverture.png
(facultative : sans elle, le premier dessin sert d'illustration).
"""

import argparse
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageOps
from reportlab.lib.colors import HexColor, Color, white, black
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame, Paragraph

ICI = os.path.dirname(os.path.abspath(__file__))
IN = 72.0  # points par pouce
DPI = 300

# Format KDP 8,5 x 11 pouces, sans fond perdu
PAGE_W, PAGE_H = 8.5 * IN, 11 * IN
MARGE_INT = 0.75 * IN   # côté reliure (KDP exige au moins 0,375 po pour 24 à 150 pages)
MARGE_EXT = 0.5 * IN    # côté extérieur (KDP exige au moins 0,25 po)
MARGE_HAUT = 0.5 * IN
MARGE_BAS = 0.5 * IN
HAUTEUR_LEGENDE = 0.7 * IN

# Épaisseur du papier KDP, en pouces par page
EPAISSEUR = {"blanc": 0.002252, "creme": 0.0025}
FOND_PERDU = 0.125  # pouces
EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp")

ENCRE = HexColor("#222222")


# ---------------------------------------------------------------- outils

def polices():
    d = os.path.join(ICI, "fonts")
    pdfmetrics.registerFont(TTFont("Titre", os.path.join(d, "Fredoka-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("Texte", os.path.join(d, "Fredoka-Regular.ttf")))


def couleur(hexa, clair=0.0):
    """Couleur, éventuellement éclaircie (clair entre 0 et 1)."""
    c = HexColor(hexa)
    return Color(c.red + (1 - c.red) * clair, c.green + (1 - c.green) * clair,
                 c.blue + (1 - c.blue) * clair)


def fonce(hexa, f=0.35):
    c = HexColor(hexa)
    return Color(c.red * (1 - f), c.green * (1 - f), c.blue * (1 - f))


def couper_lignes(texte, police, taille, largeur):
    mots, lignes, cur = texte.split(), [], ""
    for m in mots:
        essai = (cur + " " + m).strip()
        if pdfmetrics.stringWidth(essai, police, taille) <= largeur or not cur:
            cur = essai
        else:
            lignes.append(cur)
            cur = m
    if cur:
        lignes.append(cur)
    return lignes


def ajuster(texte, police, largeur, taille_max, lignes_max, taille_min=10):
    """Plus grande taille de police pour que le texte tienne."""
    t = taille_max
    while t > taille_min:
        lignes = couper_lignes(texte, police, t, largeur)
        if len(lignes) <= lignes_max and all(
                pdfmetrics.stringWidth(l, police, t) <= largeur for l in lignes):
            return t, lignes
        t -= 1
    return taille_min, couper_lignes(texte, police, taille_min, largeur)


def texte_centre(c, x, y, texte, police, taille, mode="plein", epaisseur=1.5,
                 remplissage=ENCRE, contour=ENCRE):
    """mode : plein, creux (lettres à colorier) ou contour (plein + bord)."""
    l = pdfmetrics.stringWidth(texte, police, taille)
    if mode in ("creux", "contour"):
        c.saveState()
        c.setLineJoin(1)
        c.setLineCap(1)
        t = c.beginText(x - l / 2, y)
        t.setFont(police, taille)
        t.setTextRenderMode(1)
        c.setStrokeColor(contour)
        c.setLineWidth(epaisseur)
        t.textOut(texte)
        c.drawText(t)
        c.restoreState()
    if mode in ("plein", "contour"):
        c.saveState()
        t = c.beginText(x - l / 2, y)
        t.setFont(police, taille)
        t.setTextRenderMode(0)
        c.setFillColor(remplissage)
        t.textOut(texte)
        c.drawText(t)
        c.restoreState()


def etoile(c, cx, cy, r, plein=False):
    import math
    p = c.beginPath()
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    c.saveState()
    c.setLineJoin(1)
    c.drawPath(p, stroke=1, fill=1 if plein else 0)
    c.restoreState()


def insecable(t):
    """Espaces insécables du français : évite un « ! » seul en début de ligne."""
    for signe in ("!", "?", ":", ";", "»"):
        t = t.replace(" " + signe, "\u00a0" + signe)
    return t.replace("« ", "«\u00a0")


# ---------------------------------------------------------------- images

def trouver_image(dossier, nom):
    for f in sorted(os.listdir(dossier)):
        base, ext = os.path.splitext(f)
        if ext.lower() not in EXTENSIONS:
            continue
        if base == nom or (base.isdigit() and nom.isdigit() and int(base) == int(nom)):
            return os.path.join(dossier, f)
    return None


def ouvrir_sur_blanc(chemin):
    im = ImageOps.exif_transpose(Image.open(chemin))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fond = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(fond, im)
    return im.convert("RGB")


def preparer_dessin(chemin, larg_pt, haut_pt, seuil, tmp, nom):
    """Nettoie un dessin : noir et blanc pur, marges blanches retirées,
    mis à la bonne taille en 300 DPI. Renvoie (fichier, largeur, hauteur, alertes)."""
    alertes = []
    gris = ouvrir_sur_blanc(chemin).convert("L")

    # Part de gris ou de couleur : un vrai dessin au trait est surtout blanc ou noir
    h = gris.histogram()
    total = sum(h)
    milieu = sum(h[60:200]) / total
    if milieu > 0.08:
        alertes.append("beaucoup de gris ou d'ombres (%d %% de l'image) : "
                       "vérifiez que le dessin reste net" % round(milieu * 100))

    # Retire les marges blanches
    masque = gris.point(lambda v: 255 if v < seuil else 0)
    boite = masque.getbbox()
    if not boite:
        raise ValueError("l'image est entièrement blanche")
    marge = int(0.02 * max(gris.size))
    boite = (max(0, boite[0] - marge), max(0, boite[1] - marge),
             min(gris.width, boite[2] + marge), min(gris.height, boite[3] + marge))
    gris = gris.crop(boite)

    # Mise à l'échelle pour tenir dans la zone
    echelle = min(larg_pt / gris.width, haut_pt / gris.height)
    larg, haut = gris.width * echelle, gris.height * echelle
    px_l, px_h = round(larg / IN * DPI), round(haut / IN * DPI)
    dpi_source = gris.width / (larg / IN)
    if dpi_source < 150:
        alertes.append("image trop petite (%d DPI une fois imprimée) : "
                       "agrandissez-la avec Upscayl avant de l'utiliser" % dpi_source)

    # Agrandir en gris puis passer en noir et blanc donne des traits bien lisses
    gris = gris.resize((px_l, px_h), Image.LANCZOS)
    nb = gris.point(lambda v: 255 if v >= seuil else 0).convert("1")
    sortie = os.path.join(tmp, nom + ".png")
    nb.save(sortie, dpi=(DPI, DPI), optimize=True)
    return sortie, larg, haut, alertes


def preparer_couleur(chemin, larg_pt, haut_pt, tmp, nom):
    """Illustration en couleur recadrée pour remplir la zone, en JPEG 300 DPI."""
    im = ouvrir_sur_blanc(chemin)
    px_l, px_h = round(larg_pt / IN * DPI), round(haut_pt / IN * DPI)
    alerte = None
    if min(im.width / px_l, im.height / px_h) < 0.5:
        alerte = "illustration de couverture trop petite : agrandissez-la avec Upscayl"
    im = ImageOps.fit(im, (px_l, px_h), Image.LANCZOS)
    sortie = os.path.join(tmp, nom + ".jpg")
    im.save(sortie, quality=92, dpi=(DPI, DPI))
    return sortie, alerte


# ---------------------------------------------------------------- intérieur

def zone(page_num):
    """Zone sûre (x, y, largeur, hauteur) selon que la page est à droite ou à gauche."""
    a_droite = page_num % 2 == 1
    gauche = MARGE_INT if a_droite else MARGE_EXT
    droite = MARGE_EXT if a_droite else MARGE_INT
    return gauche, MARGE_BAS, PAGE_W - gauche - droite, PAGE_H - MARGE_HAUT - MARGE_BAS


def page_titre(c, cfg, num, dessin):
    x, y, l, h = zone(num)
    cx = x + l / 2
    taille, lignes = ajuster(cfg["titre"], "Titre", l, 54, 2)
    yy = y + h - taille
    for ligne in lignes:
        texte_centre(c, cx, yy, ligne, "Titre", taille, mode="creux", epaisseur=2)
        yy -= taille * 1.15
    t2, l2 = ajuster(cfg["sous_titre"], "Titre", l, 34, 2)
    yy -= 10
    for ligne in l2:
        texte_centre(c, cx, yy, ligne, "Titre", t2, mode="creux", epaisseur=1.6)
        yy -= t2 * 1.2
    if dessin:
        f, dl, dh = dessin
        haut_dispo = yy - y - 90
        e = min(1, haut_dispo / dh, l * 0.8 / dl)
        c.drawImage(f, cx - dl * e / 2, y + 70 + (haut_dispo - dh * e) / 2, dl * e, dh * e)
    t3, l3 = ajuster(cfg["accroche"], "Texte", l, 18, 2)
    yy = y + 20 + (len(l3) - 1) * t3 * 1.3
    for ligne in l3:
        texte_centre(c, cx, yy, ligne, "Texte", t3)
        yy -= t3 * 1.3


def page_mentions(c, cfg, num):
    x, y, l, h = zone(num)
    style = ParagraphStyle("m", fontName="Texte", fontSize=11, leading=16,
                           textColor=ENCRE, alignment=1)
    textes = [
        "<b>%s</b><br/>%s" % (escape(cfg["titre"]), escape(cfg["sous_titre"])),
        "© %s %s. Tous droits réservés." % (cfg["annee"], escape(cfg["auteur"])),
        "Aucune partie de ce livre ne peut être reproduite, copiée ou diffusée, "
        "sous quelque forme que ce soit, sans l'autorisation écrite de l'auteur, "
        "sauf pour un usage personnel et familial.",
        escape(cfg.get("editeur", "")),
    ]
    f = Frame(x, y, l, h * 0.35, showBoundary=0)
    f.addFromList([Paragraph(t, style) for t in textes if t] , c)


def page_appartient(c, cfg, num):
    x, y, l, h = zone(num)
    cx = x + l / 2
    c.setStrokeColor(ENCRE)
    c.setFillColor(white)
    c.setLineWidth(3)
    c.roundRect(x + 10, y + 10, l - 20, h - 20, 30)
    c.setLineWidth(1.6)
    for i, (ex, ey) in enumerate([(0.18, 0.88), (0.82, 0.88), (0.18, 0.14),
                                  (0.82, 0.14), (0.5, 0.92)]):
        etoile(c, x + l * ex, y + h * ey, 28 if i < 4 else 36)
    texte_centre(c, cx, y + h * 0.66, "Ce livre", "Titre", 60, mode="creux", epaisseur=2)
    texte_centre(c, cx, y + h * 0.66 - 70, "appartient à", "Titre", 60, mode="creux",
                 epaisseur=2)
    c.setLineWidth(2)
    c.setDash(2, 8)
    c.line(x + l * 0.15, y + h * 0.36, x + l * 0.85, y + h * 0.36)
    c.setDash()


def page_conseils(c, cfg, num):
    x, y, l, h = zone(num)
    style_t = ParagraphStyle("t", fontName="Titre", fontSize=24, leading=30,
                             textColor=ENCRE, alignment=1, spaceAfter=18)
    style = ParagraphStyle("c", fontName="Texte", fontSize=13, leading=19,
                           textColor=ENCRE, leftIndent=18, bulletIndent=0, bulletFontName="Texte",
                           spaceAfter=10)
    conseils = [
        "Chaque dessin est imprimé sur une page à part : le dos reste blanc.",
        "Avec des feutres, glisse une feuille de carton sous la page pour protéger "
        "la page suivante.",
        "Les crayons de couleur, les feutres et les craies grasses fonctionnent très bien.",
        "Commence par la page « Teste tes couleurs » pour voir le rendu de tes feutres.",
        "Pas besoin de rester dans les traits : il n'y a pas de fautes en coloriage !",
        "À la fin du cahier, un diplôme t'attend.",
    ]
    contenu = [Paragraph("Petits conseils", style_t)] + [
        Paragraph(escape(insecable(t)), style, bulletText="•") for t in conseils]
    f = Frame(x + l * 0.08, y + h * 0.2, l * 0.84, h * 0.6, showBoundary=0)
    f.addFromList(contenu, c)


def page_test_couleurs(c, cfg, num):
    x, y, l, h = zone(num)
    cx = x + l / 2
    texte_centre(c, cx, y + h - 60, "Teste tes couleurs", "Titre", 44, mode="creux",
                 epaisseur=2)
    c.setStrokeColor(ENCRE)
    c.setLineWidth(2)
    cols, rangs = 4, 6
    zone_h = h - 130
    pas_x, pas_y = l / cols, zone_h / rangs
    r = min(pas_x, pas_y) * 0.38
    formes = ["rond", "coeur", "etoile", "carre"]
    for j in range(rangs):
        for i in range(cols):
            px = x + pas_x * (i + 0.5)
            py = y + pas_y * (rangs - j - 0.5)
            forme = formes[(i + j) % 4]
            if forme == "rond":
                c.circle(px, py, r, stroke=1, fill=0)
            elif forme == "carre":
                c.roundRect(px - r * 0.85, py - r * 0.85, r * 1.7, r * 1.7, 10, stroke=1,
                            fill=0)
            elif forme == "etoile":
                etoile(c, px, py, r * 1.1)
            else:
                p = c.beginPath()
                p.moveTo(px, py - r * 0.95)
                p.curveTo(px - r * 1.6, py + r * 0.1, px - r * 0.7, py + r * 1.3, px,
                          py + r * 0.45)
                p.curveTo(px + r * 0.7, py + r * 1.3, px + r * 1.6, py + r * 0.1, px,
                          py - r * 0.95)
                c.drawPath(p, stroke=1, fill=0)


def page_dessin(c, cfg, num, dessin, legende):
    x, y, l, h = zone(num)
    bas = y + (HAUTEUR_LEGENDE if legende else 0)
    haut = h - (HAUTEUR_LEGENDE if legende else 0)
    if dessin is None:
        c.setStrokeColor(HexColor("#CC0000"))
        c.setDash(6, 6)
        c.rect(x, bas, l, haut)
        c.setDash()
        texte_centre(c, x + l / 2, bas + haut / 2, "IMAGE MANQUANTE", "Titre", 30,
                     remplissage=HexColor("#CC0000"))
    else:
        f, dl, dh = dessin
        c.drawImage(f, x + (l - dl) / 2, bas + (haut - dh) / 2, dl, dh)
    if legende:
        taille, _ = ajuster(legende, "Titre", l, 30, 1)
        texte_centre(c, x + l / 2, y + 12, legende, "Titre", taille, mode="creux",
                     epaisseur=1.4)


def page_verso(c, cfg, num):
    note = cfg.get("note_verso")
    if note:
        x, y, l, h = zone(num)
        c.setFillColor(HexColor("#B0B0B0"))
        c.setFont("Texte", 9)
        c.drawCentredString(x + l / 2, y, note)


def page_diplome(c, cfg, num):
    x, y, l, h = zone(num)
    cx = x + l / 2
    c.setStrokeColor(ENCRE)
    c.setLineWidth(4)
    c.roundRect(x + 6, y + 6, l - 12, h - 12, 24)
    c.setLineWidth(1.5)
    c.roundRect(x + 18, y + 18, l - 36, h - 36, 18)
    c.setLineWidth(2)
    etoile(c, cx, y + h * 0.8, 70)
    texte_centre(c, cx, y + h * 0.62, "DIPLÔME", "Titre", 70, mode="creux", epaisseur=2.2)
    texte_centre(c, cx, y + h * 0.62 - 50, "du super coloriste", "Titre", 32,
                 mode="creux", epaisseur=1.6)
    texte_centre(c, cx, y + h * 0.42, "Bravo ! Tu as colorié tout le cahier.", "Texte", 18)
    c.setFillColor(ENCRE)
    c.setFont("Texte", 16)
    c.drawString(x + l * 0.15, y + h * 0.30, "Prénom :")
    c.drawString(x + l * 0.15, y + h * 0.20, "Date :")
    c.setDash(2, 7)
    c.line(x + l * 0.33, y + h * 0.30 - 4, x + l * 0.85, y + h * 0.30 - 4)
    c.line(x + l * 0.33, y + h * 0.20 - 4, x + l * 0.85, y + h * 0.20 - 4)
    c.setDash()


def page_merci(c, cfg, num):
    x, y, l, h = zone(num)
    cx = x + l / 2
    texte_centre(c, cx, y + h * 0.62, "Merci !", "Titre", 60)
    style = ParagraphStyle("m", fontName="Texte", fontSize=15, leading=22,
                           textColor=ENCRE, alignment=1)
    texte = ("Nous espérons que ce cahier a apporté de beaux moments de coloriage. "
             "<br/><br/>Si votre enfant l'a aimé, un petit avis sur Amazon nous aide "
             "énormément : c'est grâce à vous que nous pouvons créer de nouveaux cahiers."
             "<br/><br/>— %s" % escape(cfg["auteur"]))
    f = Frame(x + l * 0.1, y + h * 0.15, l * 0.8, h * 0.4, showBoundary=0)
    f.addFromList([Paragraph(insecable(texte), style)], c)


def fabriquer_interieur(cfg, dessins, chemin):
    """dessins : liste de (dessin ou None, légende). Renvoie le nombre de pages."""
    c = canvas.Canvas(chemin, pagesize=(PAGE_W, PAGE_H), initialFontName="Texte")
    c.setTitle(cfg["titre"] + " – " + cfg["sous_titre"])
    c.setAuthor(cfg["auteur"])
    num = 1

    def suivante():
        nonlocal num
        c.showPage()
        num += 1

    premier = next((d for d, _ in dessins if d), None)
    page_titre(c, cfg, num, premier); suivante()
    page_mentions(c, cfg, num); suivante()
    page_appartient(c, cfg, num); suivante()
    page_conseils(c, cfg, num); suivante()
    page_test_couleurs(c, cfg, num); suivante()
    page_verso(c, cfg, num); suivante()
    for dessin, legende in dessins:
        page_dessin(c, cfg, num, dessin, legende); suivante()
        page_verso(c, cfg, num); suivante()
    page_diplome(c, cfg, num); suivante()
    page_merci(c, cfg, num)
    if num % 2:
        suivante()
    c.save()
    return num


# ---------------------------------------------------------------- couverture

def fabriquer_couverture(cfg, nb_pages, art, vignettes, nb_dessins, chemin):
    fp = FOND_PERDU * IN
    tranche = nb_pages * EPAISSEUR[cfg.get("papier", "blanc")] * IN
    W = 2 * fp + 2 * PAGE_W + tranche
    H = 2 * fp + PAGE_H
    x_tranche = fp + PAGE_W
    x_devant = x_tranche + tranche
    c = canvas.Canvas(chemin, pagesize=(W, H), initialFontName="Texte")
    c.setTitle(cfg["titre"] + " – couverture")
    c.setAuthor(cfg["auteur"])
    p1, p2 = cfg["couleur_principale"], cfg["couleur_secondaire"]
    sur = 0.5 * IN  # garder les textes à l'abri de la coupe

    # Fonds
    c.setFillColor(couleur(p2))
    c.rect(0, 0, x_tranche, H, stroke=0, fill=1)
    c.setFillColor(couleur(p1))
    c.rect(x_devant, 0, W - x_devant, H, stroke=0, fill=1)
    c.setFillColor(fonce(p1, 0.2))
    c.rect(x_tranche, 0, tranche, H, stroke=0, fill=1)

    # Pois décoratifs
    rnd = random.Random(7)
    c.saveState()
    c.setFillColor(white)
    c.setFillAlpha(0.16)
    for x0, x1 in ((0, x_tranche), (x_devant, W)):
        for _ in range(38):
            c.circle(rnd.uniform(x0, x1), rnd.uniform(0, H), rnd.uniform(8, 26), stroke=0,
                     fill=1)
    c.restoreState()

    # ---- Devant
    gx, gl = x_devant + sur, PAGE_W - 2 * sur
    cx = x_devant + PAGE_W / 2
    haut = H - fp - sur
    taille, lignes = ajuster(cfg["titre"], "Titre", gl, 60, 2)
    yy = haut - taille * 0.85
    for ligne in lignes:
        texte_centre(c, cx, yy, ligne, "Titre", taille, mode="contour", epaisseur=9,
                     remplissage=HexColor(cfg["couleur_texte_titre"]),
                     contour=fonce(p1, 0.55))
        yy -= taille * 1.08

    # Bandeau sous-titre
    t2, l2 = ajuster(cfg["sous_titre"], "Titre", gl - 60, 36, 1)
    bh = t2 * 1.7
    yb = yy - bh + t2 * 0.55
    c.setFillColor(couleur(p2))
    c.setStrokeColor(white)
    c.setLineWidth(4)
    lb = pdfmetrics.stringWidth(l2[0], "Titre", t2) + 70
    c.roundRect(cx - lb / 2, yb, lb, bh, bh / 2, stroke=1, fill=1)
    texte_centre(c, cx, yb + bh / 2 - t2 * 0.35, l2[0], "Titre", t2, remplissage=white)

    # Carte illustration
    bas_carte = fp + sur + 60
    haut_carte = yb - 22 - bas_carte
    lc = gl
    c.setFillColor(white)
    c.setStrokeColor(fonce(p1, 0.3))
    c.setLineWidth(5)
    c.roundRect(gx, bas_carte, lc, haut_carte, 28, stroke=1, fill=1)
    if art and art[0] == "couleur":
        c.saveState()
        p = c.beginPath()
        p.roundRect(gx + 8, bas_carte + 8, lc - 16, haut_carte - 16, 22)
        c.clipPath(p, stroke=0, fill=0)
        c.drawImage(art[1], gx + 8, bas_carte + 8, lc - 16, haut_carte - 16)
        c.restoreState()
    elif art:
        f, dl, dh = art[1]
        e = min((lc - 50) / dl, (haut_carte - 50) / dh)
        c.drawImage(f, gx + (lc - dl * e) / 2, bas_carte + (haut_carte - dh * e) / 2,
                    dl * e, dh * e)

    # Pastille « 50 dessins »
    r = 0.78 * IN
    px, py = gx + lc - r * 0.55, bas_carte + haut_carte - r * 0.35
    c.setFillColor(HexColor("#FFD23F"))
    c.setStrokeColor(white)
    c.setLineWidth(5)
    c.circle(px, py, r, stroke=1, fill=1)
    texte_centre(c, px, py + 2, str(nb_dessins), "Titre", 44, remplissage=ENCRE)
    texte_centre(c, px, py - 24, "dessins", "Titre", 17, remplissage=ENCRE)

    # Accroche en bas
    t3, l3 = ajuster(cfg["accroche"], "Titre", gl, 22, 1)
    texte_centre(c, cx, fp + sur + 18, l3[0], "Titre", t3, mode="contour", epaisseur=5,
                 remplissage=white, contour=fonce(p1, 0.55))

    # ---- Dos (quatrième de couverture)
    dx, dl_ = fp + sur, PAGE_W - 2 * sur
    texte_centre(c, fp + PAGE_W / 2, H - fp - sur - 36, cfg["sous_titre"], "Titre",
                 ajuster(cfg["sous_titre"], "Titre", dl_, 38, 1)[0], mode="contour",
                 epaisseur=7, remplissage=white, contour=fonce(p2, 0.5))
    # Vignettes
    vy = H - fp - sur - 70 - 2.3 * IN
    n = len(vignettes)
    if n:
        pas = dl_ / n
        cote = min(pas - 14, 2.3 * IN)
        for i, (f, wv, hv) in enumerate(vignettes):
            vx = dx + pas * i + (pas - cote) / 2
            c.setFillColor(white)
            c.setStrokeColor(fonce(p2, 0.3))
            c.setLineWidth(3)
            c.roundRect(vx, vy, cote, cote, 14, stroke=1, fill=1)
            e = min((cote - 16) / wv, (cote - 16) / hv)
            c.drawImage(f, vx + (cote - wv * e) / 2, vy + (cote - hv * e) / 2, wv * e, hv * e)
    # Texte de présentation
    bas_texte = fp + 1.2 * IN + 0.5 * IN  # au-dessus de la zone du code-barres
    carte_h = vy - 24 - bas_texte
    c.setFillColor(white)
    c.setStrokeColor(fonce(p2, 0.3))
    c.setLineWidth(3)
    c.roundRect(dx, bas_texte, dl_, carte_h, 22, stroke=1, fill=1)
    corps = escape(insecable(cfg["texte_quatrieme"])).replace("\n", "<br/>")
    for taille in range(17, 9, -1):
        style = ParagraphStyle("q", fontName="Texte", fontSize=taille,
                               leading=taille * 1.4, textColor=ENCRE)
        para = Paragraph(corps, style)
        _, ph = para.wrap(dl_ - 60, carte_h - 50)
        if ph <= carte_h - 50:
            break
    para.drawOn(c, dx + 30, bas_texte + (carte_h - ph) / 2)

    # ---- Tranche (texte autorisé par KDP à partir de 79 pages)
    if nb_pages >= 79:
        taille = min(16, (tranche - 0.125 * IN) * 0.75)
        if taille >= 6:
            texte = "%s – %s" % (cfg["sous_titre"], cfg["auteur"])
            c.saveState()
            c.translate(x_tranche + tranche / 2, H / 2)
            c.rotate(-90)
            c.setFillColor(white)
            c.setFont("Titre", taille)
            c.drawCentredString(0, -taille * 0.35, texte)
            c.restoreState()
    c.save()
    return W / IN, H / IN, tranche / IN


# ---------------------------------------------------------------- aperçus

def apercus(sortie, cfg, nb_pages, larg_couv, tranche):
    if not shutil.which("pdftoppm"):
        print("  (pdftoppm absent : aperçus PNG non créés)")
        return
    base = os.path.join(sortie, "apercu_couverture")
    subprocess.run(["pdftoppm", "-png", "-r", "60", "-singlefile",
                    os.path.join(sortie, "couverture.pdf"), base], check=True)
    im = Image.open(base + ".png").convert("RGB")
    d = ImageDraw.Draw(im)
    k = im.width / larg_couv
    fp = FOND_PERDU * k
    for xx in (fp, im.width - fp, (FOND_PERDU + 8.5) * k, (FOND_PERDU + 8.5 + tranche) * k):
        d.line([(xx, 0), (xx, im.height)], fill=(255, 0, 0), width=1)
    for yy in (fp, im.height - fp):
        d.line([(0, yy), (im.width, yy)], fill=(255, 0, 0), width=1)
    # zone réservée au code-barres
    bx1 = (FOND_PERDU + 8.5 - 0.25) * k
    by1 = im.height - fp - 0.25 * k
    d.rectangle([bx1 - 2 * k, by1 - 1.2 * k, bx1, by1], outline=(0, 0, 255), width=2)
    im.save(base + ".png")

    pages = os.path.join(tempfile.mkdtemp(), "p")
    subprocess.run(["pdftoppm", "-png", "-r", "16", "-f", "1", "-l", "12",
                    os.path.join(sortie, "interieur.pdf"), pages], check=True)
    fichiers = sorted(f for f in os.listdir(os.path.dirname(pages)))
    imgs = [Image.open(os.path.join(os.path.dirname(pages), f)) for f in fichiers]
    if imgs:
        w, h = imgs[0].size
        planche = Image.new("RGB", (6 * (w + 8) + 8, 2 * (h + 8) + 8), (200, 200, 200))
        for i, p in enumerate(imgs):
            planche.paste(p, (8 + (i % 6) * (w + 8), 8 + (i // 6) * (h + 8)))
        planche.save(os.path.join(sortie, "apercu_interieur.png"))


# ---------------------------------------------------------------- principal

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(ICI, "livre.json"))
    ap.add_argument("--images", default=os.path.join(ICI, "images"))
    ap.add_argument("--sortie", default=os.path.join(ICI, "sortie"))
    ap.add_argument("--brouillon", action="store_true",
                    help="continuer même si des images manquent")
    a = ap.parse_args()

    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    polices()
    os.makedirs(a.images, exist_ok=True)
    os.makedirs(a.sortie, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="cahier_")
    seuil = int(cfg.get("seuil_noir_et_blanc", 170))

    pages = cfg.get("pages") or []
    if not pages:
        noms = sorted(os.path.splitext(f)[0] for f in os.listdir(a.images)
                      if f.lower().endswith(EXTENSIONS)
                      and not f.lower().startswith("couverture"))
        pages = [{"image": n, "legende": ""} for n in noms]
    if not pages:
        sys.exit("Aucune image trouvée dans %s" % a.images)

    # Zone d'un dessin (identique à gauche et à droite)
    zl = PAGE_W - MARGE_INT - MARGE_EXT
    zh = PAGE_H - MARGE_HAUT - MARGE_BAS - (HAUTEUR_LEGENDE if cfg.get("legendes") else 0)

    print("Préparation des dessins…")
    dessins, manquantes, alertes = [], [], []
    for p in pages:
        chemin = trouver_image(a.images, p["image"])
        legende = p.get("legende", "") if cfg.get("legendes") else ""
        if not chemin:
            manquantes.append(p["image"])
            dessins.append((None, legende))
            continue
        try:
            f, l, h, al = preparer_dessin(chemin, zl, zh, seuil, tmp, "d" + p["image"])
        except Exception as e:
            sys.exit("Problème avec %s : %s" % (os.path.basename(chemin), e))
        alertes += ["%s : %s" % (os.path.basename(chemin), x) for x in al]
        dessins.append(((f, l, h), legende))

    if manquantes:
        print("Images manquantes dans %s : %s" % (a.images, ", ".join(manquantes)))
        if not a.brouillon:
            sys.exit("Ajoutez-les, ou relancez avec --brouillon pour un essai.")

    print("Fabrication de l'intérieur…")
    nb_pages = fabriquer_interieur(cfg, dessins, os.path.join(a.sortie, "interieur.pdf"))
    if nb_pages < 24:
        alertes.append("le livre n'a que %d pages : KDP demande au moins 24 pages" % nb_pages)

    print("Fabrication de la couverture…")
    art = None
    chemin_art = trouver_image(a.images, "couverture")
    if chemin_art:
        f, al = preparer_couleur(chemin_art, PAGE_W - 1 * IN - 16, 6 * IN, tmp, "art")
        art = ("couleur", f)
        if al:
            alertes.append(al)
    else:
        premier = next((d for d, _ in dessins if d), None)
        art = ("trait", premier) if premier else None
    presents = [d for d, _ in dessins if d]
    choix = [presents[int(i * len(presents) / 4)] for i in range(4)] if len(presents) >= 4 \
        else presents
    larg, haut, tranche = fabriquer_couverture(cfg, nb_pages, art, choix, len(pages),
                                               os.path.join(a.sortie, "couverture.pdf"))
    apercus(a.sortie, cfg, nb_pages, larg, tranche)
    shutil.rmtree(tmp, ignore_errors=True)

    print()
    print("Terminé !")
    print("  Intérieur  : sortie/interieur.pdf  (%d pages, 8,5 x 11 po, sans fond perdu)"
          % nb_pages)
    print("  Couverture : sortie/couverture.pdf (%.3f x %.3f po, tranche %.3f po, papier %s)"
          % (larg, haut, tranche, cfg.get("papier", "blanc")))
    if alertes:
        print()
        print("À vérifier :")
        for x in alertes:
            print("  - " + x)


if __name__ == "__main__":
    main()
