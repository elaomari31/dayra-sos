'use strict';
const $ = id => document.getElementById(id), bar = $('bar'), view = $('view');
const el = (tag, props, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(props || {})) k.startsWith('on') ? n.addEventListener(k.slice(2), v) : n.setAttribute(k, v); n.append(...kids.flat().filter(x => x != null && x !== false)); return n; };
if (!Element.prototype.replaceChildren) Element.prototype.replaceChildren = function (...n) { this.textContent = ''; this.append(...n); }; // WebView older than 86
const MAX = 60, TABS = { v: 'Variateurs', a: 'Ascenseurs' };
const SAFETY = "Couper l'alimentation et attendre la décharge des condensateurs avant d'ouvrir le variateur. Intervention réservée à un technicien qualifié.";
const SAFETY_LIFT = "Mettre l'ascenseur hors service et vérifier que personne n'est en cabine ou en gaine avant d'intervenir. Ne jamais ponter la chaîne de sécurité. Intervention réservée à un technicien ascensoriste qualifié.";
let D, typed = {}, tab = 'v';
const inTab = (s, t) => t === 'a' ? s.ascenseur : s.type === 'variateur';
const missIn = (m, t) => t === 'a' ? m.ascenseur : !m.ascenseur || D.series.some(s => s.marque === m.marque && inTab(s, 'v'));
const go = h => { location.hash = h; };
const enc = encodeURIComponent;
const link = (s, c) => `#/d/${enc(s.marque)}/${enc(s.serie)}/${enc(c.code)}`;
const plural = (n, w) => `${n} ${w}${n > 1 ? 's' : ''}`;
const load = () => { try { const r = JSON.parse(localStorage.getItem('recents')); return Array.isArray(r) ? r.filter(x => typeof x === 'string') : []; } catch (e) { return []; } };
const remember = h => { try { localStorage.setItem('recents', JSON.stringify([h, ...load().filter(x => x !== h)].slice(0, 6))); } catch (e) { /* storage full or off: history is optional */ } };
const kind = s => s.type === 'armoire' ? 'Carte de commande' : s.ascenseur ? "Variateur d'ascenseur" : 'Variateur';

function head(title, sub, back) {
  bar.replaceChildren(el('div', { class: 'top' },
    back && el('button', { class: 'back', 'aria-label': 'Retour', onclick: () => history.length > 1 ? history.back() : go('#/') }),
    el('h1', {}, title, sub && el('small', {}, sub))));
  if (back) bar.querySelector('.back').innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>';
  document.title = title;
}
const section = (title, rows) => rows.length ? el('section', { class: 'sec' }, el('h2', {}, title), el('ul', { class: 'list' }, rows.map(r => el('li', {}, r)))) : null;
const label = c => c.jusqua ? `${c.code} à ${c.jusqua}` : c.code;
const codeRow = (s, c, where) => el('button', { class: 'row', onclick: () => go(link(s, c)) }, el('span', { class: 'c' }, label(c)), el('span', { class: 't' }, c.nom, where && el('small', {}, `${s.marque} ${s.serie}`)));
const field = (key, text, onchange) => {
  const i = el('input', { type: 'text', autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false', enterkeyhint: 'search', maxlength: '40', placeholder: '- - - -' });
  i.value = typed[key] || ''; i.addEventListener('input', () => { typed[key] = i.value; onchange(i.value); });
  i.addEventListener('keydown', e => { if (e.key === 'Enter') i.blur(); });
  return el('label', { class: 'lcd' }, el('span', {}, text), i);
};
const limited = (rows, make) => { const out = rows.slice(0, MAX).map(make); if (rows.length > MAX) out.push(el('p', { class: 'row' }, `${rows.length - MAX} autres résultats : précisez le code ou choisissez la marque.`)); return out; };

function home(t) {
  tab = t; head('Code Défaut', 'Variateurs et ascenseurs');
  bar.append(el('div', { class: 'tabs', role: 'tablist' }, Object.entries(TABS).map(([k, v]) => el('button', { role: 'tab', 'aria-selected': String(k === t), onclick: () => location.replace('#/' + k) }, v))));
  const box = el('div', { class: 'stack' });
  const all = D.series.filter(s => inTab(s, t));
  const draw = q => {
    if (q.trim()) {
      const hits = all.map(s => { const r = Search.find(s.codes, q); return [r.exact.map(x => [s, x.c]), r.near.map(x => [s, x.c, x.r])]; });
      const exact = hits.flatMap(h => h[0]), near = hits.flatMap(h => h[1]).sort((a, b) => a[2] - b[2]);
      box.replaceChildren(...[exact.length ? section(`Code « ${q.trim()} » : choisissez votre appareil`, limited(exact, ([s, c]) => codeRow(s, c, true))) : absent(q, 'les données de cet onglet'),
        section('Codes proches', limited(near, ([s, c]) => codeRow(s, c, true)))].filter(Boolean));
      return;
    }
    const brands = [...new Set([...all.map(s => s.marque), ...D.manquants.filter(m => missIn(m, t)).map(m => m.marque)])].sort((a, b) => a.localeCompare(b, 'fr'));
    const recents = load().map(h => [h, resolve(h)]).filter(([, r]) => r && inTab(r[0], t));
    box.replaceChildren(...[section('Marques', brands.map(b => {
      const n = all.filter(s => s.marque === b).length;
      return el('button', { class: n ? 'row' : 'row off', onclick: () => go(`#/m/${t}/${enc(b)}`) }, el('span', { class: 't' }, el('b', {}, b)), el('span', { class: 'n' }, n ? plural(n, 'modèle') : 'pas encore disponible')); })),
    section('Consultés récemment', recents.map(([, [s, c]]) => codeRow(s, c, true)))].filter(Boolean).reverse());
  };
  view.replaceChildren(field('home-' + t, 'Code affiché, toutes marques', draw), box); draw(typed['home-' + t] || '');
}
const absent = (q, where) => el('div', { class: 'none', role: 'status' }, el('b', {}, `« ${q.trim()} » n'est pas dans ${where}.`), el('p', {}, "Vérifiez le code sur l'afficheur. Si le code est bien celui-ci, consultez le manuel de l'appareil."));

function brand(t, b) {
  tab = t; const own = D.series.filter(s => s.marque === b && inTab(s, t)), miss = D.manquants.filter(m => m.marque === b && missIn(m, t));
  if (!own.length && !miss.length) return home(t);
  head(b, TABS[t], true);
  view.replaceChildren(...[section('Choisissez le modèle', own.map(s => el('button', { class: 'row', onclick: () => { delete typed[s.marque + '/' + s.serie]; go(`#/s/${enc(s.marque)}/${enc(s.serie)}`); } }, el('span', { class: 't' }, el('b', {}, s.serie), el('small', {}, kind(s) + (s.complet ? '' : ', liste partielle'))), el('span', { class: 'n' }, plural(s.codes.length, 'code'))))),
    section('Pas encore disponible', miss.map(m => el('div', { class: 'row off' }, el('span', { class: 't' }, el('b', {}, m.serie), el('small', {}, m.raison)))))].filter(Boolean));
}

function serie(s) {
  head(s.serie, s.marque, true);
  const key = s.marque + '/' + s.serie, box = el('div', { class: 'stack' });
  const draw = q => {
    if (!q.trim()) return box.replaceChildren(section(`Tous les codes (${s.codes.length})`, s.codes.map(c => codeRow(s, c))));
    const r = Search.find(s.codes, q);
    box.replaceChildren(...[r.exact.length ? section('Code trouvé', r.exact.map(x => codeRow(s, x.c))) : absent(q, 'les données de ce modèle'), section('Codes proches', r.near.map(x => codeRow(s, x.c)))].filter(Boolean));
  };
  view.replaceChildren(...[field(key, "Code affiché sur l'appareil", draw), !s.complet && el('p', { class: 'note' }, 'Liste partielle : tous les codes de ce modèle ne sont pas encore enregistrés.'), box].filter(Boolean)); draw(typed[key] || '');
}

function fault(s, c) {
  const f = D.familles[c.famille], info = c.famille === 'INFO';
  head(s.serie, s.marque, true); remember(link(s, c));
  view.replaceChildren(...[
    el('div', { class: c.code.length > 8 || c.jusqua ? 'screen long' : 'screen' }, label(c)),
    el('p', { class: 'name', role: 'heading', 'aria-level': '2' }, c.nom, f.nom !== c.nom && el('small', {}, `Type : ${f.nom}`)),
    c.affiche && el('p', { class: 'box' }, el('span', {}, el('b', {}, 'Texte affiché : '), c.affiche)),
    c.note && el('p', { class: 'note' }, el('b', {}, 'Pour ce modèle : '), c.note),
    el('p', { class: 'note stop' }, el('b', {}, 'Sécurité : '), s.ascenseur ? SAFETY_LIFT + ' ' + SAFETY.split('. ')[0] + '.' : SAFETY),
    el('section', { class: 'box' }, el('h2', {}, info ? 'Que faire' : 'Solution, étape par étape'), el(info ? 'ul' : 'ol', {}, f.solutions.map(x => el('li', {}, x)))),
    f.causes.length && el('section', { class: 'box' }, el('h2', {}, 'Causes possibles'), el('ul', {}, f.causes.map(x => el('li', {}, x)))),
    el('div', { class: 'src' }, el('p', {}, s.verifie === 'manuel' ? 'Le code et sa signification viennent du manuel du fabricant. Les causes et la solution sont des conseils généraux pour ce type de défaut.' : "Le code vient d'un extrait du fabricant, le manuel complet n'a pas été consulté. Les causes et la solution sont des conseils généraux pour ce type de défaut."),
      el('p', {}, el('a', { href: s.source.url, rel: 'noreferrer' }, 'Source : ' + s.source.titre)))].filter(Boolean));
}

function resolve(h) {
  let p; try { p = h.split('/').slice(1).map(decodeURIComponent); } catch (e) { return null; }
  if (p[0] !== 'd') return null;
  const s = D.series.find(x => x.marque === p[1] && x.serie === p[2]), c = s && s.codes.find(x => x.code === p[3]);
  return c ? [s, c] : null;
}
const seen = {};
let here = '';
function route() {
  const h = location.hash || '#/v'; seen[here] = scrollY; const back = h in seen; here = h;
  let p; try { p = h.split('/').slice(1).map(decodeURIComponent); } catch (e) { p = []; }
  const s = p[0] === 's' && D.series.find(x => x.marque === p[1] && x.serie === p[2]), r = resolve(h);
  if (p[0] === 'm') brand(p[1] === 'a' ? 'a' : 'v', p[2]); else if (s) serie(s); else if (r) fault(...r); else home(p[0] === 'a' ? 'a' : 'v');
  view.focus({ preventScroll: true }); scrollTo(0, back && !r ? seen[h] : 0);
}
(window.FAULTS ? Promise.resolve(window.FAULTS) : fetch('faults.json').then(r => r.json())).then(d => { D = d; addEventListener('hashchange', route); route(); })
  .catch(() => view.replaceChildren(el('p', { class: 'note stop' }, "Les données n'ont pas pu être chargées. Fermez l'application et rouvrez-la.")));
