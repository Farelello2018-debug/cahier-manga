from pages_b import *


def barriere(x0, x1, base=SOL, h=150, pas=110):
    s = ""
    x = x0
    while x <= x1:
        s += P(f"M{x-16} {base} L{x-16} {base-h+16} L{x} {base-h} L{x+16} {base-h+16} L{x+16} {base} Z")
        x += pas
    s += P(f"M{x0-30} {base-h*0.75} L{x1+30} {base-h*0.75} L{x1+30} {base-h*0.6} L{x0-30} {base-h*0.6} Z")
    s += P(f"M{x0-30} {base-h*0.38} L{x1+30} {base-h*0.38} L{x1+30} {base-h*0.23} L{x0-30} {base-h*0.23} Z")
    return s


def grange(cx, base=SOL, l=320, h=330):
    s = P(f"M{cx-l/2} {base} L{cx-l/2} {base-h*0.55} L{cx-l*0.3} {base-h*0.85} L{cx} {base-h} L{cx+l*0.3} {base-h*0.85} L{cx+l/2} {base-h*0.55} L{cx+l/2} {base} Z")
    s += P(f"M{cx-l*0.22} {base} L{cx-l*0.22} {base-h*0.38} L{cx+l*0.22} {base-h*0.38} L{cx+l*0.22} {base} Z", "#fff", FIN)
    s += Ln(f"M{cx-l*0.22} {base-h*0.38} L{cx+l*0.22} {base} M{cx+l*0.22} {base-h*0.38} L{cx-l*0.22} {base}", FIN)
    s += P(f"M{cx-l*0.1} {base-h*0.7} L{cx+l*0.1} {base-h*0.7} L{cx+l*0.1} {base-h*0.55} L{cx-l*0.1} {base-h*0.55} Z", "#fff", FIN)
    return s


def narines(cx, cy, ecart=40, rx=13, ry=9):
    return E(cx - ecart, cy, rx, ry, "#111", 0, 5) + E(cx + ecart, cy, rx, ry, "#111", 0, 5)


# ------------------------------------------------------------ 21 cochon
def p21():
    s = sol() + barriere(80, 300, h=140) + barriere(720, 920, h=140) + nuage(800, 130, 160) + soleil(140, 140)
    o = dict(fond=s, bras="bas", nez=False)
    o["queue"] = Ln("M660 980 q50 -10 50 -50 q0 -30 -25 -25 q-20 5 -5 25 q20 20 40 0", FIN + 2)
    o["derriere_tete"] = P("M330 360 Q270 300 290 230 Q360 250 420 320 Z") + P("M670 360 Q730 300 710 230 Q640 250 580 320 Z")
    o["devant"] = P("M320 345 Q290 300 300 255 Q340 275 360 310", "none", FIN) + P("M680 345 Q710 300 700 255 Q660 275 640 310", "none", FIN)
    o["visage"] = yeux(500, 470, 92) + joues(500, 545, 150) + E(500, 580, 85, 60, "#fff", 0, TRAIT) + narines(500, 580, 30, 14, 20) + \
        bouche(500, 655, 30, "sourire")
    flaque = P(lisse([(180, 1170), (300, 1140), (500, 1150), (700, 1135), (830, 1175), (720, 1225), (500, 1235), (270, 1225)]))
    o["premier_plan"] = flaque + C(170, 1110, 12, "#fff", 6) + C(830, 1100, 14, "#fff", 6) + C(220, 1080, 8, "#fff", 5) + C(800, 1060, 9, "#fff", 5) + \
        Ln("M330 1195 q30 -12 60 0 M600 1200 q30 -12 60 0", 6)
    o["motif_corps"] = E(560, 960, 34, 22, "#fff", -20, 6) + E(420, 990, 26, 16, "#fff", 20, 6)
    return animal(o)


# ------------------------------------------------------------ 22 vache
def p22():
    s = sol() + grange(170, l=280, h=320) + nuage(800, 130, 160) + soleil(870, 330, 42) + fleur(870, 1100, 22, 50) + herbe(760, 1230)
    o = dict(fond=s, bras="bas", nez=False)
    o["queue"] = Ln("M650 1000 Q760 980 770 860", TRAIT) + P(bosses(772, 840, 20, 28, 6, 0.25))
    o["derriere_tete"] = P("M380 360 Q360 280 330 270 Q370 260 410 330 Z") + P("M620 360 Q640 280 670 270 Q630 260 590 330 Z") + \
        E(260, 430, 80, 36, "#fff", -20) + E(740, 430, 80, 36, "#fff", 20)
    o["motif_tete"] = P(lisse([(560, 330), (640, 340), (690, 420), (650, 470), (590, 440), (550, 380)]), "#fff", FIN)
    o["museau"] = E(500, 610, 135, 82) + narines(500, 605, 50, 14, 10)
    o["visage"] = yeux(500, 475, 85) + joues(500, 530, 150) + bouche(500, 640, 34, "sourire")
    o["motif_corps"] = P(lisse([(360, 790), (410, 760), (430, 820), (390, 860), (350, 840)]), "#fff", FIN) + \
        P(lisse([(600, 900), (650, 880), (665, 940), (620, 970), (590, 940)]), "#fff", FIN)
    o["devant_corps"] = E(500, 715, 140, 22, "#fff", 0, FIN) + P("M465 735 Q460 800 500 805 Q540 800 535 735 Z", "#fff", FIN) + C(500, 812, 10, "#fff", 6)
    return animal(o)


# ------------------------------------------------------------ 23 cheval
def p23():
    s = sol() + barriere(80, 920, h=130, pas=140) + nuage(800, 130, 170) + soleil(140, 140) + fleur(120, 1200, 22, 0) + herbe(880, 1230)
    o = dict(fond=s, bras="bas", nez=False, hrx=190, hry=200)
    o["queue"] = P(lisse([(650, 960), (760, 930), (800, 1030), (780, 1110), (740, 1010), (700, 990)]))
    o["derriere_tete"] = oreilles_pointues(dx=115, haut=115, larg=50, dy=-150, pente=-0.1) + \
        P(lisse([(600, 330), (700, 400), (730, 560), (700, 700), (650, 600), (640, 450)]))
    o["devant"] = P("M420 320 Q430 400 480 410 Q470 360 500 330 Q520 380 560 380 Q560 320 520 300 Z")
    o["museau"] = E(500, 615, 120, 80) + narines(500, 615, 42, 12, 9)
    o["visage"] = yeux(500, 470, 78) + joues(500, 530, 138) + bouche(500, 650, 30, "sourire")
    return animal(o)


# ------------------------------------------------------------ 24 mouton
def p24():
    s = Ln("M30 1050 Q300 900 600 960 T970 980", TRAIT) + sol() + nuage(250, 170, 190) + nuage(760, 120, 150) + nuage(820, 320, 110) + \
        fleur(130, 1095, 22, 0) + fleur(880, 1100, 22, 0) + herbe(200, 1230) + herbe(800, 1235)
    o = dict(fond=s, bras="aucun", nez=False, hrx=150, hry=170, hy=520)
    o["corps"] = P(bosses(500, 880, 210, 200, 16, 0.12))
    o["ventre"] = False
    o["derriere_tete"] = E(320, 470, 70, 32, "#fff", 20) + E(680, 470, 70, 32, "#fff", -20)
    o["devant"] = P(bosses(500, 380, 140, 70, 9, 0.18, 180, 0, 180))
    o["visage"] = yeux(500, 505, 62, 27, 32) + joues(500, 575, 100, 22, 13) + nez(500, 590, 30, 20) + Ln("M500 610 L500 620", FIN) + bouche(500, 620, 24, "w")
    return animal(o)


# ------------------------------------------------------------ 25 hérisson
def pomme(cx, cy, r=60):
    return P(f"M{cx} {cy-r*0.7} C{cx-r*0.6} {cy-r*1.2} {cx-r*1.2} {cy-r*0.5} {cx-r} {cy+r*0.2} C{cx-r*0.8} {cy+r*0.9} {cx-r*0.2} {cy+r*1.1} {cx} {cy+r*0.85} "
             f"C{cx+r*0.2} {cy+r*1.1} {cx+r*0.8} {cy+r*0.9} {cx+r} {cy+r*0.2} C{cx+r*1.2} {cy-r*0.5} {cx+r*0.6} {cy-r*1.2} {cx} {cy-r*0.7} Z") + \
        Ln(f"M{cx} {cy-r*0.7} Q{cx+4} {cy-r*1.1} {cx+12} {cy-r*1.3}", FIN) + feuille(cx + r * 0.45, cy - r * 1.15, r * 0.8, -20) + \
        Ln(f"M{cx-r*0.55} {cy-r*0.1} Q{cx-r*0.6} {cy+r*0.3} {cx-r*0.4} {cy+r*0.55}", 6)


def champignon(cx, base, r=60):
    s = P(f"M{cx-r*0.35} {base} Q{cx-r*0.4} {base-r*0.6} {cx-r*0.3} {base-r*0.9} L{cx+r*0.3} {base-r*0.9} Q{cx+r*0.4} {base-r*0.6} {cx+r*0.35} {base} Z")
    s += P(f"M{cx-r} {base-r*0.85} Q{cx-r} {base-r*1.8} {cx} {base-r*1.8} Q{cx+r} {base-r*1.8} {cx+r} {base-r*0.85} Z")
    s += C(cx - r * 0.45, base - r * 1.2, r * 0.18, "#fff", 6) + C(cx + r * 0.3, base - r * 1.45, r * 0.15, "#fff", 6) + C(cx + r * 0.55, base - r * 1.05, r * 0.12, "#fff", 6)
    return s


def p25():
    s = sol() + arbre(130, haut=480, r=120) + arbre(880, haut=420, r=110) + champignon(250, SOL, 55) + champignon(770, SOL, 70) + champignon(830, SOL, 42)
    for x, y, r in [(330, 200, 20), (650, 160, -30), (560, 260, 60)]:
        s += feuille(x, y, 50, r)
    s += herbe(140, 1225) + herbe(880, 1230)
    pic = []
    for i in range(23):
        t = math.radians(150 + i * 240 / 22)
        rr = 330 if i % 2 == 0 else 270
        pic.append((500 + rr * math.cos(t), 690 + rr * 1.05 * math.sin(t)))
    epines = P("M" + " L".join(f"{f(x)} {f(y)}" for x, y in pic) + " Z")
    o = dict(fond=s, bras="bas", hy=560, hrx=190, hry=165, by=900)
    o["derriere_corps"] = epines + Ln("M380 520 l20 40 M500 440 l0 50 M620 520 l-20 40 M300 700 l40 10 M700 700 l-40 10", FIN)
    o["derriere_tete"] = oreilles_rondes(500, 560, 140, -120, 34) + pomme(500, 370, 62)
    o["visage"] = yeux(500, 555, 68, 28, 33) + joues(500, 615, 115, 22, 13) + nez(500, 610, 30, 20) + Ln("M500 630 L500 640", FIN) + bouche(500, 640, 24, "w")
    return animal(o)


# ------------------------------------------------------------ 26 écureuil
def gland(cx, cy, r=46):
    return P(f"M{cx-r*0.85} {cy-r*0.1} Q{cx-r*0.9} {cy+r*0.9} {cx} {cy+r*1.3} Q{cx+r*0.9} {cy+r*0.9} {cx+r*0.85} {cy-r*0.1} Z") + \
        P(f"M{cx-r} {cy} Q{cx-r} {cy-r*0.9} {cx} {cy-r*0.9} Q{cx+r} {cy-r*0.9} {cx+r} {cy} Z") + \
        Ln(f"M{cx-r*0.6} {cy-r*0.45} l{r*0.3} {r*0.25} M{cx} {cy-r*0.6} l0 {r*0.35} M{cx+r*0.6} {cy-r*0.45} l-{r*0.3} {r*0.25}", 5) + \
        Ln(f"M{cx} {cy-r*0.9} q4 -{r*0.4} {r*0.25} -{r*0.5}", FIN)


def p26():
    s = sol() + arbre(140, haut=560, r=130) + nuage(810, 130, 160) + gland(840, 1110, 32) + gland(900, 1125, 26) + herbe(760, 1230) + feuille(300, 1200, 60, 20)
    o = dict(fond=s, bras="tenir")
    o["queue"] = P(lisse([(630, 1000), (760, 940), (820, 780), (800, 600), (720, 450), (640, 420), (700, 540), (720, 700), (680, 860), (600, 920)]))
    o["queue"] += Ln("M760 880 q30 -40 26 -100 M760 640 q-10 -50 -50 -90", FIN)
    o["derriere_tete"] = oreilles_pointues(dx=140, haut=110, larg=55, dy=-120, pente=0.05) + Ln("M370 240 l-10 -30 M630 240 l10 -30", 7)
    o["visage"] = yeux(500, 500) + joues(500, 562, 135) + nez(500, 555, 30, 20) + Ln("M500 575 L500 585", FIN) + bouche(500, 585, 24, "w")
    o["objet"] = gland(500, 820, 52)
    return animal(o)


# ------------------------------------------------------------ 27 dauphin
def vagues(y, ampl=30, pas=160, ferme=True):
    d = f"M30 {y}"
    x = 30
    while x < 970:
        d += f" Q{x+pas*0.25} {y-ampl} {x+pas*0.5} {y} Q{x+pas*0.75} {y+ampl*0.6} {min(x+pas, 970)} {y}"
        x += pas
    return d


def p27():
    s = soleil(140, 150) + nuage(800, 130, 160) + Ln("M640 300 q20 -20 40 0 q20 -20 40 0 M720 380 q15 -15 30 0 q15 -15 30 0", 7)
    s += P("M250 985 Q170 990 140 950 Q200 940 245 960 Q240 900 280 870 Q290 930 275 975 Z")
    s += P("M430 560 Q430 440 520 400 Q505 470 520 520 Z")
    s += P(lisse([(760, 480), (850, 492), (868, 515), (840, 530), (760, 535)]))
    s += P(tube([(262, 960), (300, 760), (420, 590), (600, 500), (720, 495), (790, 508)], [36, 120, 160, 150, 110, 40]))
    s += Ln("M330 830 Q420 660 560 590 Q660 560 760 560", FIN)
    s += P("M520 600 Q500 700 560 740 Q590 670 570 610 Z")
    s += E(730, 480, 22, 27, "#111") + '<circle cx="737" cy="471" r="8" fill="#fff" stroke="none"/>' + E(770, 530, 20, 12, "#fff", 0, FIN) + \
        Ln("M800 528 Q785 548 760 545", FIN)
    eau = vagues(980, 34, 170)
    s += P(eau + " L970 1260 L30 1260 Z", "#fff", None, ' stroke="none"') + Ln(eau)
    s += Ln(vagues(1090, 24, 140), FIN) + Ln("M200 1200 q40 -16 80 0 M700 1210 q40 -16 80 0", FIN)
    for x, y, r in [(150, 900, 16), (110, 830, 11), (360, 930, 12), (330, 990, 9)]:
        s += goutte(x, y, r)
    return s


# ------------------------------------------------------------ 28 baleine
def poisson(cx, cy, l=80, sens=1):
    s = P(f"M{cx-l/2*sens} {cy} Q{cx} {cy-l*0.45} {cx+l/2*sens} {cy} Q{cx} {cy+l*0.45} {cx-l/2*sens} {cy} Z", "#fff", FIN)
    s += P(f"M{cx-l/2*sens} {cy} L{cx-l*0.8*sens} {cy-l*0.25} L{cx-l*0.8*sens} {cy+l*0.25} Z", "#fff", FIN)
    s += C(cx + l * 0.25 * sens, cy - l * 0.06, 5, "#111", 3)
    return s


def p28():
    s = soleil(140, 140) + nuage(820, 120, 150)
    s += Ln("M470 390 Q430 300 380 260 M500 380 Q500 280 500 230 M530 390 Q570 300 620 260", TRAIT)
    for x, y in [(370, 250), (500, 215), (630, 250), (330, 320), (670, 320)]:
        s += goutte(x, y, 16)
    s += P(lisse([(200, 760), (260, 560), (480, 420), (720, 470), (820, 600), (900, 520), (960, 420), (970, 560), (900, 720), (820, 860), (560, 940), (300, 900)]))
    s += P(lisse([(220, 800), (420, 860), (650, 860), (780, 810), (650, 920), (400, 930)]), "#fff", FIN)
    for x in (360, 440, 520, 600, 680):
        s += Ln(f"M{x} {870 if x < 700 else 860} l0 40", 6)
    s += P("M540 800 Q600 860 560 930 Q520 900 500 830 Z")
    s += E(360, 660, 30, 36, "#111") + '<circle cx="370" cy="648" r="11" fill="#fff" stroke="none"/>' + E(290, 735, 26, 15, "#fff", 0, FIN) + \
        Ln("M250 790 Q330 830 400 790", FIN + 1)
    eau = vagues(860, 26, 150)
    s += P(eau + " L970 1260 L30 1260 Z", "#fff", None, ' stroke="none"') + Ln(eau)
    s += poisson(220, 1050, 90) + poisson(760, 1100, 100, -1) + poisson(480, 1190, 70) + bulle(330, 990, 16) + bulle(640, 1020, 12) + bulle(860, 990, 14)
    return s


# ------------------------------------------------------------ 29 pieuvre
def algue(x, base, h=380, sens=1):
    pts = [(x, base), (x + 30 * sens, base - h * 0.25), (x - 10 * sens, base - h * 0.5), (x + 25 * sens, base - h * 0.75), (x, base - h)]
    return P(tube(pts, [34, 30, 26, 20, 8]))


def p29():
    s = Ln("M30 1130 Q250 1100 500 1130 T970 1125", TRAIT)
    s += algue(90, 1130, 420) + algue(150, 1130, 300, -1) + algue(900, 1130, 380, -1) + algue(840, 1130, 260)
    s += coquillage(200, 1200, 34, -10) + P(etoile_d(800, 1200, 40, 0.5), "#fff", FIN) + C(500, 1220, 9, "#fff", 6) + C(640, 1195, 7, "#fff", 6)
    for x, y, r in [(200, 300, 30), (260, 200, 18), (780, 260, 26), (840, 160, 16), (720, 360, 12), (160, 470, 14)]:
        s += bulle(x, y, r)
    s += poisson(820, 520, 90, -1) + poisson(170, 640, 80)
    tent = [[(380, 820), (300, 900), (250, 1000), (300, 1060), (340, 1020)],
            [(430, 850), (390, 960), (380, 1060), (440, 1090), (450, 1040)],
            [(570, 850), (610, 960), (620, 1060), (560, 1090), (550, 1040)],
            [(620, 820), (700, 900), (750, 1000), (700, 1060), (660, 1020)],
            [(350, 780), (240, 800), (170, 870), (190, 940), (230, 910)],
            [(650, 780), (760, 800), (830, 870), (810, 940), (770, 910)]]
    for t in tent:
        s += P(tube(t, [70, 60, 46, 32, 20]))
    s += P(lisse([(500, 330), (680, 390), (730, 580), (690, 760), (600, 850), (500, 870), (400, 850), (310, 760), (270, 580), (320, 390)]))
    s += yeux(500, 610, 85, 34, 40) + joues(500, 690, 140) + bouche(500, 710, 34, "sourire")
    s += C(420, 450, 22, "#fff", FIN) + C(590, 430, 16, "#fff", FIN) + C(470, 400, 12, "#fff", FIN)
    return s


# ------------------------------------------------------------ 30 raton laveur
def p30():
    s = sol() + P("M600 1150 Q640 700 610 60 L940 60 Q910 700 960 1150 Z")
    s += E(780, 420, 90, 120, "#fff") + E(780, 430, 60, 90, "#fff", 0, FIN)
    s += Ln("M680 700 q20 40 0 80 M880 820 q-20 40 0 80 M700 230 q15 30 0 60", FIN) + nuage(220, 140, 160) + lune(400, 110, 40)
    s += champignon(150, SOL, 50) + herbe(330, 1225) + feuille(880, 1210, 60, 10)
    o = dict(fond=s, bras="bas", bx=430, hx=430)
    o["by"] = 880
    o["queue"] = P(lisse([(560, 1010), (680, 1020), (760, 960), (770, 880), (720, 900), (660, 960), (580, 960)]))
    o["queue"] += Ln("M640 1012 L660 960 M700 1005 L710 935 M745 975 L745 900", FIN + 2)
    o["derriere_tete"] = oreilles_pointues(430, 500, 150, 100, 70, -120, True, 0.05)
    o["tete"] = E(430, 500, 215, 188)
    o["motif_tete"] = P("M240 470 Q300 410 360 440 Q430 470 500 440 Q560 410 620 470 Q640 520 600 570 Q550 590 500 550 Q430 520 360 550 Q300 590 260 570 Q220 520 240 470 Z", "#fff", FIN + 1) + \
        Ln("M430 380 l0 60", FIN)
    o["visage"] = yeux(430, 500, 80, 28, 33) + nez(430, 580, 34, 22) + Ln("M430 602 L430 612", FIN) + bouche(430, 612, 26, "w") + joues(430, 620, 140)
    o["museau"] = coussin_museau(430, 600, 70, 46)
    return animal(o)
