from pages_d import *


def fromage(cx, cy, k=1.0, rot=0):
    s = f'<g transform="rotate({rot} {cx} {cy})">'
    s += P(f"M{cx-90*k} {cy+40*k} L{cx+90*k} {cy+40*k} L{cx+90*k} {cy-20*k} L{cx-90*k} {cy-10*k} Z")
    s += P(f"M{cx-90*k} {cy-10*k} L{cx+90*k} {cy-20*k} L{cx+40*k} {cy-70*k} Z")
    s += C(cx - 40 * k, cy + 12 * k, 13 * k, "#fff", 6) + C(cx + 30 * k, cy + 18 * k, 10 * k, "#fff", 6) + C(cx + 60 * k, cy - 2 * k, 7 * k, "#fff", 6) + E(cx + 10 * k, cy - 30 * k, 12 * k, 6 * k, "#fff", 0, 6)
    return s + "</g>"


# ------------------------------------------------------------ 41 souris
def p41():
    s = Ln("M30 1000 L970 1000", FIN) + Ln("M30 1040 L970 1040", FIN)
    s += P("M90 1000 L90 760 A80 80 0 0 1 250 760 L250 1000 Z") + C(220, 880, 9, "#fff", 6)
    s += Ln("M30 300 L970 300 M30 560 L970 560 M200 300 L200 560 M600 300 L600 560 M400 40 L400 300 M800 40 L800 300 M800 560 L800 1000", 5)
    s += fromage(830, 1150, 0.8, 0) + C(140, 1170, 10, "#fff", 6) + C(180, 1200, 7, "#fff", 6)
    s = s.replace("", "")
    o = dict(fond=s, bras="tenir", by=880)
    o["queue"] = Ln("M650 1020 Q800 1060 820 960 Q830 880 760 900", FIN + 2)
    o["derriere_tete"] = C(300, 340, 115) + C(300, 345, 70, "#fff", FIN) + C(700, 340, 115) + C(700, 345, 70, "#fff", FIN)
    o["visage"] = yeux(500, 510) + joues(500, 575, 132) + nez(500, 565, 32, 22) + Ln("M500 587 L500 597", FIN) + bouche(500, 597, 26, "w") + moustaches(500, 590)
    o["objet"] = fromage(500, 850, 0.75, -8)
    return animal(o)


# ------------------------------------------------------------ 42 abeille
def ruche(cx, cy):
    s = Ln(f"M{cx} {cy-210} L{cx} {cy-170}", TRAIT)
    for i, (l, y) in enumerate([(90, -140), (130, -80), (150, -10), (130, 60), (90, 120)]):
        s += E(cx, cy + y, l, 42)
    s += E(cx, cy + 60, 30, 34, "#111")
    return s


def p42():
    s = P("M0 80 Q200 60 380 100 L380 130 Q200 92 0 112 Z") + ruche(250, 360)
    s += nuage(800, 120, 160) + sol() + fleur(140, 1030, 36, 120) + tulipe(330, 1060, 90) + fleur(700, 1040, 34, 110) + tulipe(870, 1060, 90) + herbe(520, 1230)
    s += Ln("M520 900 Q450 1000 360 960 Q300 930 340 900", 7).replace('fill="none"', 'fill="none" stroke-dasharray="20 22"')
    s += E(420, 470, 120, 80, "#fff", -25) + E(600, 450, 120, 80, "#fff", 25) + E(440, 520, 80, 55, "#fff", -45, FIN) + E(580, 510, 80, 55, "#fff", 45, FIN)
    s += P(lisse([(330, 680), (380, 560), (520, 520), (700, 560), (760, 690), (700, 820), (520, 850), (370, 800)]))
    s += P("M752 650 L830 690 L752 730 Z")
    s += P("M560 528 Q610 690 560 845 L620 830 Q670 690 620 540 Z", "#fff", FIN) + P("M680 560 Q720 690 690 812 L720 790 Q750 690 720 590 Z", "#fff", FIN)
    s += C(400, 690, 140)
    s += Ln("M350 570 Q320 470 280 450 M430 560 Q450 470 490 440", FIN) + C(278, 448, 18) + C(492, 438, 18)
    s += yeux(400, 685, 55, 26, 31) + joues(400, 740, 90, 20, 12) + bouche(400, 735, 24, "sourire")
    return s


# ------------------------------------------------------------ 43 chameau
def cactus(x, base, h=280):
    s = P(f"M{x-34} {base} L{x-34} {base-h+34} A34 34 0 0 1 {x+34} {base-h+34} L{x+34} {base} Z")
    s += P(f"M{x-34} {base-h*0.45} L{x-80} {base-h*0.45} Q{x-100} {base-h*0.45} {x-100} {base-h*0.6} L{x-100} {base-h*0.75} A20 20 0 0 1 {x-60} {base-h*0.75} L{x-60} {base-h*0.58} L{x-34} {base-h*0.58}")
    s += P(f"M{x+34} {base-h*0.35} L{x+80} {base-h*0.35} Q{x+100} {base-h*0.35} {x+100} {base-h*0.5} L{x+100} {base-h*0.62} A20 20 0 0 1 {x+60} {base-h*0.62} L{x+60} {base-h*0.48} L{x+34} {base-h*0.48}")
    s += Ln(f"M{x} {base-h+50} l0 30 M{x-12} {base-h*0.5} l0 24 M{x+12} {base-h*0.2} l0 24", 6)
    return s


def p43():
    s = soleil(850, 150, 65) + Ln("M30 900 Q250 820 450 880 T970 860", FIN + 2) + sol()
    s += cactus(130, SOL, 300) + cactus(880, SOL, 220) + Ln("M300 1200 q40 -16 80 0 M600 1220 q40 -16 80 0", FIN) + C(250, 1220, 9, "#fff", 6)
    o = dict(fond=s, bras="bas", nez=False)
    o["derriere_corps"] = P("M540 760 Q560 600 670 620 Q760 650 720 800 Z")
    o["queue"] = Ln("M650 1000 Q740 1000 750 920", TRAIT) + P(bosses(752, 900, 18, 24, 6, 0.25))
    o["derriere_tete"] = E(330, 400, 52, 28, "#fff", -30) + E(670, 400, 52, 28, "#fff", 30)
    o["devant"] = P(bosses(500, 340, 100, 50, 7, 0.2, 180, 0, 180))
    o["museau"] = E(500, 600, 120, 85) + narines(500, 590, 40, 12, 8)
    o["visage"] = yeux(500, 470, 78, 30, 36) + Ln("M410 430 l-14 -14 M430 422 l-6 -18 M590 422 l6 -18 M570 430 l14 -14".replace("M410 430", "M420 432").replace("M570 430", "M580 432"), 6) + \
        joues(500, 530, 135) + bouche(500, 630, 30, "sourire")
    return animal(o)


# ------------------------------------------------------------ 44 ours polaire
def p44():
    s = nuage(800, 130, 160) + lune(160, 150, 55)
    for x, y in [(330, 180), (600, 120), (120, 400), (880, 380), (250, 560), (760, 560)]:
        s += flocon(x, y, 22)
    s += Ln(vagues(1060, 20, 160), FIN + 2) + Ln("M100 1200 q40 -16 80 0 M760 1210 q40 -16 80 0", FIN)
    s += P("M200 1150 L230 1060 L770 1050 L820 1150 Z")
    o = dict(fond=s, bras="bas")
    o["derriere_tete"] = oreilles_rondes(dx=160, dy=-140, r=56)
    o["museau"] = coussin_museau(500, 590, 84, 58)
    o["visage"] = yeux(500, 495) + joues(500, 555, 135) + nez(500, 560, 40, 26) + Ln("M500 586 L500 596", FIN) + bouche(500, 596, 28, "w")
    o["devant_corps"] = P("M330 700 Q500 760 670 700 L680 740 Q500 800 320 740 Z") + P("M590 740 L620 860 L670 850 L640 730 Z") + \
        Ln("M600 790 l40 -8 M610 830 l40 -8", 6)
    o["premier_plan"] = Ln("M200 1150 L820 1150", TRAIT) + P("M820 1150 L860 1175 L180 1175 L200 1150", "none")
    return animal(o)


# ------------------------------------------------------------ 45 rhinocéros
def acacia(x, base, h=360):
    s = P(f"M{x-20} {base} Q{x-10} {base-h*0.5} {x-60} {base-h} L{x-40} {base-h} Q{x} {base-h*0.6} {x+10} {base-h*0.55} Q{x+30} {base-h*0.8} {x+60} {base-h} L{x+80} {base-h} Q{x+30} {base-h*0.5} {x+20} {base} Z")
    s += P(bosses(x + 10, base - h - 40, 200, 50, 12, 0.2))
    return s


def oiseau(cx, cy, k=1.0):
    s = P(f"M{cx-40*k} {cy} Q{cx-40*k} {cy-50*k} {cx} {cy-50*k} Q{cx+50*k} {cy-50*k} {cx+40*k} {cy+10*k} Q{cx} {cy+30*k} {cx-40*k} {cy} Z")
    s += P(f"M{cx-40*k} {cy-5*k} L{cx-70*k} {cy-20*k} L{cx-60*k} {cy+10*k} Z") + P(f"M{cx+38*k} {cy-28*k} L{cx+62*k} {cy-20*k} L{cx+38*k} {cy-12*k} Z", "#fff", 6)
    s += C(cx + 20 * k, cy - 28 * k, 6 * k, "#111", 3) + Ln(f"M{cx-15*k} {cy-15*k} Q{cx} {cy} {cx+18*k} {cy-8*k}", 6)
    return s


def p45():
    s = soleil(130, 140) + acacia(820, SOL, 300) + sol() + herbe(120, 1225) + herbe(870, 1230) + herbe(300, 1160) + Ln("M560 1210 q40 -16 80 0", FIN) + nuage(420, 110, 140)
    o = dict(fond=s, bras="bas", nez=False, hrx=230, hry=180)
    o["queue"] = Ln("M650 1000 Q730 990 740 920", TRAIT) + P(bosses(742, 902, 16, 22, 6, 0.25))
    o["derriere_tete"] = oreilles_pointues(dx=165, haut=70, larg=50, dy=-125, pente=0.3)
    o["museau"] = E(500, 610, 150, 90) + narines(500, 625, 50, 12, 9) + bouche(500, 660, 26, "sourire")
    o["devant"] = P("M450 545 Q480 430 500 400 Q520 430 550 545 Z") + P("M590 480 Q600 420 615 410 Q625 440 620 490 Z")
    o["visage"] = yeux(500, 460, 100, 28, 33) + joues(500, 515, 160)
    o["premier_plan"] = oiseau(330, 360, 1.0)
    return animal(o)


# ------------------------------------------------------------ 46 chèvre
def p46():
    s = P("M30 760 L250 380 L380 560 L520 330 L700 600 L820 450 L970 720", "none") + Ln("M200 470 L250 380 L300 450 M470 410 L520 330 L570 400", FIN)
    s += soleil(840, 150, 50) + nuage(150, 160, 130)
    s += P("M160 1180 Q180 1050 300 1010 Q500 970 700 1010 Q830 1040 850 1180 Z") + Ln("M260 1080 q40 -14 80 0 M620 1100 q40 -16 80 -2", FIN) + Ln("M30 1180 L970 1180", TRAIT)
    s += fleur(100, 1120, 20, 50) + herbe(900, 1170)
    o = dict(fond=s, bras="bas", nez=False, hy=500)
    o["queue"] = P("M650 960 Q720 920 700 880 Q670 900 640 930 Z")
    o["derriere_tete"] = P("M400 340 Q360 230 280 220 Q330 260 360 350 Z") + P("M600 340 Q640 230 720 220 Q670 260 640 350 Z") + \
        E(270, 440, 85, 34, "#fff", 20) + E(730, 440, 85, 34, "#fff", -20)
    o["museau"] = E(500, 600, 110, 75) + narines(500, 590, 36, 10, 7) + bouche(500, 625, 24, "sourire")
    o["visage"] = yeux(500, 470, 80) + joues(500, 530, 140)
    o["motif_tete"] = Ln("M470 335 q15 -25 30 0 q15 -25 30 0", FIN)
    return animal(o)


# ------------------------------------------------------------ 47 âne
def panier_fruits(cx, base):
    s = pomme(cx - 70, base - 150, 50) + pomme(cx + 60, base - 160, 46) + C(cx, base - 190, 40) + Ln(f"M{cx} {base-230} l6 -20", FIN)
    for dx, dy in [(-20, -120), (10, -120), (40, -120), (-5, -95), (25, -95), (10, -70)]:
        s += C(cx + 130 + dx * 0.9, base - 160 + dy * 0.6 + 60, 18, "#fff", FIN)
    s += P(f"M{cx-170} {base-120} L{cx+170} {base-120} L{cx+130} {base} L{cx-130} {base} Z")
    for y in (-90, -60, -30):
        s += Ln(f"M{cx-160} {base+y} L{cx+160} {base+y}", 6)
    for x in (-110, -55, 0, 55, 110):
        s += Ln(f"M{cx+x} {base-120} L{cx+x*0.8} {base}", 6)
    s += P(f"M{cx-170} {base-120} Q{cx} {base-330} {cx+170} {base-120}", "none")
    return s


def p47():
    s = sol() + soleil(840, 140) + nuage(180, 150, 150) + herbe(900, 1230) + fleur(130, 1200, 20, 0)
    o = dict(fond=s, bras="bas", nez=False, bx=420, hx=420)
    o["queue"] = Ln("M570 990 Q650 980 660 900", TRAIT) + P(bosses(662, 880, 18, 24, 6, 0.25))
    o["tete"] = E(420, 500, 200, 190)
    o["derriere_tete"] = E(330, 260, 52, 150, "#fff", -18) + E(332, 270, 24, 110, "#fff", -18, FIN) + \
        E(510, 260, 52, 150, "#fff", 18) + E(508, 270, 24, 110, "#fff", 18, FIN)
    o["devant"] = P("M360 330 Q380 400 410 390 Q400 350 420 320 Q440 360 470 350 Q460 310 430 300 Z")
    o["museau"] = E(420, 610, 120, 80) + narines(420, 605, 42, 12, 9) + bouche(420, 640, 30, "sourire")
    o["visage"] = yeux(420, 475, 80) + joues(420, 535, 140)
    o["premier_plan"] = panier_fruits(780, 1150)
    return animal(o)


# ------------------------------------------------------------ 48 hamster
def graine(cx, cy, l=70, rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})">' + P(f"M{cx} {cy-l/2} Q{cx+l*0.4} {cy} {cx} {cy+l/2} Q{cx-l*0.4} {cy} {cx} {cy-l/2} Z") +
            Ln(f"M{cx} {cy-l*0.35} L{cx} {cy+l*0.35} M{cx-l*0.15} {cy-l*0.2} L{cx-l*0.15} {cy+l*0.2} M{cx+l*0.15} {cy-l*0.2} L{cx+l*0.15} {cy+l*0.2}", 5) + "</g>")


def p48():
    s = nuage(800, 130, 150) + soleil(140, 140) + graine(170, 520, 60, -30) + graine(840, 600, 56, 30) + graine(780, 470, 46, -10)
    s += fleur(880, 900, 50, 250, 10)
    o = dict(fond=s, bras="tenir", hry=175, by=880, brx=200, bry=190)
    o["derriere_tete"] = oreilles_rondes(dx=150, dy=-130, r=46)
    o["tete"] = P(lisse([(500, 320), (640, 345), (720, 470), (735, 590), (650, 670), (500, 690), (350, 670), (265, 590), (280, 470), (360, 345)]))
    o["visage"] = yeux(500, 500, 82, 28, 33) + joues(500, 580, 150, 34, 22) + nez(500, 560, 30, 20) + Ln("M500 580 L500 590", FIN) + bouche(500, 590, 24, "w") + moustaches(500, 590)
    o["motif_tete"] = Ln("M480 360 l0 24 M500 355 l0 30 M520 360 l0 24", 7)
    o["objet"] = graine(500, 850, 90, 10)
    nid = P(bosses(500, 1120, 380, 100, 22, 0.08, 180, 0, 180) + " Z") + P("M120 1120 Q500 1270 880 1120 Q880 1230 500 1250 Q120 1230 120 1120 Z")
    nid += Ln("M180 1150 l80 20 M300 1190 l90 -10 M450 1210 l90 10 M600 1200 l90 -14 M740 1160 l70 -10 M240 1200 l70 10", 7)
    o["premier_plan"] = nid
    o["pieds"] = False
    return animal(o)


# ------------------------------------------------------------ 49 licorne
def p49():
    s = ""
    for i, r in enumerate((420, 370, 320, 270)):
        s += P(f"M{500-r} 980 A{r} {r*0.9} 0 0 1 {500+r} 980", "none")
    for x, y, r in [(120, 180, 28), (880, 160, 30), (230, 90, 18), (780, 300, 16), (100, 420, 18), (900, 440, 20)]:
        s += P(etoile_d(x, y, r), "#fff", FIN)
    o = dict(fond=s, bras="bas", nez=False, hrx=190, hry=195)
    o["queue"] = P(lisse([(650, 990), (770, 950), (820, 860), (790, 780), (760, 860), (700, 920)])) + Ln("M720 960 Q780 920 790 860", 6)
    o["derriere_tete"] = oreilles_pointues(dx=120, haut=110, larg=50, dy=-150, pente=-0.1) + \
        P(lisse([(620, 330), (720, 420), (720, 560), (760, 660), (690, 700), (660, 560), (630, 430)]))
    o["devant"] = P("M470 330 L500 160 L530 330 Z") + Ln("M478 290 L522 280 M486 250 L515 242 M492 210 L510 205", 6) + \
        P("M380 330 Q360 420 420 450 Q420 400 450 380 Q470 420 500 410 Q490 360 470 335 Z")
    o["museau"] = E(500, 615, 115, 78) + narines(500, 615, 40, 11, 8)
    o["visage"] = yeux(500, 480, 78, 32, 38) + joues(500, 540, 138) + bouche(500, 650, 28, "sourire") + \
        Ln("M410 445 l-16 -10 M425 438 l-8 -16 M590 438 l8 -16 M575 445 l16 -10".replace("M410 445", "M412 440").replace("M575 445", "M588 440"), 6)
    o["premier_plan"] = P(lisse([(130, 1150), (150, 1060), (260, 1040), (330, 990), (450, 1010), (530, 980), (650, 1000), (740, 1040), (860, 1040), (880, 1140), (760, 1190), (500, 1200), (250, 1190)]))
    o["pieds"] = True
    return animal(o)


# ------------------------------------------------------------ 50 petit dragon
def p50():
    s = soleil(130, 140) + nuage(800, 130, 160) + sol()
    s += P("M700 1150 L800 860 L850 880 L900 860 L960 1150 Z") + P("M800 860 Q820 830 850 880 Q880 830 900 860 Q870 800 850 810 Q820 790 800 860 Z", "#fff", FIN)
    s += herbe(120, 1220) + fleur(180, 1100, 22, 50)
    o = dict(fond=s, bras="bas", nez=False)
    o["derriere_corps"] = P("M360 760 Q200 600 150 700 Q200 720 190 780 Q250 770 260 830 Q310 800 350 850 Z") + \
        P("M640 760 Q800 600 850 700 Q800 720 810 780 Q750 770 740 830 Q690 800 650 850 Z")
    pics = "".join(P(f"M{x-20} {y} L{x} {y-30} L{x+20} {y} Z") for x, y in [(700, 1020), (760, 990), (800, 940)])
    o["queue"] = pics + P(tube([(620, 1040), (720, 1030), (800, 970), (830, 900)], [70, 56, 40, 16])) + P("M830 900 L800 860 L870 870 Z")
    o["derriere_tete"] = P("M400 340 Q380 260 410 220 Q430 280 450 330 Z") + P("M600 340 Q620 260 590 220 Q570 280 550 330 Z") + \
        E(270, 470, 70, 30, "#fff", -25) + E(730, 470, 70, 30, "#fff", 25)
    o["museau"] = E(500, 600, 105, 70) + narines(500, 590, 32, 10, 7) + bouche(500, 625, 30, "sourire")
    o["visage"] = yeux(500, 470, 82) + joues(500, 535, 140)
    o["motif_tete"] = Ln("M480 320 l20 -30 l20 30", FIN)
    o["motif_corps"] = Ln("M420 880 l160 0 M410 940 l180 0 M420 1000 l160 0", 6)
    o["premier_plan"] = "".join(E(x, y, rx, ry) for x, y, rx, ry in [(300, 1160, 70, 40), (420, 1175, 60, 35), (560, 1172, 70, 38), (690, 1160, 60, 34), (360, 1110, 50, 30), (620, 1110, 55, 30)])
    return animal(o)
