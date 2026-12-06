"""Modèle de bébé animal assis, vu de face, et ses variantes."""
from base import *


def pieds(y=1088, ecart=92, rx=76, ry=50, coussinets=True, cx=500):
    s = ""
    for sgn in (-1, 1):
        x = cx + sgn * ecart
        s += E(x, y, rx, ry, "#fff", sgn * 8)
        if coussinets:
            s += E(x, y + 10, rx * 0.36, ry * 0.36, "#fff", 0, FIN - 1)
            for k in (-1, 0, 1):
                s += C(x + k * rx * 0.42, y - ry * 0.42 + abs(k) * 6, rx * 0.13, "#fff", FIN - 2)
    return s


def bras(mode="bas", y=890, bx=500):
    if mode == "bas":
        return E(bx - 128, y + 10, 40, 66, "#fff", 22) + E(bx + 128, y + 10, 40, 66, "#fff", -22)
    if mode == "tenir":
        return E(bx - 58, y - 30, 48, 44, "#fff", -20) + E(bx + 58, y - 30, 48, 44, "#fff", 20)
    if mode == "haut":
        return E(bx - 170, y - 200, 40, 90, "#fff", -30) + E(bx + 170, y - 200, 40, 90, "#fff", 30)
    return ""


def animal(o):
    """o : dictionnaire d'options et de calques (chaînes SVG ou fonctions)."""
    g = lambda k: o.get(k, "")
    hx, hy = o.get("hx", 500), o.get("hy", 500)
    hrx, hry = o.get("hrx", 215), o.get("hry", 188)
    bx, by = o.get("bx", 500), o.get("by", 868)
    brx, bry = o.get("brx", 170), o.get("bry", 192)
    s = g("fond") + g("queue") + g("derriere_corps")
    s += o.get("corps", E(bx, by, brx, bry))
    if o.get("ventre", True):
        s += E(bx, by + 35, brx * 0.6, bry * 0.6, "#fff", 0, FIN)
    s += g("motif_corps")
    s += pieds(coussinets=o.get("coussinets", True), cx=bx) if o.get("pieds", True) else ""
    s += g("objet")
    s += bras(o.get("bras", "bas"), bx=bx) + g("devant_corps")
    s += g("derriere_tete")
    s += o.get("tete", E(hx, hy, hrx, hry))
    s += g("motif_tete") + g("museau")
    s += o.get("visage", visage(hx, hy + o.get("yeux_dy", 15), o.get("vs", 1.0),
                               o.get("bouche", "w"), o.get("nez", True), o.get("ferme", False)))
    s += g("devant") + g("premier_plan")
    return s


# ------------------------------------------------------------ oreilles & co

def oreilles_rondes(hx=500, hy=500, dx=165, dy=-140, r=62, interieur=True):
    s = ""
    for sgn in (-1, 1):
        s += C(hx + sgn * dx, hy + dy, r)
        if interieur:
            s += C(hx + sgn * dx, hy + dy, r * 0.55, "#fff", FIN)
    return s


def oreilles_pointues(hx=500, hy=500, dx=150, haut=150, larg=85, dy=-110, interieur=True, pente=0.35):
    s = ""
    for sgn in (-1, 1):
        x0 = hx + sgn * dx
        base_g, base_d = x0 - larg, x0 + larg
        sommet = (x0 + sgn * larg * pente, hy + dy - haut)
        s += P(f"M{f(base_g)} {f(hy+dy+30)} Q{f(sommet[0]-sgn*10)} {f(sommet[1]-10)} {f(sommet[0])} {f(sommet[1])} "
               f"Q{f(sommet[0]+sgn*10)} {f(sommet[1]+10)} {f(base_d)} {f(hy+dy+30)} Z")
        if interieur:
            k = 0.55
            s += P(f"M{f(x0-larg*k)} {f(hy+dy+20)} Q{f(sommet[0]-sgn*6)} {f(sommet[1]+30)} {f(sommet[0]-sgn*larg*0.05)} {f(sommet[1]+38)} "
                   f"Q{f(sommet[0]+sgn*6)} {f(sommet[1]+50)} {f(x0+larg*k)} {f(hy+dy+20)}", "#fff", FIN)
    return s


def moustaches(hx=500, y=575, sgnl=1):
    s = ""
    for sgn in (-1, 1):
        for k in (-1, 1):
            s += Ln(f"M{f(hx+sgn*150)} {f(y+k*12)} Q{f(hx+sgn*200)} {f(y+k*20-6)} {f(hx+sgn*235)} {f(y+k*30)}", 6)
    return s


def coussin_museau(hx=500, y=575, rx=78, ry=55):
    return E(hx, y, rx, ry, "#fff", 0, FIN + 1)
