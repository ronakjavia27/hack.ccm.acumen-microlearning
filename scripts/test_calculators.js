#!/usr/bin/env node
/* Plain-assert tests for portal_static/calculators.js (no dependencies).
   Run: node scripts/test_calculators.js [-k substring]
   Worked examples are hand-calculated from the published formulas; every band edge is exercised. */
"use strict";
var assert = require('assert');
var path = require('path');
var C = require(path.join(__dirname, '..', 'portal_static', 'calculators.js'));

var filter = (process.argv.indexOf('-k') > -1) ? process.argv[process.argv.indexOf('-k') + 1] : '';
var passed = 0, failed = 0, tests = [];
function test(name, fn) { tests.push([name, fn]); }

function go(id, raw, units) { return C.run(C.byId(id), raw, units); }
function ok(id, raw, units) { var r = go(id, raw, units); assert.strictEqual(r.state, 'ok', id + ' state ' + r.state + ' ' + JSON.stringify(r.missing.concat(r.invalid))); return r.res; }
function near(a, b, tol, msg) { assert.ok(Math.abs(a - b) <= tol, (msg || '') + ' expected ~' + b + ' got ' + a); }

/* ---------------------------------------------------------------- registry lint */
test('registry: ids unique, every calculator complete', function () {
  var seen = {};
  C.CALCS.forEach(function (c) {
    assert.ok(!seen[c.id], 'duplicate id ' + c.id); seen[c.id] = 1;
    assert.ok(/^[a-z0-9-]+$/.test(c.id), 'bad id ' + c.id);
    assert.ok(c.title && String(c.title).length >= 3, c.id + ' missing title');
    ['blurb', 'formula'].forEach(function (f) { assert.ok(c[f] && String(c[f]).length > 5, c.id + ' missing ' + f); });
    assert.ok(Array.isArray(c.refs) && c.refs.length >= 1, c.id + ' needs refs');
    assert.strictEqual(typeof c.compute, 'function', c.id + ' compute');
    assert.strictEqual(typeof c.reviewed, 'boolean', c.id + ' reviewed flag');
    assert.ok(Array.isArray(c.groups) && c.groups.length >= 1, c.id + ' groups');
    c.groups.forEach(function (g) { assert.ok(C.GROUPS.some(function (x) { return x.id === g; }), c.id + ' unknown group ' + g); });
    var ks = {};
    c.inputs.forEach(function (i) {
      assert.ok(i.k && i.label, c.id + ' input needs k and label'); assert.ok(!ks[i.k], c.id + ' dup input ' + i.k); ks[i.k] = 1;
      var t = i.type || 'num';
      assert.ok(['num', 'sel', 'chk'].indexOf(t) > -1, c.id + ' type ' + t);
      if (t === 'num') { assert.ok(isFinite(i.min) && isFinite(i.max) && i.min < i.max, c.id + '.' + i.k + ' bounds'); if (i.alt) assert.ok(i.alt.unit && i.alt.f > 0, c.id + '.' + i.k + ' alt'); }
      if (t === 'sel') {
        assert.ok(i.options && i.options.length >= 2, c.id + '.' + i.k + ' options');
        var vs = {}; i.options.forEach(function (o) { assert.ok(o.l, 'option label'); assert.ok(!vs[String(o.v)], c.id + ' dup option ' + o.v); vs[String(o.v)] = 1; });
        if (i.def !== undefined) assert.ok(vs[String(i.def)], c.id + '.' + i.k + ' def not an option');
        if (i.ui === 'seg') assert.ok(i.options.length <= 3, c.id + '.' + i.k + ' seg with >3 options');
      }
      if (t === 'chk') assert.ok(i.pts > 0, c.id + '.' + i.k + ' check needs pts');
    });
  });
});
test('registry: group ids unique and every group has a calculator', function () {
  var seen = {};
  C.GROUPS.forEach(function (g) {
    assert.ok(!seen[g.id], 'dup group ' + g.id); seen[g.id] = 1; assert.ok(g.label && g.sys, 'group label/sys');
    assert.ok(C.CALCS.some(function (c) { return c.groups.indexOf(g.id) > -1; }), 'empty group ' + g.id);
  });
});
test('registry: every calculator is reviewed:false until signed off by the owner', function () {
  C.CALCS.forEach(function (c) { assert.strictEqual(c.reviewed, false, c.id + ' marked reviewed; only the owner may flip this'); });
});

/* ---------------------------------------------------------------- engine */
test('engine: missing, invalid, range, comma decimal', function () {
  var r = go('pf-ratio', { pao2: '80' }); assert.strictEqual(r.state, 'missing'); assert.deepStrictEqual(r.missing, ['FiO2']);
  r = go('pf-ratio', { pao2: 'abc', fio2: '40' }); assert.strictEqual(r.state, 'invalid');
  r = go('pf-ratio', { pao2: '5', fio2: '40' }); assert.strictEqual(r.state, 'invalid'); assert.ok(/between 20 and 700 mmHg/.test(r.invalid[0]), r.invalid[0]);
  r = go('pf-ratio', { pao2: '80', fio2: '10' }); assert.strictEqual(r.state, 'invalid');
  assert.strictEqual(ok('pf-ratio', { pao2: '80,5', fio2: '40' }).primary.value, '201');
});
test('engine: alternate-unit range message is in the displayed unit', function () {
  var r = go('pf-ratio', { pao2: '1', fio2: '40' }, { pao2: 1 }); assert.strictEqual(r.state, 'invalid'); assert.ok(/kPa/.test(r.invalid[0]), r.invalid[0]);
});
test('engine: floating point cannot flip a band edge (35 g/L must equal 3.5 g/dL)', function () {
  var base = { bili: '1', inr: '1', asc: '1', enc: '1' };
  var a = ok('child-pugh', Object.assign({ alb: '3.5' }, base)), b = ok('child-pugh', Object.assign({ alb: '35' }, base), { alb: 1 });
  assert.strictEqual(a.primary.value, b.primary.value);
});

/* ---------------------------------------------------------------- PaO2/FiO2 */
test('pf-ratio: worked examples and Berlin edges', function () {
  assert.strictEqual(ok('pf-ratio', { pao2: '95', fio2: '21' }).primary.value, '452');
  assert.strictEqual(ok('pf-ratio', { pao2: '95', fio2: '21' }).band.tone, 'ok');
  var r = ok('pf-ratio', { pao2: '90', fio2: '30' }); assert.strictEqual(r.primary.value, '300'); assert.ok(/Mild/.test(r.band.text));
  r = ok('pf-ratio', { pao2: '90.3', fio2: '30' }); assert.ok(/Above 300/.test(r.band.text));
  r = ok('pf-ratio', { pao2: '80', fio2: '40' }); assert.strictEqual(r.primary.value, '200'); assert.ok(/Moderate/.test(r.band.text));
  r = ok('pf-ratio', { pao2: '60', fio2: '60' }); assert.strictEqual(r.primary.value, '100'); assert.ok(/Severe/.test(r.band.text));
  r = ok('pf-ratio', { pao2: '60.6', fio2: '60' }); assert.ok(/Moderate/.test(r.band.text));
  r = ok('pf-ratio', { pao2: '50', fio2: '100' }); assert.strictEqual(r.band.tone, 'bad');
});
test('pf-ratio: kPa round trip', function () {
  var r = ok('pf-ratio', { pao2: '10.6667', fio2: '40' }, { pao2: 1 }); near(+r.primary.value, 200, 1);
  assert.ok(/kPa/.test(r.lines[0]));
});

/* ---------------------------------------------------------------- anion gap */
test('anion-gap: worked examples and bands', function () {
  var r = ok('anion-gap', { na: '140', cl: '104', hco3: '24' }); assert.strictEqual(r.primary.value, '12.0'); assert.strictEqual(r.band.tone, 'ok');
  r = ok('anion-gap', { na: '140', cl: '100', hco3: '10' }); assert.strictEqual(r.primary.value, '30.0'); assert.strictEqual(r.band.tone, 'warn');
  r = ok('anion-gap', { na: '135', cl: '105', hco3: '24' }); assert.strictEqual(r.primary.value, '6.0'); assert.strictEqual(r.band.tone, 'neu');
  r = ok('anion-gap', { na: '140', cl: '102', hco3: '30' }); assert.strictEqual(r.primary.value, '8.0'); assert.strictEqual(r.band.tone, 'ok');
  r = ok('anion-gap', { na: '140', cl: '100', hco3: '10', alb: '2.0' }); assert.strictEqual(r.primary.value, '35.0'); assert.ok(/corrected/i.test(r.primary.label));
});
test('anion-gap: albumin in g/L equals g/dL; normal albumin adds nothing', function () {
  var a = ok('anion-gap', { na: '140', cl: '100', hco3: '10', alb: '20' }, { alb: 1 }); assert.strictEqual(a.primary.value, '35.0');
  var b = ok('anion-gap', { na: '140', cl: '100', hco3: '10', alb: '4' }); assert.strictEqual(b.primary.value, '30.0');
});
test('anion-gap: correction is judged on the corrected value', function () {
  // observed 10 (normal) but albumin 1.5 g/dL -> corrected 16.25 -> raised
  var r = ok('anion-gap', { na: '140', cl: '106', hco3: '24', alb: '1.5' }); assert.strictEqual(r.primary.value, '16.3'); assert.strictEqual(r.band.tone, 'warn');
});

/* ---------------------------------------------------------------- corrected sodium */
test('corrected-na: worked examples', function () {
  var r = ok('corrected-na', { na: '125', glu: '600', fac: '1.6' }); assert.strictEqual(r.primary.value, '133.0'); assert.strictEqual(r.band.tone, 'warn');
  r = ok('corrected-na', { na: '125', glu: '600', fac: '2.4' }); assert.strictEqual(r.primary.value, '137.0'); assert.strictEqual(r.band.tone, 'ok');
  r = ok('corrected-na', { na: '140', glu: '100', fac: '1.6' }); assert.strictEqual(r.primary.value, '140.0');
  r = ok('corrected-na', { na: '140', glu: '90', fac: '1.6' }); assert.strictEqual(r.primary.value, '140.0'); assert.ok(r.warnings.length === 1);
  r = ok('corrected-na', { na: '135', glu: '100', fac: '1.6' }); assert.strictEqual(r.band.tone, 'ok');
  r = ok('corrected-na', { na: '145', glu: '100', fac: '1.6' }); assert.strictEqual(r.band.tone, 'ok');
  r = ok('corrected-na', { na: '146', glu: '100', fac: '1.6' }); assert.strictEqual(r.band.tone, 'warn');
  r = ok('corrected-na', { na: '134', glu: '100', fac: '1.6' }); assert.strictEqual(r.band.tone, 'warn');
});
test('corrected-na: glucose above 400 with 1.6 warns; mmol/L matches mg/dL', function () {
  var r = ok('corrected-na', { na: '120', glu: '500', fac: '1.6' }); assert.ok(r.warnings.length === 1);
  assert.strictEqual(ok('corrected-na', { na: '120', glu: '500', fac: '2.4' }).warnings.length, 0);
  var a = ok('corrected-na', { na: '125', glu: '600', fac: '1.6' }), b = ok('corrected-na', { na: '125', glu: String(600 / 18.016), fac: '1.6' }, { glu: 1 });
  assert.strictEqual(a.primary.value, b.primary.value);
});
test('corrected-na: factor is required', function () { assert.strictEqual(go('corrected-na', { na: '125', glu: '600' }).state, 'missing'); });

/* ---------------------------------------------------------------- Cockcroft-Gault */
test('cockcroft-gault: worked examples (70 y, 70 kg, Cr 1.2: 4900/86.4 = 56.7)', function () {
  assert.strictEqual(ok('cockcroft-gault', { age: '70', sex: 'm', wt: '70', cr: '1.2' }).primary.value, '57');
  assert.strictEqual(ok('cockcroft-gault', { age: '70', sex: 'f', wt: '70', cr: '1.2' }).primary.value, '48');   // 56.71 * 0.85 = 48.2
  assert.strictEqual(ok('cockcroft-gault', { age: '40', sex: 'm', wt: '80', cr: '1.0' }).primary.value, '111');   // 100*80/72 = 111.1
});
test('cockcroft-gault: lb and umol/L inputs match kg and mg/dL', function () {
  var a = ok('cockcroft-gault', { age: '70', sex: 'm', wt: '70', cr: '1.2' });
  var b = ok('cockcroft-gault', { age: '70', sex: 'm', wt: '154.32', cr: '106.08' }, { wt: 1, cr: 1 });
  near(+a.primary.value, +b.primary.value, 1);
});
test('cockcroft-gault: low creatinine warns; sex required; age bounds', function () {
  assert.strictEqual(ok('cockcroft-gault', { age: '30', sex: 'm', wt: '60', cr: '0.5' }).warnings.length, 1);
  assert.strictEqual(ok('cockcroft-gault', { age: '30', sex: 'm', wt: '60', cr: '0.8' }).warnings.length, 0);
  assert.strictEqual(go('cockcroft-gault', { age: '30', wt: '60', cr: '1' }).state, 'missing');
  assert.strictEqual(go('cockcroft-gault', { age: '15', sex: 'm', wt: '60', cr: '1' }).state, 'invalid');
});

/* ---------------------------------------------------------------- GCS */
test('gcs: totals and severity edges', function () {
  var r = ok('gcs', { e: '4', vb: '5', m: '6' }); assert.strictEqual(r.primary.value, '15'); assert.strictEqual(r.band.tone, 'ok');
  r = ok('gcs', { e: '4', vb: '4', m: '5' }); assert.strictEqual(r.primary.value, '13'); assert.strictEqual(r.band.tone, 'ok');
  r = ok('gcs', { e: '3', vb: '4', m: '5' }); assert.strictEqual(r.primary.value, '12'); assert.strictEqual(r.band.tone, 'warn');
  r = ok('gcs', { e: '3', vb: '3', m: '3' }); assert.strictEqual(r.primary.value, '9'); assert.strictEqual(r.band.tone, 'warn');
  r = ok('gcs', { e: '2', vb: '2', m: '4' }); assert.strictEqual(r.primary.value, '8'); assert.strictEqual(r.band.tone, 'bad');
  r = ok('gcs', { e: '1', vb: '1', m: '1' }); assert.strictEqual(r.primary.value, '3'); assert.strictEqual(r.band.tone, 'bad');
});
test('gcs: verbal not testable gives components, never a total', function () {
  var r = ok('gcs', { e: '3', vb: 'T', m: '5' }); assert.strictEqual(r.primary.value, 'E3 VT M5'); assert.strictEqual(r.band.tone, 'neu'); assert.ok(/8 of a possible 10/.test(r.lines[0]));
});
test('gcs: all three components required', function () { assert.deepStrictEqual(go('gcs', { e: '4', vb: '5' }).missing, ['Motor response']); });

/* ---------------------------------------------------------------- BISAP */
test('bisap: counts and bands', function () {
  var none = ok('bisap', {}); assert.strictEqual(none.primary.value, '0'); assert.strictEqual(none.band.tone, 'ok'); assert.ok(/under 1%/.test(none.band.text));
  assert.strictEqual(ok('bisap', { bun: true, age: true }).primary.value, '2');
  assert.strictEqual(ok('bisap', { bun: true, age: true }).band.tone, 'ok');
  var three = ok('bisap', { bun: true, age: true, sirs: true }); assert.strictEqual(three.primary.value, '3'); assert.strictEqual(three.band.tone, 'warn');
  assert.strictEqual(ok('bisap', { bun: true, age: true, sirs: true, mental: true }).band.tone, 'warn');
  var five = ok('bisap', { bun: true, age: true, sirs: true, mental: true, effusion: true }); assert.strictEqual(five.primary.value, '5'); assert.strictEqual(five.band.tone, 'bad'); assert.ok(/over 20%/.test(five.band.text));
});

/* ---------------------------------------------------------------- Child-Pugh */
test('child-pugh: worked examples', function () {
  var r = ok('child-pugh', { bili: '1.5', alb: '4.0', inr: '1.2', asc: '1', enc: '1' }); assert.strictEqual(r.primary.value, '5 (class A)'); assert.strictEqual(r.band.tone, 'ok');
  r = ok('child-pugh', { bili: '2.5', alb: '3.2', inr: '1.5', asc: '1', enc: '2' }); assert.strictEqual(r.primary.value, '8 (class B)'); assert.strictEqual(r.band.tone, 'warn');
  r = ok('child-pugh', { bili: '2.5', alb: '3.0', inr: '1.9', asc: '2', enc: '2' }); assert.strictEqual(r.primary.value, '10 (class C)'); assert.strictEqual(r.band.tone, 'bad');
  r = ok('child-pugh', { bili: '3.5', alb: '2.5', inr: '2.5', asc: '3', enc: '3' }); assert.strictEqual(r.primary.value, '15 (class C)');
});
test('child-pugh: every lab band edge', function () {
  function pts(over) { var raw = Object.assign({ bili: '1', alb: '4', inr: '1', asc: '1', enc: '1' }, over); return parseInt(ok('child-pugh', raw).primary.value, 10) - 4; }
  assert.strictEqual(pts({ bili: '1.99' }), 1); assert.strictEqual(pts({ bili: '2' }), 2); assert.strictEqual(pts({ bili: '3' }), 2); assert.strictEqual(pts({ bili: '3.01' }), 3);
  assert.strictEqual(pts({ alb: '3.51' }), 1); assert.strictEqual(pts({ alb: '3.5' }), 2); assert.strictEqual(pts({ alb: '2.8' }), 2); assert.strictEqual(pts({ alb: '2.79' }), 3);
  assert.strictEqual(pts({ inr: '1.69' }), 1); assert.strictEqual(pts({ inr: '1.7' }), 2); assert.strictEqual(pts({ inr: '2.3' }), 2); assert.strictEqual(pts({ inr: '2.31' }), 3);
});
test('child-pugh: class edges 6/7 and 9/10', function () {
  function cls(raw) { return ok('child-pugh', raw).primary.value; }
  assert.strictEqual(cls({ bili: '1', alb: '4', inr: '1', asc: '2', enc: '1' }), '6 (class A)');
  assert.strictEqual(cls({ bili: '1', alb: '4', inr: '1', asc: '2', enc: '2' }), '7 (class B)');
  assert.strictEqual(cls({ bili: '2.5', alb: '3', inr: '1.9', asc: '2', enc: '1' }), '9 (class B)');
  assert.strictEqual(cls({ bili: '2.5', alb: '3', inr: '1.9', asc: '2', enc: '2' }), '10 (class C)');
});
test('child-pugh: umol/L bilirubin converts (205 umol/L = 12 mg/dL = 3 points)', function () {
  var r = ok('child-pugh', { bili: '205.2', alb: '4', inr: '1', asc: '1', enc: '1' }, { bili: 1 }); assert.strictEqual(r.primary.value, '7 (class B)');
});

/* ---------------------------------------------------------------- Phase 2 */
function v(id, raw, units) { return ok(id, raw, units).primary.value; }
function tone(id, raw, units) { return ok(id, raw, units).band.tone; }
function ticks(keys) { var o = {}; keys.split(' ').filter(Boolean).forEach(function (k) { o[k] = true; }); return o; }
function mix() { return Object.assign.apply(Object, [{}].concat([].slice.call(arguments))); }
function eq(a, b, m) { assert.strictEqual(a, b, m); }

var WELL = { brain: '0', oxm: 'pf', pao2: '95', fio2: '21', support: 'none', map: '80', bili: '1', cr: '1', uo: '0', plt: '200' };
function organ(name, over, drop) {
  var raw = mix(WELL, over); (drop || []).forEach(function (k) { delete raw[k]; });
  var m = new RegExp(name + ' (\\d)', 'i').exec(ok('sofa2', raw).lines[0]); return +m[1];
}
test('sofa2: floor and ceiling', function () {
  eq(v('sofa2', WELL), '0');
  eq(v('sofa2', mix(WELL, { brain: '4', pao2: '60', fio2: '100', support: 'adv', ne: '0.5', bili: '13', rrt: true, plt: '40' })), '24');
});
test('sofa2: brain and delirium', function () {
  eq(organ('brain', { delirium: true }), 1); eq(organ('brain', { brain: '3', delirium: true }), 3); eq(organ('brain', { brain: '2' }), 2);
});
test('sofa2: PaO2/FiO2 edges and support cap', function () {
  function r(p, s) { return organ('respiratory', { pao2: p, fio2: '100', support: s || 'none' }); }
  eq(r('301'), 0); eq(r('300'), 1); eq(r('226'), 1); eq(r('225'), 2); eq(r('151', 'adv'), 2); eq(r('150', 'adv'), 3); eq(r('150'), 2); eq(r('76', 'adv'), 3); eq(r('75', 'adv'), 4); eq(r('60'), 2); eq(r('60', 'ceil'), 4); eq(r('400', 'ecmo'), 4);
});
test('sofa2: SpO2/FiO2 substitution', function () {
  function r(f, s) { return organ('respiratory', { oxm: 'sf', spo2: '90', fio2: f, support: s || 'none' }, ['pao2']); }
  eq(r('29'), 0); eq(r('30'), 1); eq(r('36'), 2); eq(r('45', 'adv'), 3); eq(r('45'), 2); eq(r('75', 'adv'), 4);
  eq(ok('sofa2', mix(WELL, { oxm: 'sf', spo2: '99', fio2: '50' })).warnings.length, 1);
  assert.deepStrictEqual(go('sofa2', mix(WELL, { oxm: 'sf' })).missing, ['SpO2']);
});
test('sofa2: cardiovascular', function () {
  function c(o) { return organ('cardiovascular', o); }
  eq(c({ map: '70' }), 0); eq(c({ map: '69' }), 1); eq(c({ ne: '0.2' }), 2); eq(c({ ne: '0.21' }), 3); eq(c({ ne: '0.4' }), 3); eq(c({ ne: '0.41' }), 4);
  eq(c({ ne: '0.1', other: true }), 3); eq(c({ ne: '0.3', other: true }), 4); eq(c({ other: true }), 2);
  eq(c({ dopa: '20' }), 2); eq(c({ dopa: '21' }), 3); eq(c({ dopa: '40' }), 3); eq(c({ dopa: '41' }), 4); eq(c({ mcs: true }), 4);
  eq(c({ maponly: true, map: '70' }), 0); eq(c({ maponly: true, map: '65' }), 1); eq(c({ maponly: true, map: '55' }), 2); eq(c({ maponly: true, map: '45' }), 3); eq(c({ maponly: true, map: '39' }), 4);
});
test('sofa2: liver, kidney, haemostasis edges', function () {
  [['1.2', 0], ['1.21', 1], ['3', 1], ['3.01', 2], ['6', 2], ['6.01', 3], ['12', 3], ['12.1', 4]].forEach(function (x) { eq(organ('liver', { bili: x[0] }), x[1], 'bili ' + x[0]); });
  [['1.2', 0], ['1.21', 1], ['2', 1], ['2.01', 2], ['3.5', 2], ['3.51', 3]].forEach(function (x) { eq(organ('kidney', { cr: x[0] }), x[1], 'cr ' + x[0]); });
  eq(organ('kidney', { uo: '3' }), 3); eq(organ('kidney', { rrt: true }), 4);
  [['151', 0], ['150', 1], ['101', 1], ['100', 2], ['81', 2], ['80', 3], ['51', 3], ['50', 4]].forEach(function (x) { eq(organ('haemostasis', { plt: x[0] }), x[1], 'plt ' + x[0]); });
});
test('qsofa and shock-index', function () {
  eq(v('qsofa', {}), '0'); eq(tone('qsofa', ticks('rr')), 'neu'); eq(tone('qsofa', ticks('rr sbp')), 'warn'); eq(v('qsofa', ticks('rr ment sbp')), '3');
  eq(v('shock-index', { hr: '90', sbp: '100' }), '0.90'); eq(tone('shock-index', { hr: '90', sbp: '100' }), 'ok'); eq(tone('shock-index', { hr: '91', sbp: '100' }), 'warn');
});
test('map: values, threshold, contradiction', function () {
  eq(v('map', { sbp: '120', dbp: '60' }), '80'); eq(tone('map', { sbp: '85', dbp: '55' }), 'ok'); eq(tone('map', { sbp: '84', dbp: '54' }), 'bad');
  var r = go('map', { sbp: '60', dbp: '90' }); eq(r.state, 'invalid'); assert.ok(/Diastolic/.test(r.invalid[0]));
});
test('lactate-clearance: bands', function () {
  eq(v('lactate-clearance', { a: '4', b: '3' }), '25.0'); eq(tone('lactate-clearance', { a: '4', b: '3.6' }), 'ok'); eq(tone('lactate-clearance', { a: '4', b: '3.7' }), 'warn'); eq(tone('lactate-clearance', { a: '4', b: '5' }), 'bad');
});
test('lvot-sv: stroke volume, output, index', function () {
  var r = ok('lvot-sv', { d: '2', vti: '20', hr: '80', ht: '170', wt: '70' });   // pi x 1 x 20 = 62.8; CO 5.03; BSA 1.818; CI 2.77
  eq(r.primary.value, '63'); assert.ok(r.lines.join(' ').indexOf('Cardiac output 5.0 L/min') > -1); assert.ok(r.lines.join(' ').indexOf('Cardiac index 2.8') > -1);
  eq(tone('lvot-sv', { d: '2', vti: '17.9' }), 'warn'); eq(tone('lvot-sv', { d: '2', vti: '18' }), 'ok');
});
test('stess: range and cut-off', function () {
  eq(v('stess', { loc: '0', type: 'a', hist: 'y' }), '0');
  eq(v('stess', { loc: '1', type: 'c', age: true, hist: 'n' }), '6');
  eq(tone('stess', { loc: '1', type: 'b', hist: 'y' }), 'ok'); eq(tone('stess', { loc: '1', type: 'b', hist: 'n' }), 'warn');
});
test('emse: sum, cut-off 64, one disease counted once', function () {
  function e(o) { return v('emse', mix({ et: 'aed', age: '1', eeg: '0' }, o)); }
  eq(e({}), '3'); eq(e({ dm: true, dmo: true }), '23'); eq(e({ liver1: true, liver3: true }), '33'); eq(e({ tumour: true, mets: true }), '63'); eq(e({ dm: true, dem: true }), '23');
  eq(e({ et: 'cva', age: '8', eeg: '40' }), '74');
  eq(tone('emse', { et: 'inf', age: '1', eeg: '0', liver3: true }), 'warn');                 // 33 + 1 + 30 = 64
  eq(tone('emse', { et: 'inf', age: '10', eeg: '0', dm: true, dem: true }), 'ok');          // 33 + 10 + 20 = 63
});
test('helps2b: points and risk', function () {
  var r = ok('helps2b', {}); eq(r.primary.value, '0'); assert.ok(/5%/.test(r.band.text)); eq(r.band.tone, 'ok');
  assert.ok(/27%/.test(ok('helps2b', ticks('birds')).band.text)); assert.ok(/50%/.test(ok('helps2b', ticks('birds lpd')).band.text));
  eq(tone('helps2b', ticks('birds lpd')), 'warn'); eq(tone('helps2b', ticks('birds lpd prior')), 'bad'); assert.ok(/73%/.test(ok('helps2b', ticks('birds lpd prior')).band.text));
  var all = ok('helps2b', ticks('birds lpd prior sporadic freq plus')); eq(all.primary.value, '7'); assert.ok(/over 95%/.test(all.band.text));
});
test('phenytoin: Sheiner-Tozer, normal and kidney failure', function () {
  eq(v('phenytoin', { level: '6', alb: '2', kid: 'n' }), '12.0'); eq(v('phenytoin', { level: '6', alb: '2', kid: 'y' }), '20.0');
  eq(tone('phenytoin', { level: '4', alb: '2', kid: 'n' }), 'warn'); eq(tone('phenytoin', { level: '11', alb: '2', kid: 'n' }), 'bad');
  eq(v('phenytoin', { level: '23.784', alb: '20', kid: 'n' }, { level: 1, alb: 1 }), '12.0');
});
test('effective-osm: tonicity bands and total', function () {
  eq(v('effective-osm', { na: '140', glu: '90' }), '285'); eq(tone('effective-osm', { na: '140', glu: '360' }), 'ok'); eq(tone('effective-osm', { na: '140', glu: '378' }), 'bad'); eq(tone('effective-osm', { na: '130', glu: '90' }), 'warn');
  assert.ok(/295/.test(ok('effective-osm', { na: '140', glu: '90', bun: '28' }).lines[0]));
});
test('dka-severity: diagnosis', function () {
  var base = { glu: '400', bhb: '4', ph: '7.28', hco3: '16', ment: 'a' };
  eq(v('dka-severity', base), 'Mild');
  eq(v('dka-severity', mix(base, { bhb: '2.9' })), 'Criteria not met');
  eq(v('dka-severity', mix(base, { glu: '150' })), 'Criteria not met');
  eq(v('dka-severity', mix(base, { ph: '7.3', hco3: '18' })), 'Criteria not met');
  var eu = ok('dka-severity', mix(base, { glu: '150', known: true })); eq(eu.primary.value, 'Mild'); assert.ok(/euglycaemic/.test(eu.lines.join(' ')));
  eq(v('dka-severity', mix(base, { glu: '11.1' }), { glu: 1 }), 'Mild');
});
test('dka-severity: grade edges', function () {
  function g(o) { return v('dka-severity', mix({ glu: '400', bhb: '4', ph: '7.28', hco3: '16', ment: 'a' }, o)); }
  eq(g({ ph: '7.26' }), 'Mild'); eq(g({ ph: '7.25' }), 'Moderate'); eq(g({ ph: '7' }), 'Moderate'); eq(g({ ph: '6.99' }), 'Severe');
  eq(g({ hco3: '15' }), 'Mild'); eq(g({ hco3: '14.9' }), 'Moderate'); eq(g({ hco3: '10' }), 'Moderate'); eq(g({ hco3: '9.9' }), 'Severe');
  eq(g({ bhb: '6' }), 'Mild'); eq(g({ bhb: '6.1' }), 'Severe'); eq(g({ ment: 'd' }), 'Moderate'); eq(g({ ment: 's' }), 'Severe');
});
test('free-water: deficit', function () {
  eq(v('free-water', { na: '160', wt: '70', tbw: 'm' }), '6.0'); eq(v('free-water', { na: '160', wt: '70', tbw: 'f' }), '5.0'); eq(v('free-water', { na: '140', wt: '70', tbw: 'm' }), '0.0');
});
test('winters: expected range and interpretation', function () {
  eq(v('winters', { hco3: '10' }), '21 to 25');
  eq(tone('winters', { hco3: '10', co2: '25' }), 'ok'); eq(tone('winters', { hco3: '10', co2: '21' }), 'ok'); eq(tone('winters', { hco3: '10', co2: '30' }), 'bad'); eq(tone('winters', { hco3: '10', co2: '18' }), 'warn');
  eq(ok('winters', { hco3: '24' }).warnings.length, 1);
});
test('delta-ratio: bands and undefined cases', function () {
  function d(cl, h) { return ok('delta-ratio', { na: '140', cl: cl, hco3: h }); }
  eq(d('100', '10').primary.value, '1.29'); eq(d('100', '10').band.tone, 'ok');
  assert.ok(/0\.4 to 1/.test(d('108', '14').band.text)); assert.ok(/Above 2/.test(d('90', '22').band.text)); assert.ok(/Below 0\.4/.test(d('114', '12').band.text));
  eq(d('110', '22').primary.value, 'Not applicable'); assert.ok(/alkalosis/.test(d('94', '26').band.text));
});
test('osmolar-gap', function () {
  var b = { na: '140', glu: '90', bun: '14' };
  eq(v('osmolar-gap', mix(b, { osm: '320' })), '30.0'); eq(tone('osmolar-gap', mix(b, { osm: '320' })), 'bad'); eq(tone('osmolar-gap', mix(b, { osm: '300' })), 'neu'); eq(v('osmolar-gap', mix(b, { osm: '320', etoh: '92' })), '10.0');
});
test('aa-gradient: room air and age limit', function () {
  var b = { fio2: '21', pao2: '90', co2: '40' };   // 0.21 x 713 - 50 = 99.73, gradient 9.7
  eq(v('aa-gradient', b), '10'); eq(tone('aa-gradient', mix(b, { age: '40' })), 'ok'); eq(tone('aa-gradient', mix(b, { age: '20' })), 'warn');
  eq(ok('aa-gradient', mix(b, { fio2: '40', age: '40' })).warnings.length, 1);
});
test('pbw-vt: ARDSNet weight and current volume', function () {
  eq(v('pbw-vt', { ht: '175', sex: 'm' }), '423'); eq(v('pbw-vt', { ht: '160', sex: 'f' }), '314');
  eq(tone('pbw-vt', { ht: '175', sex: 'm', cur: '400' }), 'ok'); eq(tone('pbw-vt', { ht: '175', sex: 'm', cur: '500' }), 'warn'); eq(tone('pbw-vt', { ht: '175', sex: 'm', cur: '600' }), 'bad');
});
test('driving-pressure: threshold, compliance, contradiction', function () {
  var r = ok('driving-pressure', { pplat: '25', peep: '10', vt: '420' }); eq(r.primary.value, '15'); eq(r.band.tone, 'warn'); assert.ok(/28 mL\/cmH2O/.test(r.lines[0]));
  eq(tone('driving-pressure', { pplat: '24', peep: '10' }), 'ok'); eq(ok('driving-pressure', { pplat: '32', peep: '12' }).warnings.length, 1);
  eq(go('driving-pressure', { pplat: '10', peep: '12' }).state, 'invalid');
});
test('rox: index and time-specific cut-offs', function () {
  eq(v('rox', { spo2: '92', fio2: '50', rr: '30' }), '6.13'); eq(tone('rox', { spo2: '97.6', fio2: '100', rr: '20' }), 'ok');
  var r = { spo2: '90', fio2: '100', rr: '30' };
  eq(tone('rox', r), 'warn'); eq(tone('rox', mix(r, { hr: '2' })), 'warn'); eq(tone('rox', mix(r, { hr: '6' })), 'bad'); eq(tone('rox', mix(r, { hr: '12' })), 'bad');
});
var NIH = 'i1a i1b i1c i2 i3 i4 i5a i5b i6a i6b i7 i8 i9 i10 i11'.split(' ');
function nih(o) { var raw = {}; NIH.forEach(function (k) { raw[k] = '0'; }); return ok('nihss', mix(raw, o)); }
test('nihss: maximum 42, untestable, severity edges', function () {
  eq(nih({}).primary.value, '0');
  eq(nih({ i1a: '3', i1b: '2', i1c: '2', i2: '2', i3: '3', i4: '3', i5a: '4', i5b: '4', i6a: '4', i6b: '4', i7: '2', i8: '2', i9: '3', i10: '2', i11: '2' }).primary.value, '42');
  var u = nih({ i5a: 'un', i6a: '4' }); eq(u.primary.value, '4'); assert.ok(/Untestable.*5a/.test(u.lines[1]));
  eq(nih({ i5a: '4' }).band.tone, 'ok'); eq(nih({ i5a: '4', i4: '1' }).band.tone, 'warn');
  eq(nih({ i5a: '4', i6a: '4', i5b: '4', i4: '3' }).band.tone, 'warn');              // 15
  eq(nih({ i5a: '4', i6a: '4', i5b: '4', i6b: '4' }).band.tone, 'bad');              // 16
  eq(go('nihss', {}).missing.length, 15);
});
test('aspects: subtracts one per region', function () {
  eq(v('aspects', {}), '10'); eq(tone('aspects', ticks('m1 m2')), 'ok'); eq(tone('aspects', ticks('m1 m2 c')), 'warn'); eq(tone('aspects', ticks('m1 m2 c l i')), 'bad');
  eq(v('aspects', ticks('c l ic i m1 m2 m3 m4 m5 m6')), '0');
});
test('mrs, hunt-hess, wfns', function () {
  eq(tone('mrs', { g: '2' }), 'ok'); eq(tone('mrs', { g: '3' }), 'warn'); eq(tone('mrs', { g: '4' }), 'bad'); eq(v('mrs', { g: '0' }), '0');
  eq(v('hunt-hess', { g: '1' }), 'Grade I'); eq(v('hunt-hess', { g: '3', sys: true }), 'Grade IV'); eq(v('hunt-hess', { g: '5', sys: true }), 'Grade V');
  function w(g, m) { return v('wfns', { gcs: g, md: m || 'n' }); }
  eq(w('15'), 'Grade I'); eq(w('14'), 'Grade II'); eq(w('13', 'y'), 'Grade III'); eq(w('12'), 'Grade IV'); eq(w('7'), 'Grade IV'); eq(w('6'), 'Grade V'); eq(w('15', 'y'), 'Not defined');
  eq(go('wfns', { gcs: '8.5', md: 'n' }).state, 'invalid');
});
test('modified-fisher: all grades', function () {
  function f(s, i) { return v('modified-fisher', { sah: s, ivh: i }); }
  eq(f('0'), 'Grade 0'); eq(f('thin'), 'Grade 1'); eq(f('thin', true), 'Grade 2'); eq(f('thick'), 'Grade 3'); eq(f('thick', true), 'Grade 4'); eq(f('0', true), 'Grade 2');
});
test('ich-score: components and derivation mortality', function () {
  var r = ok('ich-score', { gcs: 'a', vol: '10' }); eq(r.primary.value, '0'); assert.ok(/0%/.test(r.band.text));
  eq(v('ich-score', { gcs: 'b', vol: '29.9' }), '1'); eq(v('ich-score', { gcs: 'b', vol: '30' }), '2');
  eq(v('ich-score', { gcs: 'c', vol: '30', ivh: true, infra: true, age: true }), '6');
  assert.ok(/72%/.test(ok('ich-score', { gcs: 'c', vol: '30' }).band.text));
});
test('corrected-ca', function () {
  eq(v('corrected-ca', { ca: '7.5', alb: '2' }), '9.1'); eq(tone('corrected-ca', { ca: '8.5', alb: '4' }), 'ok'); eq(tone('corrected-ca', { ca: '8.4', alb: '4' }), 'warn'); eq(tone('corrected-ca', { ca: '10.6', alb: '4' }), 'warn');
  eq(v('corrected-ca', { ca: '2', alb: '40' }, { ca: 1, alb: 1 }), '8.0');
});
test('na-limit: cumulative ceilings', function () {
  function r(now, h, risk) { return ok('na-limit', { start: '110', now: now, hrs: h, risk: risk || 'std' }); }
  eq(r('117', '20').band.tone, 'ok'); eq(r('118', '20').band.tone, 'warn'); eq(r('120', '24').band.tone, 'warn'); eq(r('121', '24').band.tone, 'bad'); eq(r('119', '20', 'high').band.tone, 'bad');
  assert.ok(/10 mmol\/L/.test(r('115', '24').lines[0])); assert.ok(/18 mmol\/L/.test(r('115', '24.5').lines[0])); assert.ok(/26 mmol\/L/.test(r('115', '49').lines[0])); assert.ok(/ceiling sodium of 118/.test(r('115', '6', 'high').lines[0]));
});
test('fena', function () {
  eq(v('fena', { una: '10', pna: '140', ucr: '100', pcr: '2' }), '0.14'); eq(tone('fena', { una: '10', pna: '140', ucr: '100', pcr: '2' }), 'neu'); eq(v('fena', { una: '60', pna: '130', ucr: '50', pcr: '4' }), '3.69'); eq(tone('fena', { una: '60', pna: '130', ucr: '50', pcr: '4' }), 'warn');
});
test('kdigo: creatinine, urine and replacement therapy', function () {
  function k(b, c, w, o) { return v('kdigo', mix({ base: b, cur: c, win: w || '7d', uo: '0' }, o || {})); }
  eq(k('1', '1.49'), 'Criteria not met'); eq(k('1', '1.5'), 'Stage 1'); eq(k('1', '2'), 'Stage 2'); eq(k('1', '3'), 'Stage 3'); eq(k('3.7', '4', '48h'), 'Stage 3');
  eq(k('1', '1.3', '48h'), 'Stage 1'); eq(k('1', '1.3', '7d'), 'Criteria not met'); eq(k('0.9', '1.2', '48h'), 'Stage 1');
  eq(k('1', '1', '7d', { uo: '2' }), 'Stage 2'); eq(k('1', '1', '7d', { rrt: true }), 'Stage 3'); eq(k('1', '2', 'old'), 'Criteria not met');
});
test('body-weight: Devine and adjusted', function () {
  eq(v('body-weight', { ht: '177.8', sex: 'm' }), '73.0'); eq(v('body-weight', { ht: '64', sex: 'f' }, { ht: 1 }), '54.7');
  assert.ok(/83\.8 kg/.test(ok('body-weight', { ht: '177.8', sex: 'm', wt: '100' }).lines[0])); assert.ok(/not used/.test(ok('body-weight', { ht: '177.8', sex: 'm', wt: '70' }).lines[0]));
  eq(ok('body-weight', { ht: '150', sex: 'f' }).warnings.length, 1);
});
test('meld: reproduces the worked cases in Kim 2021, Table 4', function () {
  // [sex, bili, Na, INR, creatinine, albumin, MELD, MELD-Na, MELD 3.0]
  [['m', 2.5, 131, 1.0, 1.2, 3.8, 12, 18, 16], ['f', 2.5, 131, 1.0, 1.2, 3.8, 12, 18, 17], ['m', 6, 131, 1.5, 1.5, 3.5, 22, 26, 25], ['m', 6, 131, 1.5, 1.5, 2.2, 22, 26, 26],
   ['f', 6, 131, 1.5, 1.5, 2.2, 22, 26, 27], ['m', 12, 128, 2.2, 1.8, 2.0, 30, 33, 34], ['m', 12, 128, 2.2, 2.8, 2.0, 35, 36, 38], ['f', 12, 128, 2.2, 2.8, 2.0, 35, 36, 39]].forEach(function (c) {
    var r = ok('meld', { sex: c[0], bili: String(c[1]), na: String(c[2]), inr: String(c[3]), cr: String(c[4]), alb: String(c[5]) });
    eq(r.primary.value, String(c[8]), 'MELD 3.0 ' + c.join(',')); eq(r.lines[0], 'MELD-Na ' + c[7] + ', MELD ' + c[6], c.join(','));
  });
});
test('meld: floors and dialysis caps', function () {
  var low = { sex: 'm', bili: '0.3', na: '150', inr: '0.9', cr: '0.4', alb: '4.5' }; eq(v('meld', low), '6'); eq(ok('meld', low).lines[0], 'MELD-Na 6, MELD 6');
  var hd = mix(low, { hd: true }); eq(v('meld', hd), v('meld', mix(low, { cr: '3' }))); eq(v('meld', mix(low, { cr: '9' })), v('meld', mix(low, { cr: '3' })));
});
test('saag and maddrey', function () {
  eq(v('saag', { s: '3', a: '1.5' }), '1.5'); eq(tone('saag', { s: '3', a: '2' }), 'neu'); eq(tone('saag', { s: '2.6', a: '1.5' }), 'warn');
  eq(v('maddrey', { pt: '20', ctl: '12', bili: '5' }), '41.8'); eq(tone('maddrey', { pt: '17', ctl: '12', bili: '9' }), 'bad'); eq(tone('maddrey', { pt: '17', ctl: '12', bili: '8.9' }), 'ok');
});
test('kings: paracetamol and other causes', function () {
  function k(c, t) { return v('kings', mix({ cause: c }, ticks(t || ''))); }
  eq(k('p'), 'Not met'); eq(k('p', 'ph'), 'Met'); eq(k('p', 'pinr pcr'), 'Not met'); eq(k('p', 'pinr pcr phe'), 'Met');
  eq(k('n', 'ninr'), 'Met'); eq(k('n', 'nage net'), 'Not met'); eq(k('n', 'nage net nbil'), 'Met');
  eq(k('p', 'ninr nage net nbil'), 'Not met', 'hidden items must not count'); eq(k('n', 'ph'), 'Not met');
  eq(go('kings', {}).state, 'missing');
});
test('ranson: both sets, hidden items ignored', function () {
  function r(t, k) { return ok('ranson', mix({ type: t }, ticks(k))); }
  eq(r('ng', 'ng_a1 ng_a2').band.tone, 'ok'); eq(r('ng', 'ng_a1 ng_a2 ng_h3').band.tone, 'bad'); eq(r('ng', 'ng_a1 gs_a1 gs_a2').primary.value, '1');
  eq(r('ng', 'ng_a1 ng_a2 ng_a3 ng_a4 ng_a5 ng_h1 ng_h2 ng_h3 ng_h4 ng_h5 ng_h6').primary.value, '11');
  var g = r('gs', 'gs_a1 gs_a2 gs_a3 gs_a4 gs_a5 gs_h1 gs_h2 gs_h3 gs_h4 gs_h5'); eq(g.primary.value, '10'); eq(g.primary.unit, '/ 10'); eq(g.lines[0], 'At admission 5, by 48 hours 5');
});
test('atlanta', function () {
  eq(v('atlanta', { of: 'none' }), 'Mild'); eq(v('atlanta', { of: 'trans' }), 'Moderately severe'); eq(v('atlanta', { of: 'none', local: true }), 'Moderately severe'); eq(v('atlanta', { of: 'none', syst: true }), 'Moderately severe'); eq(v('atlanta', { of: 'pers' }), 'Severe');
});
test('wells-pe, wells-dvt, spesi', function () {
  eq(v('wells-pe', ticks('dvt alt')), '6'); eq(tone('wells-pe', ticks('hr immob prev')), 'warn'); eq(tone('wells-pe', ticks('alt haem')), 'ok'); assert.ok(/low/.test(ok('wells-pe', {}).lines[0])); assert.ok(/high/.test(ok('wells-pe', ticks('dvt alt ca')).lines[0]));
  eq(tone('wells-dvt', ticks('ca calf')), 'warn'); eq(v('wells-dvt', ticks('ca alt')), '-1'); eq(v('wells-dvt', ticks('alt')), '-2');
  eq(tone('spesi', {}), 'ok'); eq(tone('spesi', ticks('sat')), 'warn'); eq(v('spesi', ticks('age ca cp hr sbp sat')), '6');
});
test('chads-vasc, has-bled, curb65', function () {
  eq(tone('chads-vasc', { age: '0', sex: 'm' }), 'ok'); eq(v('chads-vasc', { age: '0', sex: 'f' }), '1'); eq(tone('chads-vasc', { age: '0', sex: 'f' }), 'ok'); eq(tone('chads-vasc', { age: '0', sex: 'm', htn: true }), 'warn');
  var c = ok('chads-vasc', { age: '2', sex: 'f', stroke: true }); eq(c.primary.value, '5'); assert.ok(/= 4/.test(c.lines[0]));
  eq(v('chads-vasc', { age: '2', sex: 'f', chf: true, htn: true, dm: true, stroke: true, vasc: true }), '9');
  eq(tone('has-bled', {}), 'ok'); eq(tone('has-bled', ticks('h e')), 'warn'); eq(tone('has-bled', ticks('h e drug')), 'bad'); eq(v('has-bled', ticks('h ren liv s b l e drug alc')), '9');
  eq(tone('curb65', ticks('a')), 'ok'); eq(tone('curb65', ticks('a u')), 'warn'); eq(tone('curb65', ticks('a u r')), 'bad'); eq(v('curb65', ticks('c u r b a')), '5');
});
test('parkland and maintenance', function () {
  var p = ok('parkland', { wt: '70', tbsa: '30' }); eq(p.primary.value, '8400'); assert.ok(/4200 mL \(525 mL\/h\)/.test(p.lines[0]));
  assert.ok(/700 mL\/h/.test(ok('parkland', { wt: '70', tbsa: '30', hrs: '2' }).lines.join(' '))); eq(ok('parkland', { wt: '70', tbsa: '10' }).warnings.length, 1);
  eq(v('maintenance', { wt: '10' }), '40'); eq(v('maintenance', { wt: '20' }), '60'); eq(v('maintenance', { wt: '25' }), '65'); eq(v('maintenance', { wt: '70' }), '110'); assert.ok(/2500 mL/.test(ok('maintenance', { wt: '70' }).lines[0]));
});
test('infusion: both directions and all dose units', function () {
  var b = { mg: '4', ml: '50', wt: '70' };                                              // 80 mcg/mL
  eq(v('infusion', mix(b, { dir: 'rate', unit: 'kgmin', dose: '0.1' })), '5.25');
  eq(v('infusion', mix(b, { dir: 'dose', unit: 'kgmin', rate: '5.25' })), '0.100');
  eq(v('infusion', { mg: '4', ml: '50', dir: 'rate', unit: 'min', dose: '10' }), '7.50');
  eq(v('infusion', { mg: '500', ml: '50', wt: '70', dir: 'rate', unit: 'mgkgh', dose: '2' }), '14.0');
  assert.deepStrictEqual(go('infusion', mix(b, { dir: 'dose', unit: 'kgmin' })).missing, ['Pump rate']);
});

/* ---------------------------------------------------------------- every calculator, many random inputs */
test('every calculator: random valid entries never crash or print NaN', function () {
  var seed = 7; function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
  C.CALCS.forEach(function (c) {
    var good = 0;
    for (var n = 0; n < 400; n++) {
      var raw = {};
      c.inputs.forEach(function (i) {
        var t = i.type || 'num';
        if (t === 'chk') raw[i.k] = rnd() < 0.4;
        else if (t === 'sel') raw[i.k] = String(i.options[Math.floor(rnd() * i.options.length)].v);
        else if (i.req !== false || rnd() < 0.5) { var x = rnd() < 0.1 ? i.min : rnd() < 0.1 ? i.max : i.min + rnd() * (i.max - i.min); raw[i.k] = String(i.step === 1 ? Math.round(x) : x); }
      });
      var r = C.run(c, raw, {});
      assert.ok(r.state === 'ok' || r.state === 'invalid', c.id + ' state ' + r.state + ' missing ' + r.missing);
      if (r.state !== 'ok') continue;
      good++;
      var out = JSON.stringify(r.res);
      assert.ok(!/NaN|Infinity|undefined/.test(out), c.id + ' ' + out + ' ' + JSON.stringify(raw));
      assert.ok(['ok', 'warn', 'bad', 'neu'].indexOf(r.res.band.tone) > -1, c.id + ' tone ' + r.res.band.tone);
      assert.ok(r.res.primary.value !== '' && r.res.primary.label, c.id + ' empty result');
    }
    assert.ok(good > 0, c.id + ' never produced a result');
  });
});
test('every calculator has a worked-example test', function () {
  var src = require('fs').readFileSync(__filename, 'utf8');
  C.CALCS.forEach(function (c) { assert.ok(src.indexOf("'" + c.id + "'") > -1, 'no test for ' + c.id); });
});

/* ---------------------------------------------------------------- runner */
tests.forEach(function (t) {
  if (filter && t[0].indexOf(filter) < 0) return;
  try { t[1](); passed++; console.log('  ok   ' + t[0]); }
  catch (e) { failed++; console.log('  FAIL ' + t[0] + '\n       ' + String(e.message).split('\n').join('\n       ')); }
});
console.log('\n' + passed + ' passed, ' + failed + ' failed');
process.exit(failed ? 1 : 0);
