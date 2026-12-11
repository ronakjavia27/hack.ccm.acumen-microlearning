// DEV-ONLY: pixel gate for the note-bundle round trip. For every <name>.orig.html / <name>.rebuilt.html pair in DIR
// (written by roundtrip_corpus.py --keep) take 6 full-page screenshots of each (390/1100 px x light/dark, plus the
// interactive view with every flashcard open and every tab group switched) and compare the PNG bytes in memory.
// Identical renders give identical bytes, so this is stricter than a tolerance diff. Differing pairs are saved to DIR/pixfail/.
//   node scripts/migrate/pixel_corpus.js migration_work/roundtrip [--only NAME] [--concurrency 4]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const dir = path.resolve(process.argv[2] || 'migration_work/roundtrip');
const only = (process.argv.indexOf('--only') > 0) ? process.argv[process.argv.indexOf('--only') + 1].toLowerCase() : '';
const conc = (process.argv.indexOf('--concurrency') > 0) ? +process.argv[process.argv.indexOf('--concurrency') + 1] : 4;
const names = fs.readdirSync(dir).filter(f => f.endsWith('.orig.html')).map(f => f.slice(0, -'.orig.html'.length))
  .filter(n => !only || n.toLowerCase().includes(only)).sort();
const views = [];
for (const w of [390, 1100]) { views.push({ w, scheme: 'light' }, { w, scheme: 'dark' }, { w, scheme: 'light', interactive: true }); }
(async () => {
  const b = await chromium.launch();
  let total = 0, same = 0; const fails = [];
  const shot = async (kind, n, v) => {
    const ctx = await b.newContext({ viewport: { width: v.w, height: 900 }, colorScheme: v.scheme, deviceScaleFactor: 1 });
    const pg = await ctx.newPage();
    await pg.goto('file://' + path.join(dir, `${n}.${kind}.html`));
    await pg.waitForTimeout(60);
    if (v.interactive) {
      await pg.evaluate(() => {
        document.querySelectorAll('details.fc').forEach(d => d.open = true);
        document.querySelectorAll('[data-tabs]').forEach(g => { const bs = g.querySelectorAll('button'); if (bs.length) bs[bs.length - 1].click(); });
      });
    }
    const buf = await pg.screenshot({ fullPage: true });
    await ctx.close();
    return buf;
  };
  const retried = [];
  const work = async (n) => {
    for (const v of views) {
      const tag = `${v.w}.${v.scheme}${v.interactive ? '.interactive' : ''}`;
      let [a, c] = [await shot('orig', n, v), await shot('rebuilt', n, v)];
      total++;
      // Chromium can rasterise a very tall page differently under load. A real conversion difference is stable, so a
      // mismatch is re-taken (fresh contexts) up to twice; pairs that only pass on a retry are listed under `retried`.
      let tries = 0;
      while (!a.equals(c) && tries < 2) { tries++; [a, c] = [await shot('orig', n, v), await shot('rebuilt', n, v)]; }
      if (a.equals(c)) { same++; if (tries) retried.push(`${n} ${tag} (passed on retry ${tries})`); }
      else {
        fails.push(`${n} ${tag}`);
        fs.mkdirSync(path.join(dir, 'pixfail'), { recursive: true });
        fs.writeFileSync(path.join(dir, 'pixfail', `${n}.${tag}.orig.png`), a);
        fs.writeFileSync(path.join(dir, 'pixfail', `${n}.${tag}.rebuilt.png`), c);
      }
    }
  };
  const q = names.slice();
  await Promise.all(Array.from({ length: conc }, async () => { while (q.length) await work(q.shift()); }));
  await b.close();
  console.log(JSON.stringify({ files: names.length, pairs: total, identical: same, retried, differing: fails }, null, 1));
  process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
