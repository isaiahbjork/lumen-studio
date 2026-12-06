// Renders the client screens in tools/screens/*.html to site/images/screens/*.webp (full-page, 1x and 2x for phones).
// node tools/screens.mjs   (needs playwright; PW_CHROME may point at a Chromium binary)
import { chromium } from 'playwright';
import { execFileSync } from 'node:child_process';
import { mkdirSync } from 'node:fs';
const root = new URL('..', import.meta.url).pathname;
const out = root + 'site/images/screens/'; mkdirSync(out, { recursive: true });
const jobs = [['ledgerline-app', 1440, 900, 1], ['ledgerline-phone', 390, 844, 2], ['pellham-site', 1440, 900, 1], ['outset-site', 1440, 900, 1]];
const b = await chromium.launch({ executablePath: process.env.PW_CHROME || undefined });
for (const [name, w, h, dpr] of jobs) {
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
  await p.goto('file://' + root + 'tools/screens/' + name + '.html'); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const png = out + name + '.png';
  await p.screenshot({ path: png, fullPage: true });
  execFileSync('python3', ['-c', `from PIL import Image; im=Image.open('${png}').convert('RGB'); im.save('${out}${name}.webp','WEBP',quality=80,method=6); print('${name}', im.size)`], { stdio: 'inherit' });
  execFileSync('rm', [png]);
  await p.close();
}
await b.close();
