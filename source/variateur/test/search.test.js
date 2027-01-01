const test = require('node:test'), assert = require('node:assert'), { find } = require('../app/search.js');
const D = require('../faults.json'), S = n => D.series.find(s => s.serie === n).codes;
const ex = (s, q) => find(S(s), q).exact.map(x => x.c.code), near = (s, q) => find(S(s), q).near.map(x => x.c.code);
test('every code finds itself first', () => { for (const s of D.series) for (const c of s.codes) assert.equal(find(s.codes, c.code).exact[0]?.c.code, c.code, s.serie + ' ' + c.code); });
test('case, spaces and punctuation do not matter', () => { assert.deepEqual(ex('Goodrive20', 'oc1'), ['OC1']); assert.deepEqual(ex('Goodrive20', ' OC 1 '), ['OC1']); assert.deepEqual(ex('FR-A800', 'eoc1'), ['E.OC1']); });
test('codes that differ only by case are both shown, typed one first', () => { assert.deepEqual(ex('FR-A800', 'oL'), ['oL', 'OL']); assert.deepEqual(ex('FR-A800', 'OL'), ['OL', 'oL']); });
test('O and 0 are close, not exact', () => { assert.deepEqual(ex('FRENIC-Lift LM3', 'OC1'), []); assert.equal(near('FRENIC-Lift LM3', 'OC1')[0], '0C1'); });
test('dropped leading zero', () => { assert.deepEqual(ex('MX2 (3G3MX2-V2)', 'E7'), []); assert.equal(near('MX2 (3G3MX2-V2)', 'E7')[0], 'E07'); });
test('a bare number finds the lettered code', () => { assert.equal(near('MX2 (3G3MX2-V2)', '7')[0], 'E07'); assert.ok(ex('ARCODE', '30').includes('30')); });
test('a different letter is not close', () => assert.deepEqual(near('Goodrive20', 'OC1'), []));
test('the text on the display finds its code', () => { assert.ok(near('ACS580', 'earth leakage').includes('2330')); assert.ok(near('ACS580', 'fuite').includes('2330')); });
test('a documented range covers the codes inside it only', () => { assert.deepEqual(ex('MX2 (3G3MX2-V2)', 'E44'), ['E43']); assert.deepEqual(ex('MX2 (3G3MX2-V2)', 'E46'), []); });
test('either half of an ADL300 display works', () => { assert.deepEqual(ex('ADL300', 'OV'), ['1 OV']); assert.deepEqual(ex('ADL300', '1'), ['1 OV']); });
test('Turkish text works without accents', () => assert.deepEqual(ex('HD Driver', 'asiri akim'), ['Aşırı Akım']));
test('a code with only punctuation around it', () => assert.deepEqual(ex('VFD-EL', 'cE--'), ['cE--']));
test('an unknown code gives nothing exact', () => { const r = find(S('Goodrive20'), 'ZZ99'); assert.equal(r.exact.length + r.near.length, 0); });
test('empty search gives nothing', () => { const r = find(S('Goodrive20'), '  '); assert.equal(r.exact.length + r.near.length, 0); });
test('data is French and complete', () => {
  assert.ok(!/[\u0600-\u06ff]/.test(JSON.stringify(D)));
  for (const s of D.series) for (const c of s.codes) { const f = D.familles[c.famille]; assert.ok(c.nom && f && f.solutions.length, s.serie + c.code); }
  const t = JSON.stringify(D.familles); assert.ok(!/(?<!Ne jamais )pont(er|ez) (la chaîne|le circuit|les serrures)/i.test(t));
});
