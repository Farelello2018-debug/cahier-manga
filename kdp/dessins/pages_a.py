from perso import *


def arbre(x, y_sol=SOL, haut=520, r=150, tronc=46, fruits=False):
    s = P(f"M{f(x-tronc)} {f(y_sol)} Q{f(x-tronc*0.6)} {f(y_sol-haut*0.5)} {f(x-tronc*0.7)} {f(y_sol-haut)} "
          f"L{f(x+tronc*0.7)} {f(y_sol-haut)} Q{f(x+tronc*0.6)} {f(y_sol-haut*0.5)} {f(x+tronc)} {f(y_sol)} Z")
    s += P(bosses(x, y_sol - haut - r * 0.55, r, r * 0.85, 9, 0.22))
    if fruits:
        for dx, dy in fruits:
            s += C(x + dx, y_sol - haut - r * 0.55 + dy, 20, "#fff", FIN)
    return s


def mare(cx, cy, rx=170, ry=48):
    s = E(cx, cy, rx, ry)
    s += Ln(f"M{f(cx-rx*0.5)} {f(cy)} q30 -14 60 0 M{f(cx+rx*0.1)} {f(cy+14)} q30 -14 60 0", FIN)
    return s


def goutte(cx, cy, r=16):
    return P(f"M{f(cx)} {f(cy-r*1.8)} Q{f(cx+r*1.1)} {f(cy-r*0.2)} {f(cx+r)} {f(cy+r*0.3)} "
             f"A{f(r)} {f(r)} 0 1 1 {f(cx-r)} {f(cy+r*0.3)} Q{f(cx-r*1.1)} {f(cy-r*0.2)} {f(cx)} {f(cy-r*1.8)} Z", "#fff", FIN)


def feuille(cx, cy, l=60, rot=0):
    return (f'<g transform="rotate({rot} {f(cx)} {f(cy)})">'
            + P(f"M{f(cx-l/2)} {f(cy)} Q{f(cx)} {f(cy-l*0.45)} {f(cx+l/2)} {f(cy)} Q{f(cx)} {f(cy+l*0.45)} {f(cx-l/2)} {f(cy)} Z", "#fff", FIN)
            + Ln(f"M{f(cx-l/2)} {f(cy)} L{f(cx+l*0.3)} {f(cy)}", 5) + "</g>")


def queue_touffe(x0, y0, x1, y1, cx, cy, r=34):
    return Ln(f"M{f(x0)} {f(y0)} Q{f(cx)} {f(cy)} {f(x1)} {f(y1)}") + P(bosses(x1, y1 - r * 0.3, r * 0.8, r, 7, 0.25))


# ------------------------------------------------------------ 01 lion
def p01():
    o = dict(fond=prairie())
    o["queue"] = queue_touffe(640, 1000, 790, 860, 790, 1010)
    o["derriere_tete"] = P(bosses(500, 505, 268, 252, 15, 0.2)) + oreilles_rondes(dx=150, dy=-150, r=50)
    o["museau"] = E(455, 578, 52, 40, "#fff", 0, FIN) + E(545, 578, 52, 40, "#fff", 0, FIN)
    o["visage"] = yeux(500, 500) + joues(500, 560, 130) + nez(500, 540, 40, 26) + Ln("M500 566 L500 580", FIN) + \
        bouche(500, 588, 26, "sourire")
    o["motif_tete"] = Ln("M480 365 l0 26 M500 360 l0 30 M520 365 l0 26", 7)
    return animal(o)


# ------------------------------------------------------------ 02 éléphant
def p02():
    s = soleil(130, 140) + nuage(800, 130, 160) + sol() + mare(200, 1185, 170, 50) + herbe(860, 1230) + fleur(880, 1100, 24, 50)
    o = dict(fond=s, bras="bas", nez=False)
    o["derriere_tete"] = E(290, 500, 150, 175, "#fff", -12) + E(290, 505, 100, 125, "#fff", -12, FIN) + \
        E(710, 500, 150, 175, "#fff", 12) + E(710, 505, 100, 125, "#fff", 12, FIN)
    o["visage"] = yeux(500, 470, 82) + joues(500, 545, 140)
    trompe = [(500, 520), (500, 620), (506, 715), (545, 778), (605, 782), (648, 738), (660, 680)]
    o["devant"] = P(tube(trompe, [92, 82, 72, 64, 58, 54, 52])) + E(662, 672, 26, 16, "#fff", -80, FIN) + \
        Ln("M478 620 q22 7 44 0 M482 680 q22 7 44 -2", 6) + bouche(430, 600, 22, "sourire") + \
        "".join(goutte(x, y, r) for x, y, r in [(740, 640, 16), (790, 590, 14), (700, 590, 13), (820, 660, 12), (760, 530, 12)])
    o["premier_plan"] = ""
    return animal(o)


# ------------------------------------------------------------ 03 girafe
def taches(zone, n, seed, r=26):
    import random
    rnd = random.Random(seed)
    s = ""
    for x, y in zone:
        pts = []
        k = rnd.randint(5, 7)
        for i in range(k):
            t = math.radians(i * 360 / k + rnd.uniform(-15, 15))
            rr = r * rnd.uniform(0.75, 1.15)
            pts.append((x + rr * math.cos(t), y + rr * 0.85 * math.sin(t)))
        s += P(lisse(pts), "#fff", FIN)
    return s


def p03():
    s = sol() + soleil(130, 150) + herbe(120, 1215) + fleur(170, 1100, 24, 50)
    s += P("M760 1150 Q770 700 790 420 L850 420 Q860 700 880 1150 Z")
    s += P(bosses(800, 330, 175, 140, 11, 0.2))
    for x, y, r in [(700, 300, 22), (760, 380, 20), (880, 270, 20), (840, 400, 18)]:
        s += feuille(x, y, 56, -30 + x % 60)
    o = dict(fond=s, hx=440, hy=330, hrx=150, hry=128, bx=480, by=930, brx=160, bry=168)
    o["derriere_corps"] = P("M385 820 Q370 600 385 430 L500 430 Q510 600 560 800 Z")
    o["motif_corps"] = taches([(420, 870), (540, 860), (610, 960), (395, 990), (470, 520), (430, 650), (500, 740)], 7, 3, 28)
    o["derriere_tete"] = Ln("M395 215 L385 150 M485 215 L495 150", TRAIT) + C(383, 140, 20) + C(497, 140, 20) + \
        E(285, 280, 62, 26, "#fff", -25) + E(595, 280, 62, 26, "#fff", 25)
    o["museau"] = E(440, 405, 110, 62, "#fff", 0, FIN + 1) + E(405, 395, 10, 6, "#111", 0, 5) + E(475, 395, 10, 6, "#111", 0, 5)
    o["visage"] = yeux(440, 305, 62, 27, 33) + joues(440, 360, 100, 22, 13) + bouche(440, 425, 26, "sourire")
    o["devant"] = feuille(570, 430, 70, 20) + Ln("M520 425 L545 428", FIN)
    o["pieds"] = True
    return animal(o)


# ------------------------------------------------------------ 04 panda
def p04():
    s = sol() + nuage(800, 140, 160) + nuage(220, 170, 120)
    s += P("M240 1150 Q230 1030 330 1010 Q500 985 670 1010 Q770 1030 760 1150 Z") + Ln("M300 1080 q40 -14 80 0 M610 1095 q40 -16 80 -2", FIN)
    s += herbe(120, 1200) + herbe(880, 1210)
    for x in (110, 890):
        s += P(f"M{x-18} 1150 L{x-16} 640 L{x+16} 640 L{x+18} 1150 Z") + Ln(f"M{x-17} 860 l34 0 M{x-17} 1000 l34 0 M{x-17} 740 l34 0", FIN)
        s += feuille(x + (40 if x < 500 else -40), 700, 70, -30 if x < 500 else 210)
    o = dict(fond=s, bras="tenir")
    o["derriere_tete"] = oreilles_rondes(dx=160, dy=-145, r=64, interieur=False)
    o["motif_tete"] = E(420, 522, 48, 62, "#fff", 35, FIN + 1) + E(580, 522, 48, 62, "#fff", -35, FIN + 1)
    o["objet"] = P("M520 960 L528 640 L560 640 L556 960 Z") + Ln("M524 760 l34 0 M526 860 l32 0", FIN) + \
        feuille(600, 640, 70, -40) + feuille(495, 650, 60, 220)
    o["motif_corps"] = ""
    o["visage"] = yeux(500, 515, 78, 26, 30) + joues(500, 578, 128) + nez(500, 565, 36, 22) + \
        Ln("M500 587 L500 597", FIN) + bouche(500, 598, 28, "w")
    return animal(o)


# ------------------------------------------------------------ 05 koala
def p05():
    s = sol() + soleil(120, 140)
    s += P("M455 1150 Q470 600 455 60 L545 60 Q530 600 545 1150 Z") + Ln("M480 300 q12 30 0 60 M520 760 q-12 30 0 60", FIN)
    s += P("M545 280 Q680 230 820 200 L826 222 Q690 256 545 320 Z")
    for x, y, r in [(700, 205, -20), (780, 180, 10), (830, 240, 60), (650, 270, 40)]:
        s += feuille(x, y, 60, r)
    s += herbe(150, 1215) + fleur(860, 1100, 24, 50) + herbe(720, 1240, 0.8)
    o = dict(fond=s, bras="tenir", nez=False)
    o["derriere_tete"] = P(bosses(300, 410, 95, 90, 9, 0.18)) + C(300, 415, 50, "#fff", FIN) + \
        P(bosses(700, 410, 95, 90, 9, 0.18)) + C(700, 415, 50, "#fff", FIN)
    o["visage"] = yeux(500, 500, 92, 26, 31) + joues(500, 590, 140) + E(500, 560, 46, 58, "#111") + \
        f'<ellipse cx="488" cy="535" rx="12" ry="16" fill="#fff" stroke="none"/>' + bouche(500, 640, 26, "sourire")
    o["devant_corps"] = ""
    return animal(o)


# ------------------------------------------------------------ 06 singe
def banane(cx, cy, rot=0):
    arc = [(cx - 110, cy - 40), (cx - 70, cy + 15), (cx, cy + 40), (cx + 70, cy + 15), (cx + 110, cy - 40)]
    s = f'<g transform="rotate({rot} {cx} {cy})">' + P(tube(arc, [14, 44, 56, 44, 14]))
    s += Ln(f"M{cx-80} {cy-5} Q{cx} {cy+45} {cx+80} {cy-5}", 6)
    s += P(f"M{cx+104} {cy-42} L{cx+118} {cy-70} L{cx+132} {cy-62} L{cx+116} {cy-36} Z", "#fff", FIN)
    return s + "</g>"


def p06():
    s = sol() + nuage(800, 130, 160)
    s += Ln("M90 0 Q130 300 90 560 Q70 700 120 820", TRAIT) + Ln("M910 0 Q860 260 900 480", TRAIT)
    for x, y, r in [(115, 160, 30), (95, 360, -30), (110, 520, 40), (895, 120, 150), (880, 300, 200), (900, 440, 160)]:
        s += feuille(x + (30 if x < 500 else -30), y, 64, r)
    s += fleur(160, 1100, 24, 50) + herbe(860, 1220) + tulipe(840, 1100, 50)
    o = dict(fond=s, bras="bas", nez=False, hrx=200, hry=180)
    o["queue"] = Ln("M650 1000 Q800 980 790 860 Q780 780 720 800 Q690 820 720 850", TRAIT)
    o["derriere_tete"] = C(290, 520, 62) + C(290, 520, 34, "#fff", FIN) + C(710, 520, 62) + C(710, 520, 34, "#fff", FIN)
    o["motif_tete"] = P("M500 420 C450 370 340 400 350 500 C355 610 420 660 500 660 C580 660 645 610 650 500 C660 400 550 370 500 420 Z", "#fff", FIN + 1)
    o["visage"] = yeux(500, 505, 66, 27, 32) + joues(500, 590, 105, 22, 13) + \
        E(488, 565, 6, 4, "#111", 0, 4) + E(512, 565, 6, 4, "#111", 0, 4) + bouche(500, 590, 36, "sourire")
    o["motif_tete"] += Ln("M470 330 q15 -30 30 0 q15 -30 30 0", FIN)
    o["devant_corps"] = banane(495, 860, -15)
    return animal(o)


# ------------------------------------------------------------ 07 tigre
def pelote(cx, cy, r=80, fil=True):
    s = C(cx, cy, r)
    s += Ln(f"M{f(cx-r*0.8)} {f(cy-r*0.3)} Q{f(cx)} {f(cy-r*0.9)} {f(cx+r*0.7)} {f(cy-r*0.5)} "
            f"M{f(cx-r*0.9)} {f(cy+r*0.15)} Q{f(cx)} {f(cy-r*0.4)} {f(cx+r*0.95)} {f(cy)} "
            f"M{f(cx-r*0.6)} {f(cy+r*0.65)} Q{f(cx+r*0.1)} {f(cy+r*0.05)} {f(cx+r*0.8)} {f(cy+r*0.5)}", FIN)
    if fil:
        s += Ln(f"M{f(cx-r*0.2)} {f(cy+r)} Q{f(cx-r*0.9)} {f(cy+r*1.5)} {f(cx-r*1.8)} {f(cy+r*1.1)} T{f(cx-r*3)} {f(cy+r*1.3)}", FIN)
    return s


def p07():
    s = sol() + nuage(820, 140, 150) + soleil(130, 150) + herbe(120, 1220) + herbe(560, 1245, 0.8) + fleur(880, 1110, 22, 45)
    o = dict(fond=s)
    o["queue"] = P("M640 1010 Q790 1010 800 880 Q805 820 770 800 Q740 790 735 820 Q760 840 755 880 Q745 960 630 960 Z") + \
        Ln("M760 940 l30 18 M780 880 l34 4 M765 830 l30 -10", FIN)
    o["derriere_tete"] = oreilles_rondes(dx=160, dy=-140, r=58)
    rayure = lambda x, y, l, rot: f'<g transform="rotate({rot} {x} {y})">' + P(f"M{x} {y-12} Q{x+l*0.6} {y-8} {x+l} {y} Q{x+l*0.6} {y+8} {x} {y+12} Z", "#111", 4) + "</g>"
    o["motif_tete"] = rayure(500, 318, 60, 90) + rayure(455, 325, 48, 75) + rayure(545, 325, 48, 105) + \
        rayure(287, 470, 70, 5) + rayure(290, 525, 60, -5) + rayure(713, 470, 70, 175) + rayure(710, 525, 60, 185)
    o["museau"] = coussin_museau(500, 585, 82, 52)
    o["visage"] = yeux(500, 500) + joues(500, 560, 135) + nez(500, 555, 36, 22) + Ln("M500 577 L500 585", FIN) + bouche(500, 586, 28, "w") + moustaches(500, 590)
    o["motif_corps"] = rayure(333, 800, 60, 10) + rayure(335, 860, 55, 0) + rayure(667, 800, 60, 170) + rayure(665, 860, 55, 180)
    o["premier_plan"] = pelote(790, 1080, 72)
    return animal(o)


# ------------------------------------------------------------ 08 zèbre
def p08():
    s = sol() + soleil(840, 150) + nuage(200, 160, 160) + herbe(120, 1220) + herbe(880, 1230) + fleur(160, 1100, 22, 50) + fleur(860, 1110, 22, 45)
    o = dict(fond=s, nez=False, hrx=195, hry=200)
    o["derriere_tete"] = oreilles_pointues(dx=120, haut=120, larg=55, dy=-140, pente=-0.15) + \
        P("M430 330 L420 260 L455 285 L470 225 L490 270 L510 215 L525 270 L548 228 L556 285 L585 262 L572 330 Z")
    o["motif_tete"] = Ln("M330 420 q30 -10 50 10 M320 480 q30 -10 55 10 M670 420 q-30 -10 -50 10 M680 480 q-30 -10 -55 10 M470 330 q30 10 60 0", FIN + 1)
    o["museau"] = E(500, 610, 120, 78, "#fff", 0, TRAIT) + E(460, 610, 12, 8, "#111", 0, 5) + E(540, 610, 12, 8, "#111", 0, 5)
    o["visage"] = yeux(500, 485, 76) + joues(500, 545, 138) + bouche(500, 640, 30, "sourire")
    o["motif_corps"] = Ln("M350 830 q40 0 60 30 M340 900 q46 -4 70 26 M650 830 q-40 0 -60 30 M660 900 q-46 -4 -70 26", FIN + 1)
    o["queue"] = Ln("M650 1010 Q760 1000 770 900", TRAIT) + P(bosses(775, 875, 22, 32, 6, 0.25))
    return animal(o)


# ------------------------------------------------------------ 09 hippopotame
def bulle(cx, cy, r):
    return C(cx, cy, r, "#fff", FIN) + Ln(f"M{f(cx-r*0.45)} {f(cy-r*0.2)} Q{f(cx-r*0.35)} {f(cy-r*0.5)} {f(cx-r*0.05)} {f(cy-r*0.55)}", 5)


def p09():
    s = nuage(780, 140, 170) + soleil(130, 150)
    o = dict(fond=s, pieds=False, hrx=235, hry=180, bras="bas", nez=False, by=900)
    eau = "M30 900 Q130 870 230 900 T430 900 T630 900 T830 900 T970 900 L970 1260 L30 1260 Z"
    o["premier_plan"] = P(eau, "#fff", None, ' stroke="none"') + Ln("M30 900 Q130 870 230 900 T430 900 T630 900 T830 900 T970 900") + Ln("M120 1000 q40 -18 80 0 M720 1020 q40 -18 80 0 M380 1120 q40 -18 80 0", FIN)
    for x, y, r in [(150, 800, 34), (210, 720, 22), (840, 780, 30), (800, 690, 18), (880, 640, 14), (120, 650, 15)]:
        o["premier_plan"] += bulle(x, y, r)
    o["derriere_tete"] = E(320, 360, 40, 32, "#fff", -30) + E(680, 360, 40, 32, "#fff", 30)
    o["museau"] = E(500, 600, 175, 100) + E(450, 575, 16, 12, "#111", 0, 5) + E(550, 575, 16, 12, "#111", 0, 5)
    o["visage"] = yeux(500, 445, 85) + joues(500, 515, 160, 28, 16) + bouche(500, 625, 50, "sourire")
    return animal(o)


# ------------------------------------------------------------ 10 ours
def pot_miel(cx, cy):
    s = P(f"M{cx-70} {cy-50} Q{cx-115} {cy+20} {cx-75} {cy+85} L{cx+75} {cy+85} Q{cx+115} {cy+20} {cx+70} {cy-50} Z")
    s += P(f"M{cx-82} {cy-80} L{cx+82} {cy-80} L{cx+78} {cy-48} L{cx-78} {cy-48} Z")
    s += P(f"M{cx-40} {cy-48} L{cx-40} {cy-20} Q{cx-28} {cy-4} {cx-16} {cy-20} L{cx-16} {cy-48}", "#fff", FIN)
    s += P(f"M{cx+20} {cy-48} L{cx+20} {cy-6} Q{cx+34} {cy+12} {cx+48} {cy-6} L{cx+48} {cy-48}", "#fff", FIN)
    s += P(coeur_d(cx, cy + 30, 22), "#fff", FIN)
    return s


def p10():
    s = sol() + arbre(140, haut=560, r=135) + nuage(800, 140, 160) + herbe(870, 1220) + fleur(880, 1100, 22, 50) + fleur(300, 1215, 20, 0)
    s += papillon(820, 380, 1.4, 15)
    o = dict(fond=s, bras="bas")
    o["derriere_tete"] = oreilles_rondes(dx=160, dy=-140, r=60)
    o["museau"] = coussin_museau(500, 585, 80, 56)
    o["devant_corps"] = pot_miel(500, 905)
    o["visage"] = yeux(500, 495) + joues(500, 555, 135) + nez(500, 560, 36, 22) + Ln("M500 582 L500 592", FIN) + bouche(500, 592, 28, "w")
    return animal(o)
