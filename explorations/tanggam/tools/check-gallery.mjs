// Responsive, console and interaction checks for gallery.html.
// node tools/check-gallery.mjs [path-to-playwright-index.mjs] [chrome-path]
import { writeFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
const pw = process.argv[2] || '/opt/node22/lib/node_modules/playwright/index.mjs';
const exe = process.argv[3] || '/usr/bin/google-chrome';
const { chromium } = await import(pw);
const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const url = pathToFileURL(path.join(root, 'gallery.html')).href;
const b = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] });
const out = { widths: [], errors: [], interactions: {} };
for (const w of [360, 768, 1280]) {
  const p = await b.newPage({ viewport: { width: w, height: 800 } });
  p.on('pageerror', e => out.errors.push(`${w}: ${e.message}`));
  p.on('console', m => { if (m.type() === 'error') out.errors.push(`${w}: ${m.text()}`); });
  await p.goto(url); await p.waitForTimeout(800);
  const r = await p.evaluate(() => {
    const vw = document.documentElement.clientWidth;
    const wide = [...document.querySelectorAll('body *')].filter(e => { const b = e.getBoundingClientRect(); return b.right > vw + 1 && !e.closest('.scroll') && !e.closest('.rail') && getComputedStyle(e).position !== 'fixed'; }).length;
    const small = [...document.querySelectorAll('button, select, .chip, .rail a')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 44).length;
    return { vw, sw: document.documentElement.scrollWidth, wide, small };
  });
  out.widths.push({ width: w, ...r, ok: r.sw <= r.vw && r.wide === 0 });
  await p.screenshot({ path: `/tmp/tg-gallery-${w}.png`, fullPage: false });
  await p.close();
}
const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
await p.goto(url); await p.waitForTimeout(500);
await p.click('[data-det="01"]'); out.interactions.details = await p.evaluate(() => document.getElementById('det').open);
await p.click('#det [data-close]');
await p.check('[data-cmp="01"]'); await p.check('[data-cmp="06"]'); await p.check('[data-cmp="02"]');
out.interactions.compareLimit = await p.evaluate(() => [...document.querySelectorAll('[data-cmp]')].filter(e => e.disabled).length === 12);
await p.click('#trayOpen'); out.interactions.compare = await p.evaluate(() => document.querySelectorAll('#cmpBody .cmpcol').length);
await p.click('#cmp [data-close]'); await p.click('#trayClear');
await p.click('[data-f="Recommended"]'); out.interactions.filterRecommended = await p.evaluate(() => document.querySelectorAll('#cards .card').length);
await p.click('[data-f="All"]');
await p.close();
const rm = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
await rm.goto(url); await rm.waitForTimeout(600);
out.interactions.reducedMotionEndState = await rm.evaluate(() => { const s = document.querySelector('#heroAsm .asm'); return s.classList.contains('done') && !s.classList.contains('go'); });
await b.close();
writeFileSync(path.join(root, 'gallery-check.json'), JSON.stringify(out, null, 1));
console.log(JSON.stringify(out, null, 1));
