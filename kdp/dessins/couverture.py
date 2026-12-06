"""Illustration en couleur de la couverture : le lion, le panda et le lapin dans un pré."""
import os, subprocess, sys
from PIL import Image, ImageDraw
import perso, pages_a, pages_b

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, "..", "images", "couverture.png")
W, H, ECH = 1600, 1200, 2


def perso_seul(module, fonction):
    pris = {}
    orig = module.animal
    module.animal = lambda o: pris.update(o) or ""
    getattr(module, fonction)()
    module.animal = orig
    pris["fond"] = ""
    pris["premier_plan"] = ""
    return perso.animal(pris)


PLACES = {"lion": (490, 352, 0.62), "panda": (110, 400, 0.5), "lapin": (990, 400, 0.5)}
corps = {"lion": perso_seul(pages_a, "p01"), "panda": perso_seul(pages_a, "p04"), "lapin": perso_seul(pages_b, "p11")}

B = pages_a
decor = B.Ln("M0 900 Q400 820 800 880 T1600 860", 12) + B.soleil(1450, 150, 70) + B.nuage(280, 150, 220) + B.nuage(820, 110, 170) + B.nuage(1180, 260, 130)
devant = ""
for x, y in [(90, 1080), (300, 1150), (560, 1120), (1050, 1130), (1320, 1090), (1520, 1150), (780, 1170)]:
    devant += B.fleur(x, y, 26, 0, 5)
for x, y in [(200, 1000), (1460, 1000), (700, 1080), (950, 1060)]:
    devant += B.herbe(x, y)
devant += B.papillon(420, 330, 1.6, -15) + B.papillon(1470, 470, 1.3, 20)
groupes = "".join(f'<g transform="translate({tx} {ty}) scale({k})">{corps[n]}</g>' for n, (tx, ty, k) in
                  sorted(PLACES.items(), key=lambda t: t[1][2]))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="#fff"/><g stroke="#111" stroke-width="12" stroke-linejoin="round" stroke-linecap="round">'
       f'{decor}{groupes}{devant}</g></svg>')
tmp = SORTIE.replace(".png", "_trait.svg")
with open(tmp, "w") as f:
    f.write(svg)
subprocess.run(["node", os.path.join(ICI, "rendu.js"), tmp], check=True, env=dict(os.environ, ECHELLE=str(ECH)))
os.remove(tmp)
im = Image.open(tmp.replace(".svg", ".png")).convert("RGB")
os.remove(tmp.replace(".svg", ".png"))

COUL = dict(ciel="#BFE6FF", herbe="#9BDB6E", soleil="#FFD54A", nuage="#FFFFFF", criniere="#F28C28", lion="#FFCC66",
            creme="#FFF1D6", rose="#FFB3C1", noir="#3A3A3A", blanc="#FFFFFF", bambou="#7CC66B", carotte="#FF8A3D",
            lapin="#F3E6DA", fleur1="#FF7AA8", fleur2="#FFE066", fleur3="#B39DFF", papillon="#FFA8D9", coeur="#FFD54A")


def remplir(nom, pts, groupe=None):
    c = tuple(int(COUL[nom][i:i + 2], 16) for i in (1, 3, 5))
    for x, y in pts:
        if groupe:
            tx, ty, k = PLACES[groupe]
            x, y = tx + k * x, ty + k * y
        px = (int(x * ECH), int(y * ECH))
        if min(im.getpixel(px)) < 245:
            print("  point déjà rempli ou sur un trait :", nom, groupe, (round(x), round(y)))
            continue
        ImageDraw.floodfill(im, px, c, thresh=40)


remplir("ciel", [(20, 20), (1580, 20), (800, 400), (20, 700), (1580, 700)])
remplir("herbe", [(20, 1190), (1580, 1190), (800, 1195), (400, 1000), (1200, 1000)])
remplir("soleil", [(1450, 150)])
L = "lion"
remplir("criniere", [(500, 285), (255, 500), (745, 500), (500, 725), (300, 650), (700, 650), (790, 845)], L)
remplir("lion", [(600, 420), (400, 800), (600, 800), (500, 1040), (372, 905), (628, 905), (465, 1085), (535, 1085), (350, 312), (650, 312), (700, 960)], L)
remplir("creme", [(440, 960), (440, 595), (560, 595), (350, 350), (650, 350), (408, 1100), (592, 1100)], L)
remplir("rose", [(378, 560), (622, 560)], L)
P_ = "panda"
remplir("blanc", [(600, 420)], P_)
remplir("noir", [(340, 300), (660, 300), (391, 563), (609, 563), (420, 860), (580, 860), (465, 1085), (535, 1085), (440, 760)], P_)
remplir("bambou", [(540, 800), (540, 720)], P_)
remplir("rose", [(372, 578), (628, 578)], P_)
Lp = "lapin"
remplir("lapin", [(600, 420), (500, 740), (500, 1040), (372, 905), (628, 905), (465, 1085), (535, 1085), (457, 240), (543, 240), (680, 1000)], Lp)
remplir("rose", [(410, 250), (590, 250), (368, 565), (632, 565)], Lp)
remplir("creme", [(440, 980)], Lp)
remplir("carotte", [(498, 866)], Lp)
for i, (x, y) in enumerate([(90, 1080), (300, 1150), (560, 1120), (1050, 1130), (1320, 1090), (1520, 1150), (780, 1170)]):
    c = ["fleur1", "fleur3", "fleur1", "fleur3", "fleur1", "fleur3", "fleur1"][i]
    for k in range(5):
        import math
        t = math.radians(-90 + k * 72)
        remplir(c, [(x + 22 * math.cos(t) * 1.0, y + 22 * math.sin(t) * 1.0)])
    remplir("fleur2", [(x, y)])
for cx, cy, k in [(420, 330, 1.6), (1470, 470, 1.3)]:
    for dx, dy in [(-24, -16), (24, -16), (-18, 16), (18, 16)]:
        remplir("papillon", [(cx + dx * k, cy + dy * k)])
im.save(SORTIE)
print("Couverture :", os.path.abspath(SORTIE), im.size)
