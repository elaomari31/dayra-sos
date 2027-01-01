// Code search. It never guesses: an exact hit and a look-alike are always reported separately.
(function (root) {
  const fold = s => String(s).replace(/ı/g, 'i').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase();
  const norm = s => fold(s).replace(/[^A-Z0-9]/g, '');
  // Displays mix O and 0, and people drop leading zeros: OC1 / 0C1, E07 / E7
  const loose = s => norm(s).replace(/O/g, '0').replace(/(^|[^0-9])0+(?=[0-9])/g, '$1');
  const digits = s => { const m = /^[A-Z]{0,2}0*(\d+)$/.exec(norm(s)); return m && m[1]; };
  const inRange = (c, q) => {
    if (!c.jusqua) return false;
    const a = /^(\D*)(\d+)$/.exec(norm(c.code)), b = /^(\D*)(\d+)$/.exec(norm(c.jusqua)), x = /^(\D*)(\d+)$/.exec(norm(q));
    return !!(a && b && x && a[1] === x[1] && +x[2] >= +a[2] && +x[2] <= +b[2]);
  };
  // 0 and 1: the code itself. 2 and up: only close to what was typed.
  function rank(c, q) {
    const n = norm(q), k = norm(c.code);
    if (!n) return q.trim() && c.code === q.trim() ? 0 : -1;
    if (c.code === q.trim()) return 0;
    if (k === n || inRange(c, q)) return 1;
    if (/\s/.test(c.code) && /^\d/.test(c.code) && c.code.split(/\s+/).some(p => norm(p) === n)) return 1; // ADL300 shows "1 OV"
    if (loose(c.code) === loose(q)) return 2;
    const d = digits(q); if (d && d === digits(c.code) && (/^\d+$/.test(n) || /^\d+$/.test(k))) return 3; // OC1 is not OV1
    if (k.startsWith(n)) return 4;
    if (n.length >= 3 && (k.includes(n) || fold(c.nom + ' ' + (c.affiche || '')).includes(fold(q.trim())))) return 5;
    return -1;
  }
  function find(codes, q) {
    const r = codes.map((c, i) => ({ c, i, r: rank(c, q) })).filter(x => x.r >= 0).sort((a, b) => a.r - b.r || a.i - b.i);
    return { exact: r.filter(x => x.r < 2), near: r.filter(x => x.r >= 2) };
  }
  const api = { find, norm, fold };
  if (typeof module !== 'undefined') module.exports = api; else root.Search = api;
})(this);
