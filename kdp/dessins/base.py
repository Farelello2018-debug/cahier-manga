"""Briques de dessin SVG pour les pages de coloriage (style kawaii, gros traits)."""
import math

W, H = 1000, 1300
SOL = 1150  # ligne du sol
TRAIT = 12
FIN = 8


def f(x):
    return ("%.1f" % x).rstrip("0").rstrip(".")


def E(cx, cy, rx, ry, fill="#fff", rot=0, sw=None):
    t = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    s = f' stroke-width="{sw}"' if sw else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{t}{s}/>'


def C(cx, cy, r, fill="#fff", sw=None):
    return E(cx, cy, r, r, fill, 0, sw)


def P(d, fill="#fff", sw=None, extra=""):
    s = f' stroke-width="{sw}"' if sw else ""
    return f'<path d="{d}" fill="{fill}"{s}{extra}/>'


def Ln(d, sw=None):
    return P(d, "none", sw)


def lisse(pts, ferme=True, tension=1.0):
    """Courbe lisse (Catmull-Rom) passant par les points."""
    n = len(pts)
    if ferme:
        p = pts
        d = f"M{f(p[0][0])} {f(p[0][1])}"
        for i in range(n):
            p0, p1, p2, p3 = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6 * tension, p1[1] + (p2[1] - p0[1]) / 6 * tension)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6 * tension, p2[1] - (p3[1] - p1[1]) / 6 * tension)
            d += f" C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
        return d + " Z"
    p = [pts[0]] + pts + [pts[-1]]
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * tension, p1[1] + (p2[1] - p0[1]) / 6 * tension)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * tension, p2[1] - (p3[1] - p1[1]) / 6 * tension)
        d += f" C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    return d


def bosses(cx, cy, rx, ry, n, prof=0.25, depart=0, de=0, a=360):
    """Contour festonné (crinière, nuage, laine). Angles en degrés."""
    pts = []
    for i in range(n + (0 if a == 360 else 1)):
        t = math.radians(depart + a * i / n)
        pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t), t))
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    suite = pts[1:] + ([pts[0]] if a == 360 else [])
    prec = pts[0]
    for p in suite:
        t = (prec[2] + p[2]) / 2 if p[2] > prec[2] else (prec[2] + p[2] + 2 * math.pi) / 2
        k = 1 + prof * 2
        cxp, cyp = cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)
        d += f" Q{f(cxp)} {f(cyp)} {f(p[0])} {f(p[1])}"
        prec = p
    return d + (" Z" if a == 360 else "")


def etoile_d(cx, cy, r, ri=0.45, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        t = math.radians(rot + i * 180 / n)
        rr = r if i % 2 == 0 else r * ri
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"


# ------------------------------------------------------------ visage

def yeux(cx, cy, ecart=72, rx=30, ry=36, ferme=False):
    s = ""
    for x in (cx - ecart, cx + ecart):
        if ferme:
            s += Ln(f"M{f(x-28)} {f(cy)} Q{f(x)} {f(cy+26)} {f(x+28)} {f(cy)}")
        else:
            s += E(x, cy, rx, ry, "#111")
            s += f'<circle cx="{f(x+rx*0.3)}" cy="{f(cy-ry*0.35)}" r="{f(rx*0.38)}" fill="#fff" stroke="none"/>'
            s += f'<circle cx="{f(x-rx*0.35)}" cy="{f(cy+ry*0.4)}" r="{f(rx*0.17)}" fill="#fff" stroke="none"/>'
    return s


def joues(cx, cy, ecart=125, rx=26, ry=15):
    return E(cx - ecart, cy, rx, ry, "#fff", 0, FIN) + E(cx + ecart, cy, rx, ry, "#fff", 0, FIN)


def nez(cx, cy, l=36, h=24):
    return P(f"M{f(cx-l/2)} {f(cy)} Q{f(cx)} {f(cy-8)} {f(cx+l/2)} {f(cy)} "
             f"Q{f(cx+l/2)} {f(cy+h*0.5)} {f(cx)} {f(cy+h)} Q{f(cx-l/2)} {f(cy+h*0.5)} {f(cx-l/2)} {f(cy)} Z",
             "#111", FIN)


def bouche(cx, cy, l=40, type="w"):
    if type == "w":
        return Ln(f"M{f(cx-l)} {f(cy)} Q{f(cx-l/2)} {f(cy+24)} {f(cx)} {f(cy)} "
                  f"Q{f(cx+l/2)} {f(cy+24)} {f(cx+l)} {f(cy)}", FIN + 1)
    if type == "sourire":
        return Ln(f"M{f(cx-l)} {f(cy)} Q{f(cx)} {f(cy+l*0.9)} {f(cx+l)} {f(cy)}", FIN + 1)
    if type == "ouverte":
        return P(f"M{f(cx-l)} {f(cy)} Q{f(cx)} {f(cy+l*1.4)} {f(cx+l)} {f(cy)} Z", "#fff", FIN + 1) + \
            P(f"M{f(cx-l*0.5)} {f(cy+l*0.45)} Q{f(cx)} {f(cy+l*0.2)} {f(cx+l*0.5)} {f(cy+l*0.45)} "
              f"Q{f(cx)} {f(cy+l*1.0)} {f(cx-l*0.5)} {f(cy+l*0.45)} Z", "#fff", FIN - 2)
    return ""


def visage(cx, cy, s=1.0, bouche_t="w", avec_nez=True, ferme=False, avec_joues=True):
    out = yeux(cx, cy, 72 * s, 30 * s, 36 * s, ferme)
    if avec_joues:
        out += joues(cx, cy + 58 * s, 122 * s, 26 * s, 15 * s)
    if avec_nez:
        out += nez(cx, cy + 50 * s, 34 * s, 22 * s)
        out += Ln(f"M{f(cx)} {f(cy+72*s)} L{f(cx)} {f(cy+82*s)}", FIN)
        out += bouche(cx, cy + 82 * s, 30 * s, bouche_t)
    else:
        out += bouche(cx, cy + 62 * s, 30 * s, bouche_t)
    return out


# ------------------------------------------------------------ décors

def nuage(cx, cy, l=150):
    h = l * 0.42
    d = (f"M{f(cx-l/2)} {f(cy+h/2)} "
         f"Q{f(cx-l/2-h*0.7)} {f(cy+h/2)} {f(cx-l/2)} {f(cy-h*0.05)} "
         f"Q{f(cx-l*0.38)} {f(cy-h*0.75)} {f(cx-l*0.12)} {f(cy-h*0.45)} "
         f"Q{f(cx+l*0.05)} {f(cy-h*1.25)} {f(cx+l*0.27)} {f(cy-h*0.4)} "
         f"Q{f(cx+l/2+h*0.2)} {f(cy-h*0.6)} {f(cx+l/2)} {f(cy+h*0.05)} "
         f"Q{f(cx+l/2+h*0.6)} {f(cy+h/2)} {f(cx+l/2-h*0.2)} {f(cy+h/2)} Z")
    return P(d, "#fff", FIN + 1)


def soleil(cx, cy, r=55):
    s = C(cx, cy, r)
    for i in range(10):
        t = math.radians(i * 36)
        s += Ln(f"M{f(cx+(r+16)*math.cos(t))} {f(cy+(r+16)*math.sin(t))} "
                f"L{f(cx+(r+42)*math.cos(t))} {f(cy+(r+42)*math.sin(t))}", FIN + 1)
    s += yeux(cx, cy - 4, 20, 7, 9, ferme=True).replace(f'stroke-width="{FIN}"', 'stroke-width="6"') \
        if False else Ln(f"M{f(cx-26)} {f(cy-6)} q8 -10 16 0 M{f(cx+10)} {f(cy-6)} q8 -10 16 0", 6) + \
        Ln(f"M{f(cx-16)} {f(cy+14)} Q{f(cx)} {f(cy+28)} {f(cx+16)} {f(cy+14)}", 6)
    return s


def fleur(cx, cy, r=24, tige=60, petales=5, feuille=True):
    s = ""
    if tige:
        s += Ln(f"M{f(cx)} {f(cy)} Q{f(cx-6)} {f(cy+tige/2)} {f(cx)} {f(cy+tige)}", FIN)
        if feuille:
            s += P(f"M{f(cx-2)} {f(cy+tige*0.65)} Q{f(cx-34)} {f(cy+tige*0.35)} {f(cx-40)} {f(cy+tige*0.6)} "
                   f"Q{f(cx-26)} {f(cy+tige*0.8)} {f(cx-2)} {f(cy+tige*0.65)} Z", "#fff", FIN - 1)
    for i in range(petales):
        t = math.radians(-90 + i * 360 / petales)
        s += E(cx + r * 0.85 * math.cos(t), cy + r * 0.85 * math.sin(t), r * 0.62, r * 0.62, "#fff", 0, FIN)
    s += C(cx, cy, r * 0.5, "#fff", FIN)
    return s


def tulipe(cx, cy, h=70):
    s = Ln(f"M{f(cx)} {f(cy)} L{f(cx)} {f(cy+h)}", FIN)
    s += P(f"M{f(cx-26)} {f(cy-40)} L{f(cx-13)} {f(cy-22)} L{f(cx)} {f(cy-44)} L{f(cx+13)} {f(cy-22)} "
           f"L{f(cx+26)} {f(cy-40)} Q{f(cx+30)} {f(cy+6)} {f(cx)} {f(cy+4)} Q{f(cx-30)} {f(cy+6)} {f(cx-26)} {f(cy-40)} Z",
           "#fff", FIN)
    s += P(f"M{f(cx)} {f(cy+h*0.7)} Q{f(cx+30)} {f(cy+h*0.3)} {f(cx+36)} {f(cy+h*0.45)} "
           f"Q{f(cx+28)} {f(cy+h*0.75)} {f(cx)} {f(cy+h*0.7)} Z", "#fff", FIN - 1)
    return s


def herbe(cx, cy, k=1.0):
    return Ln(f"M{f(cx-18*k)} {f(cy)} Q{f(cx-16*k)} {f(cy-22*k)} {f(cx-26*k)} {f(cy-34*k)} "
              f"M{f(cx)} {f(cy)} Q{f(cx+2*k)} {f(cy-30*k)} {f(cx-4*k)} {f(cy-46*k)} "
              f"M{f(cx+18*k)} {f(cy)} Q{f(cx+18*k)} {f(cy-22*k)} {f(cx+30*k)} {f(cy-32*k)}", FIN)


def sol(y=SOL, vague=18):
    return Ln(f"M30 {f(y)} Q250 {f(y-vague)} 500 {f(y)} T970 {f(y)}", TRAIT)


def prairie(soleil_g=True, fleurs=True, nuages=True):
    s = sol()
    if soleil_g:
        s += soleil(130, 150)
    if nuages:
        s += nuage(800, 140, 170) + (nuage(330, 95, 120) if not soleil_g else nuage(860, 290, 110))
    if fleurs:
        s += fleur(110, 1095, 26, 55) + tulipe(895, 1095, 52) + fleur(170, 1210, 22, 0)
        s += fleur(830, 1215, 22, 0) + herbe(300, 1235) + herbe(680, 1240, 0.9) + herbe(60, 1180, 0.8)
    return s


def papillon(cx, cy, k=1.0, rot=0):
    s = f'<g transform="rotate({rot} {f(cx)} {f(cy)})">'
    s += E(cx - 22 * k, cy - 14 * k, 24 * k, 20 * k, "#fff", -20, FIN) + E(cx + 22 * k, cy - 14 * k, 24 * k, 20 * k, "#fff", 20, FIN)
    s += E(cx - 18 * k, cy + 14 * k, 16 * k, 13 * k, "#fff", 20, FIN) + E(cx + 18 * k, cy + 14 * k, 16 * k, 13 * k, "#fff", -20, FIN)
    s += E(cx, cy, 6 * k, 24 * k, "#fff", 0, FIN)
    s += Ln(f"M{f(cx-3)} {f(cy-22*k)} q-8 -18 -16 -20 M{f(cx+3)} {f(cy-22*k)} q8 -18 16 -20", 6)
    return s + "</g>"


def coeur_d(cx, cy, r):
    return (f"M{f(cx)} {f(cy+r)} C{f(cx-r*1.7)} {f(cy)} {f(cx-r*0.8)} {f(cy-r*1.3)} {f(cx)} {f(cy-r*0.45)} "
            f"C{f(cx+r*0.8)} {f(cy-r*1.3)} {f(cx+r*1.7)} {f(cy)} {f(cx)} {f(cy+r)} Z")


def svg(contenu):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="100%" height="100%" fill="#fff"/>'
            f'<g stroke="#111" stroke-width="{TRAIT}" stroke-linejoin="round" stroke-linecap="round">'
            f'{contenu}</g></svg>')


def tube(centre, larg, bout_rond=True):
    """Forme épaisse le long d'une ligne (trompe, queue, cou). larg : épaisseur à chaque point."""
    n = len(centre)
    g, d = [], []
    for i, (x, y) in enumerate(centre):
        x0, y0 = centre[max(i - 1, 0)]
        x1, y1 = centre[min(i + 1, n - 1)]
        dx, dy = x1 - x0, y1 - y0
        l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l, dx / l
        w = larg[i] / 2
        g.append((x + nx * w, y + ny * w))
        d.append((x - nx * w, y - ny * w))
    return lisse(g + d[::-1])
