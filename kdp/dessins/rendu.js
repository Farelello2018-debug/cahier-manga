// Rend chaque fichier SVG donné en PNG haute définition (taille du SVG x ECHELLE).
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const s = fs.readFileSync(f, 'utf8');
    const m = s.match(/width="(\d+)" height="(\d+)"/);
    const p = await b.newPage({ viewport: { width: +m[1], height: +m[2] }, deviceScaleFactor: +(process.env.ECHELLE || 2) });
    await p.setContent('<html><body style="margin:0">' + s + '</body></html>');
    await p.screenshot({ path: f.replace(/\.svg$/, '.png') });
    await p.close();
  }
  await b.close();
})();
