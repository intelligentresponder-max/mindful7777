// mindful7777 · Export der Diagramme und Icons für Buch (Druck + Kindle) und Website
//
//   python3 scripts/diagramme.py   (zuerst: SVGs schreiben)
//   node scripts/buch-export.mjs
//
// Ergebnis:
//   buch/bilder/<id>.png            300 dpi (1346 × 709 px), Graustufen – für Word/Atticus/Vellum
//   buch/bilder/<id>.pdf            Vektor, 114 × 60 mm – für den Druck-Satz (KDP Taschenbuch)
//   buch/icons/<name>.svg           Icon schwarz, Vektor
//   buch/icons/<name>.pdf           Icon als Vektor-PDF, 10 × 10 mm
//   buch/icons/<name>@2x.png        Icon 96 × 96 px für das Kindle-E-Book (doppelte Größe)
//   assets/images/ki/<web-id>.webp      1600 px breit (Website)
//   assets/images/ki/<web-id>-800.webp  800 px breit (srcset)
//
// Braucht nur das vorinstallierte Playwright (Chromium). Keine Netzverbindung nötig.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright'); // vorinstalliert oder: npm i -g playwright

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BUCH = path.join(ROOT, 'buch', 'bilder');
const KI = path.join(ROOT, 'assets', 'images', 'ki');
const ICONS_IN = path.join(ROOT, 'assets', 'icons');
const ICONS_OUT = path.join(ROOT, 'buch', 'icons');
fs.mkdirSync(ICONS_OUT, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage();

async function render(svg, w, h, scale = 1) {
  await page.setViewportSize({ width: w, height: h });
  await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
  await page.$eval('svg', (el, [w, h]) => { el.setAttribute('width', w); el.setAttribute('height', h); el.style.display = 'block'; }, [w, h]);
  return page.screenshot({ omitBackground: true, clip: { x: 0, y: 0, width: w, height: h }, scale: 'css' });
}

async function pdf(svg, wmm, hmm, out) {
  await page.setContent(`<html><head><style>@page{size:${wmm}mm ${hmm}mm;margin:0}html,body{margin:0}svg{display:block;width:${wmm}mm;height:${hmm}mm}</style></head><body>${svg}</body></html>`);
  await page.pdf({ path: out, width: `${wmm}mm`, height: `${hmm}mm`, printBackground: true, pageRanges: '1' });
}

async function webp(pngBuf, width, out) {
  const data = await page.evaluate(async ([b64, width]) => {
    const img = new Image();
    img.src = 'data:image/png;base64,' + b64;
    await img.decode();
    const c = document.createElement('canvas');
    c.width = width; c.height = Math.round(img.height * width / img.width);
    c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
    return c.toDataURL('image/webp', 0.9);
  }, [pngBuf.toString('base64'), width]);
  fs.writeFileSync(out, Buffer.from(data.split(',')[1], 'base64'));
}

let n = 0;
// Buch-Diagramme
for (const f of fs.readdirSync(BUCH).filter(f => f.endsWith('.svg'))) {
  const svg = fs.readFileSync(path.join(BUCH, f), 'utf8');
  if (svg.includes('data-generator="illustrationen.py"')) continue; // eigene Größe: scripts/illustrationen.py
  const id = f.slice(0, -4);
  fs.writeFileSync(path.join(BUCH, id + '.png'), await render(svg, 1346, 709));
  await pdf(svg, 114, 60, path.join(BUCH, id + '.pdf'));
  n += 2;
}
// Web-Diagramme
for (const f of fs.readdirSync(KI).filter(f => f.endsWith('.svg'))) {
  const svg = fs.readFileSync(path.join(KI, f), 'utf8');
  if (svg.includes('data-generator="illustrationen.py"')) continue; // eigene Größe: scripts/illustrationen.py
  const id = f.slice(0, -4);
  const png = await render(svg, 1600, 900);
  await webp(png, 1600, path.join(KI, id + '.webp'));
  await webp(png, 800, path.join(KI, id + '-800.webp'));
  n += 2;
}
// Icons: schwarz für den S/W-Druck und das Kindle-E-Book
for (const f of fs.readdirSync(ICONS_IN).filter(f => f.endsWith('.svg'))) {
  const name = f.slice(0, -4);
  let svg = fs.readFileSync(path.join(ICONS_IN, f), 'utf8').replace(/<!--.*?-->/gs, '').replace(/currentColor/g, '#000000');
  fs.writeFileSync(path.join(ICONS_OUT, name + '.svg'), svg.trim() + '\n');
  fs.writeFileSync(path.join(ICONS_OUT, name + '@2x.png'), await render(svg, 96, 96));
  await pdf(svg, 10, 10, path.join(ICONS_OUT, name + '.pdf'));
  n += 3;
}
await browser.close();
console.log(`${n} Dateien exportiert (buch/bilder/, buch/icons/, assets/images/ki/)`);
