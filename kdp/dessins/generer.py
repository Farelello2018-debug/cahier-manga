"""Génère les 50 dessins (SVG puis PNG haute définition) dans kdp/images."""
import os, subprocess, sys
import pages_e as m

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, "..", "images")
os.makedirs(SORTIE, exist_ok=True)
fichiers = []
for i in range(1, 51):
    f = os.path.join(SORTIE, "%02d.svg" % i)
    with open(f, "w") as h:
        h.write(m.svg(getattr(m, "p%02d" % i)()))
    fichiers.append(f)
subprocess.run(["node", os.path.join(ICI, "rendu.js")] + fichiers, check=True, env=dict(os.environ, ECHELLE="2.4"))
for f in fichiers:
    os.remove(f)
print("50 dessins générés dans", os.path.abspath(SORTIE))
