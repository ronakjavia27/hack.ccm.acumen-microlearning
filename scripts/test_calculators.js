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
    ['title', 'blurb', 'formula'].forEach(function (f) { assert.ok(c[f] && String(c[f]).length > 5, c.id + ' missing ' + f); });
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

/* ---------------------------------------------------------------- runner */
tests.forEach(function (t) {
  if (filter && t[0].indexOf(filter) < 0) return;
  try { t[1](); passed++; console.log('  ok   ' + t[0]); }
  catch (e) { failed++; console.log('  FAIL ' + t[0] + '\n       ' + String(e.message).split('\n').join('\n       ')); }
});
console.log('\n' + passed + ' passed, ' + failed + ' failed');
process.exit(failed ? 1 : 0);
