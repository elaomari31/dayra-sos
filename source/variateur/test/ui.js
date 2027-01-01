// UI check at phone size. usage: node test/ui.js [screenshot dir]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
const root = path.join(__dirname, '..'), out = process.argv[2];
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };
(async () => {
  const srv = http.createServer((q, r) => { const p = q.url === '/' ? '/index.html' : q.url, f = p === '/faults.json' ? path.join(root, p) : path.join(root, 'app', path.normalize(p)); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': mime[path.extname(f)] || 'text/plain' }); r.end(b); }); }).listen(0);
  const url = `http://localhost:${srv.address().port}/`, br = await chromium.launch(), errors = [];
  const cx = await br.newContext({ viewport: { width: 360, height: 740 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
  const pg = await cx.newPage(); pg.on('pageerror', e => errors.push(e.message)); pg.on('console', m => m.type() === 'error' && !/favicon/.test(m.location().url) && errors.push(m.text()));
  const shot = n => out && pg.screenshot({ path: path.join(out, n + '.png') });
  const wide = async n => assert.ok(await pg.evaluate(() => document.documentElement.scrollWidth <= innerWidth), n + ' scrolls sideways');
  await pg.goto(url); await pg.getByRole('heading', { name: 'Marques' }).waitFor(); await shot('1-accueil'); await wide('home');
  await pg.getByRole('button', { name: /^INVT/ }).click(); await pg.getByRole('button', { name: /^Goodrive20 / }).click();
  await pg.getByLabel(/Code affiché/).fill('oc1'); await pg.getByText('Code trouvé').waitFor(); await shot('2-modele');
  await pg.getByRole('button', { name: /^OC1/ }).click(); await pg.getByText('Solution, étape par étape').waitFor(); await shot('3-defaut'); await wide('fault');
  await pg.goBack(); assert.equal(await pg.getByLabel(/Code affiché/).inputValue(), 'oc1');
  await pg.getByLabel(/Code affiché/).fill('ZZ99'); await pg.getByText("« ZZ99 » n'est pas dans les données de ce modèle.").waitFor(); await shot('4-inconnu');
  await pg.goBack(); await pg.goBack(); await pg.getByText('Consultés récemment').waitFor();
  await pg.getByRole('tab', { name: 'Ascenseurs' }).click(); await pg.getByRole('button', { name: /^Arkel/ }).click(); await pg.getByText('ARCUBE').waitFor(); await shot('5-arkel');
  await pg.getByRole('button', { name: /^ARCODE/ }).click(); await pg.getByLabel(/Code affiché/).fill('30'); await pg.getByRole('button', { name: /^30/ }).first().click(); await pg.getByText('Ne jamais ponter').first().waitFor(); await shot('6-ascenseur');
  await pg.goto(url + '#/a'); await pg.getByLabel(/Code affiché/).fill('OC'); await pg.getByText(/choisissez votre appareil|Codes proches/).first().waitFor(); await shot('7-global'); await wide('global');
  await pg.emulateMedia({ colorScheme: 'dark' }); await shot('8-nuit'); await pg.emulateMedia({ colorScheme: 'light' });
  await pg.goto(url + '#/v'); await pg.getByRole('button', { name: /^INVT/ }).click(); await pg.getByRole('button', { name: /^Goodrive20 / }).click(); assert.equal(await pg.getByLabel(/Code affiché/).inputValue(), ''); // a fresh visit starts empty
  await pg.reload(); // drop what was typed
  // every screen opens, in both tabs, without an error or sideways scroll
  const D = JSON.parse(fs.readFileSync(path.join(root, 'faults.json'), 'utf8')), e = encodeURIComponent; let n = 0;
  const bad = await pg.evaluate(async hs => { const bad = []; for (const [h, t] of hs) { location.hash = h; await new Promise(r => setTimeout(r)); if (!document.body.innerText.includes(t) || document.documentElement.scrollWidth > innerWidth) bad.push(h); } return bad; },
    D.series.flatMap(s => [[`#/m/${s.ascenseur ? 'a' : 'v'}/${e(s.marque)}`, s.serie], [`#/s/${e(s.marque)}/${e(s.serie)}`, 'Tous les codes'], ...s.codes.map(c => [`#/d/${e(s.marque)}/${e(s.serie)}/${e(c.code)}`, c.nom])]).map(x => (n++, x)));
  assert.deepEqual(bad, []); assert.deepEqual(errors, []);
  console.log('UI ok,', n, 'screens opened'); await br.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
