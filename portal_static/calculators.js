/* hack.CCM clinical calculators: registry + engine. Static: no network, no storage, no server.
   Loaded by the portal (window.HC_CALCS) and by scripts/test_calculators.js (module.exports).
   Each calculator: id, title, groups[], blurb, inputs[], compute(v), formula, refs[], reviewed.
   Inputs: {k,label,type:'num'|'sel'|'chk', ...}
     num: unit, alt:{unit,f} (alt value * f = base value), min/max (BASE unit), step, hint, req (default true)
     sel: options:[{v,l}], def, ui:'seg' (segmented buttons, <=3 options), req (default true)
     chk: pts (documentation of the point value; compute() does the arithmetic)
   compute() receives base-unit numbers, the selected option's v, and booleans; it returns
     {primary:{label,value,unit}, band:{text,tone:'ok'|'warn'|'bad'|'neu'}, lines:[], warnings:[]}.
   reviewed:false shows an "awaiting clinician review" tag until the owner signs a calculator off. */
(function (root) {
"use strict";

function fmt(x, dp) { var m = Math.pow(10, dp || 0); return (Math.round(x * m) / m).toFixed(dp || 0); }

var GROUPS = [
  { id: 'stroke',       label: 'Stroke',                  sys: 'Neurology' },
  { id: 'tbi',          label: 'TBI & coma',              sys: 'Neurology' },
  { id: 'abg',          label: 'ABG & acid-base',         sys: 'Pulmonology' },
  { id: 'ards',         label: 'ARDS & ventilation',      sys: 'Pulmonology' },
  { id: 'electrolytes', label: 'Electrolytes',            sys: 'Nephrology' },
  { id: 'dka',          label: 'DKA / HHS',               sys: 'Endocrinology' },
  { id: 'renal',        label: 'AKI & renal dosing',      sys: 'Nephrology' },
  { id: 'pancreatitis', label: 'Acute pancreatitis',      sys: 'Gastroenterology' },
  { id: 'cld',          label: 'Chronic liver disease',   sys: 'Hepatology' }
];

var CALCS = [

/* ------------------------------------------------------------------ PaO2/FiO2 */
{ id: 'pf-ratio', title: 'PaO2/FiO2 ratio', groups: ['ards'],
  blurb: 'Oxygenation index and Berlin ARDS oxygenation category.',
  inputs: [
    { k: 'pao2', label: 'PaO2', unit: 'mmHg', alt: { unit: 'kPa', f: 7.50062 }, min: 20, max: 700, step: 'any' },
    { k: 'fio2', label: 'FiO2', unit: '%', min: 21, max: 100, step: 'any', hint: 'Room air is 21%.' }
  ],
  compute: function (v) {
    var r = v.pao2 / (v.fio2 / 100), band;
    if (r > 300)       band = { text: 'Above 300 mmHg: outside the Berlin oxygenation categories.', tone: 'ok' };
    else if (r > 200)  band = { text: 'Mild range (>200 to 300 mmHg).', tone: 'warn' };
    else if (r > 100)  band = { text: 'Moderate range (>100 to 200 mmHg).', tone: 'bad' };
    else               band = { text: 'Severe range (100 mmHg or less).', tone: 'bad' };
    return {
      primary: { label: 'PaO2/FiO2', value: fmt(r, 0), unit: 'mmHg' }, band: band,
      lines: [fmt(r / 7.50062, 1) + ' kPa',
        'Berlin categories apply only when the other ARDS criteria are met (acute onset, bilateral opacities, not fully explained by cardiac failure or fluid overload) and PEEP or CPAP is at least 5 cmH2O.'],
      warnings: []
    };
  },
  formula: 'PaO2 (mmHg) / FiO2 (as a fraction). 1 kPa = 7.50062 mmHg.<br>Berlin definition, with PEEP or CPAP of at least 5 cmH2O: mild &gt;200 to 300, moderate &gt;100 to 200, severe 100 or less mmHg.',
  refs: ['ARDS Definition Task Force. Acute respiratory distress syndrome: the Berlin Definition. JAMA 2012;307(23):2526-33. PMID 22797452.'],
  reviewed: false },

/* ------------------------------------------------------------------ Anion gap */
{ id: 'anion-gap', title: 'Anion gap (albumin-corrected)', groups: ['abg', 'dka'],
  blurb: 'Serum anion gap, with optional correction for low albumin.',
  inputs: [
    { k: 'na',  label: 'Sodium',      unit: 'mmol/L', min: 80, max: 200, step: 'any' },
    { k: 'cl',  label: 'Chloride',    unit: 'mmol/L', min: 50, max: 160, step: 'any' },
    { k: 'hco3', label: 'Bicarbonate', unit: 'mmol/L', min: 1,  max: 60,  step: 'any' },
    { k: 'alb', label: 'Albumin (optional)', unit: 'g/dL', alt: { unit: 'g/L', f: 0.1 }, min: 0.5, max: 7, step: 'any', req: false,
      hint: 'Leave empty to skip the correction.' }
  ],
  compute: function (v) {
    var ag = v.na - v.cl - v.hco3, use = ag, lines = ['Observed anion gap: ' + fmt(ag, 1) + ' mmol/L'], label = 'Anion gap';
    if (v.alb != null) {
      use = ag + 2.5 * (4.0 - v.alb); label = 'Albumin-corrected anion gap';
      lines.push('Correction: +' + fmt(2.5 * (4.0 - v.alb), 1) + ' mmol/L (2.5 per g/dL below a reference albumin of 4.0 g/dL)');
    }
    var band;
    if (use > 12)      band = { text: 'Raised (above 12 mmol/L): a high anion gap metabolic acidosis is possible if the bicarbonate is low.', tone: 'warn' };
    else if (use < 8)  band = { text: 'Low (below 8 mmol/L): check the albumin and for unmeasured cations such as paraproteins; recheck the sample.', tone: 'neu' };
    else               band = { text: 'Within the commonly quoted 8 to 12 mmol/L range.', tone: 'ok' };
    lines.push('Reference intervals depend on the analyser: check your laboratory range. Potassium is not included.');
    return { primary: { label: label, value: fmt(use, 1), unit: 'mmol/L' }, band: band, lines: lines, warnings: [] };
  },
  formula: 'Anion gap = Na - (Cl + HCO3).<br>Albumin-corrected gap = anion gap + 2.5 x (4.0 - albumin in g/dL). Figge derived 0.25 per g/L (2.5 per g/dL) against the normal albumin of the laboratory; this calculator uses 4.0 g/dL.',
  refs: ['Figge J, Jabor A, Kazda A, Fencl V. Anion gap and hypoalbuminemia. Crit Care Med 1998;26(11):1807-10. PMID 9824071, doi:10.1097/00003246-199811000-00019.'],
  reviewed: false },

/* ------------------------------------------------------------------ Corrected sodium */
{ id: 'corrected-na', title: 'Sodium corrected for glucose', groups: ['electrolytes', 'dka'],
  blurb: 'Serum sodium adjusted for hyperglycaemia.',
  inputs: [
    { k: 'na',  label: 'Measured sodium', unit: 'mmol/L', min: 90, max: 190, step: 'any' },
    { k: 'glu', label: 'Glucose', unit: 'mg/dL', alt: { unit: 'mmol/L', f: 18.016 }, min: 20, max: 2000, step: 'any' },
    { k: 'fac', label: 'Correction factor (mmol/L Na per 100 mg/dL glucose)', type: 'sel', ui: 'seg', def: '1.6',
      options: [{ v: 1.6, l: '1.6 (Katz)' }, { v: 2.4, l: '2.4 (Hillier)' }] }
  ],
  compute: function (v) {
    var add = v.glu > 100 ? v.fac * (v.glu - 100) / 100 : 0, c = v.na + add, w = [], band;
    if (v.glu <= 100) w.push('Glucose is 100 mg/dL (5.6 mmol/L) or lower: no correction applied.');
    if (v.glu > 400 && v.fac === 1.6) w.push('Above 400 mg/dL (22 mmol/L) the 1.6 factor may under-correct; in Hillier\'s study a larger factor fitted better in that range.');
    if (c < 135)       band = { text: 'Below 135 mmol/L after correction: hyponatraemia persists once the glucose effect is removed.', tone: 'warn' };
    else if (c <= 145) band = { text: 'Within 135 to 145 mmol/L after correction.', tone: 'ok' };
    else               band = { text: 'Above 145 mmol/L after correction.', tone: 'warn' };
    return {
      primary: { label: 'Corrected sodium', value: fmt(c, 1), unit: 'mmol/L' }, band: band,
      lines: ['Measured ' + fmt(v.na, 1) + ' + correction ' + fmt(add, 1) + ' mmol/L', 'Glucose ' + fmt(v.glu, 0) + ' mg/dL = ' + fmt(v.glu / 18.016, 1) + ' mmol/L'],
      warnings: w
    };
  },
  formula: 'Corrected Na = measured Na + factor x (glucose - 100) / 100, glucose in mg/dL; applied only when glucose is above 100 mg/dL. Glucose mg/dL = mmol/L x 18.016.<br>Factor 1.6 is the classic estimate; 2.4 was the better overall fit in a controlled study.',
  refs: ['Katz MA. Hyperglycemia-induced hyponatremia: calculation of expected serum sodium depression. N Engl J Med 1973;289(16):843-4. PMID 4763428.',
         'Hillier TA, Abbott RD, Barrett EJ. Hyponatremia: evaluating the correction factor for hyperglycemia. Am J Med 1999;106(4):399-403. PMID 10225241, doi:10.1016/s0002-9343(99)00055-8.'],
  reviewed: false },

/* ------------------------------------------------------------------ Cockcroft-Gault */
{ id: 'cockcroft-gault', title: 'Creatinine clearance (Cockcroft-Gault)', groups: ['renal'],
  blurb: 'Estimated creatinine clearance for drug dosing.',
  inputs: [
    { k: 'age', label: 'Age', unit: 'years', min: 18, max: 120, step: 1 },
    { k: 'sex', label: 'Sex', type: 'sel', ui: 'seg', options: [{ v: 'm', l: 'Male' }, { v: 'f', l: 'Female' }] },
    { k: 'wt',  label: 'Weight', unit: 'kg', alt: { unit: 'lb', f: 0.45359237 }, min: 20, max: 400, step: 'any',
      hint: 'Actual weight as entered. In obesity or oedema, local protocols often use ideal or adjusted weight.' },
    { k: 'cr',  label: 'Serum creatinine', unit: 'mg/dL', alt: { unit: 'umol/L', f: 1 / 88.4 }, min: 0.1, max: 20, step: 'any' }
  ],
  compute: function (v) {
    var c = (140 - v.age) * v.wt / (72 * v.cr) * (v.sex === 'f' ? 0.85 : 1), w = [];
    if (v.cr < 0.6) w.push('Very low creatinine (for example low muscle mass) can overestimate clearance.');
    return {
      primary: { label: 'Creatinine clearance', value: fmt(c, 0), unit: 'mL/min' },
      band: { text: 'Dose-adjustment thresholds are drug-specific: use the product information.', tone: 'neu' },
      lines: ['Assumes a steady-state creatinine: unreliable in rapidly changing kidney function (AKI), and it is not an eGFR.'],
      warnings: w
    };
  },
  formula: 'CrCl (mL/min) = (140 - age) x weight (kg) / (72 x serum creatinine in mg/dL); multiply by 0.85 for women. Creatinine mg/dL = umol/L / 88.4.',
  refs: ['Cockcroft DW, Gault MH. Prediction of creatinine clearance from serum creatinine. Nephron 1976;16(1):31-41. PMID 1244564.'],
  reviewed: false },

/* ------------------------------------------------------------------ Glasgow Coma Scale */
{ id: 'gcs', title: 'Glasgow Coma Scale', groups: ['stroke', 'tbi'],
  blurb: 'Eye, verbal and motor responses, total 3 to 15.',
  inputs: [
    { k: 'e', label: 'Eye opening', type: 'sel', options: [
        { v: 4, l: '4 - Spontaneous' }, { v: 3, l: '3 - To sound' }, { v: 2, l: '2 - To pressure' }, { v: 1, l: '1 - None' }] },
    { k: 'vb', label: 'Verbal response', type: 'sel', options: [
        { v: 5, l: '5 - Orientated' }, { v: 4, l: '4 - Confused' }, { v: 3, l: '3 - Words' }, { v: 2, l: '2 - Sounds' }, { v: 1, l: '1 - None' },
        { v: 'T', l: 'T - Not testable (intubated, aphasic)' }] },
    { k: 'm', label: 'Motor response', type: 'sel', options: [
        { v: 6, l: '6 - Obeys commands' }, { v: 5, l: '5 - Localises pain' }, { v: 4, l: '4 - Normal flexion (withdrawal)' },
        { v: 3, l: '3 - Abnormal flexion' }, { v: 2, l: '2 - Extension' }, { v: 1, l: '1 - None' }] }
  ],
  compute: function (v) {
    if (v.vb === 'T') {
      return {
        primary: { label: 'Components', value: 'E' + v.e + ' VT M' + v.m, unit: '' },
        band: { text: 'Verbal not testable: a total is not calculated. Report the components.', tone: 'neu' },
        lines: ['Eye + motor = ' + (v.e + v.m) + ' of a possible 10.'], warnings: []
      };
    }
    var t = v.e + v.vb + v.m, band;
    if (t <= 8)       band = { text: 'Severe (3 to 8).', tone: 'bad' };
    else if (t <= 12) band = { text: 'Moderate (9 to 12).', tone: 'warn' };
    else              band = { text: 'Mild (13 to 15).', tone: 'ok' };
    return {
      primary: { label: 'GCS total', value: String(t), unit: '/ 15' }, band: band,
      lines: ['E' + v.e + ' V' + v.vb + ' M' + v.m, 'Report the components as well as the total. The severity grouping is the traumatic brain injury convention.'], warnings: []
    };
  },
  formula: 'Total = Eye (1 to 4) + Verbal (1 to 5) + Motor (1 to 6). Severity grouping: 3 to 8 severe, 9 to 12 moderate, 13 to 15 mild.',
  refs: ['Teasdale G, Jennett B. Assessment of coma and impaired consciousness. A practical scale. Lancet 1974;2(7872):81-4. PMID 4136544.'],
  reviewed: false },

/* ------------------------------------------------------------------ BISAP */
{ id: 'bisap', title: 'BISAP score', groups: ['pancreatitis'],
  blurb: 'Early mortality risk in acute pancreatitis, from the first 24 hours.',
  inputs: [
    { k: 'bun', type: 'chk', pts: 1, label: 'BUN above 25 mg/dL (urea above 8.9 mmol/L)' },
    { k: 'mental', type: 'chk', pts: 1, label: 'Impaired mental status (for example GCS below 15)' },
    { k: 'sirs', type: 'chk', pts: 1, label: 'SIRS: 2 or more of temperature >38 or <36 C, heart rate >90, respiratory rate >20 or PaCO2 <32 mmHg, WBC >12 or <4 x10^9/L (or >10% bands)' },
    { k: 'age', type: 'chk', pts: 1, label: 'Age above 60 years' },
    { k: 'effusion', type: 'chk', pts: 1, label: 'Pleural effusion on imaging' }
  ],
  compute: function (v) {
    var names = { bun: 'BUN', mental: 'Mental status', sirs: 'SIRS', age: 'Age', effusion: 'Pleural effusion' }, n = 0, on = [];
    Object.keys(names).forEach(function (k) { if (v[k]) { n++; on.push(names[k]); } });
    var band;
    if (n === 0)      band = { text: 'Lowest-risk group: in-hospital mortality under 1% in the derivation cohort.', tone: 'ok' };
    else if (n <= 2)  band = { text: 'Lower risk: below the conventional high-risk cut-off of 3 or more.', tone: 'ok' };
    else if (n <= 4)  band = { text: 'At or above the conventional high-risk cut-off of 3.', tone: 'warn' };
    else              band = { text: 'Highest-risk group: in-hospital mortality over 20% in the derivation cohort.', tone: 'bad' };
    return {
      primary: { label: 'BISAP', value: String(n), unit: '/ 5' }, band: band,
      lines: [on.length ? 'Present: ' + on.join(', ') : 'No criteria present', 'Score the first 24 hours of the admission. The cut-off of 3 is the convention used in later studies; the derivation paper reports the lowest and highest risk groups.'],
      warnings: []
    };
  },
  formula: 'One point each for BUN &gt;25 mg/dL, impaired mental status, SIRS, age &gt;60 years, pleural effusion. Total 0 to 5.',
  refs: ['Wu BU, Johannes RS, Sun X, Tabak Y, Conwell DL, Banks PA. The early prediction of mortality in acute pancreatitis: a large population-based study. Gut 2008;57(12):1698-703. PMID 18519429, doi:10.1136/gut.2008.152702.'],
  reviewed: false },

/* ------------------------------------------------------------------ Child-Pugh */
{ id: 'child-pugh', title: 'Child-Pugh score', groups: ['cld'],
  blurb: 'Severity class of cirrhosis (A, B, C).',
  inputs: [
    { k: 'bili', label: 'Total bilirubin', unit: 'mg/dL', alt: { unit: 'umol/L', f: 1 / 17.104 }, min: 0.1, max: 60, step: 'any' },
    { k: 'alb',  label: 'Albumin', unit: 'g/dL', alt: { unit: 'g/L', f: 0.1 }, min: 0.5, max: 6, step: 'any' },
    { k: 'inr',  label: 'INR', unit: '', min: 0.5, max: 15, step: 'any' },
    { k: 'asc',  label: 'Ascites', type: 'sel', options: [
        { v: 1, l: 'None' }, { v: 2, l: 'Mild (or controlled with diuretics)' }, { v: 3, l: 'Moderate to severe (or refractory)' }] },
    { k: 'enc',  label: 'Hepatic encephalopathy', type: 'sel', options: [
        { v: 1, l: 'None' }, { v: 2, l: 'Grade 1 to 2 (or suppressed with medication)' }, { v: 3, l: 'Grade 3 to 4 (or refractory)' }] }
  ],
  compute: function (v) {
    var pb = v.bili < 2 ? 1 : v.bili <= 3 ? 2 : 3,
        pa = v.alb > 3.5 ? 1 : v.alb >= 2.8 ? 2 : 3,
        pi = v.inr < 1.7 ? 1 : v.inr <= 2.3 ? 2 : 3,
        t = pb + pa + pi + v.asc + v.enc, cls, band;
    if (t <= 6)       { cls = 'A'; band = { text: 'Class A (5 to 6): well-compensated.', tone: 'ok' }; }
    else if (t <= 9)  { cls = 'B'; band = { text: 'Class B (7 to 9): significant functional compromise.', tone: 'warn' }; }
    else              { cls = 'C'; band = { text: 'Class C (10 to 15): decompensated.', tone: 'bad' }; }
    return {
      primary: { label: 'Child-Pugh', value: t + ' (class ' + cls + ')', unit: '' }, band: band,
      lines: ['Bilirubin ' + pb + ', albumin ' + pa + ', INR ' + pi + ', ascites ' + v.asc + ', encephalopathy ' + v.enc,
              'In primary biliary cholangitis and primary sclerosing cholangitis different bilirubin cut-offs are used; this calculator uses the standard ones.'],
      warnings: []
    };
  },
  formula: 'Points per item (1 / 2 / 3): bilirubin &lt;2 / 2 to 3 / &gt;3 mg/dL; albumin &gt;3.5 / 2.8 to 3.5 / &lt;2.8 g/dL; INR &lt;1.7 / 1.7 to 2.3 / &gt;2.3; ascites none / mild / moderate-severe; encephalopathy none / grade 1-2 / grade 3-4. Class A 5 to 6, B 7 to 9, C 10 to 15.',
  refs: ['Pugh RN, Murray-Lyon IM, Dawson JL, Pietroni MC, Williams R. Transection of the oesophagus for bleeding oesophageal varices. Br J Surg 1973;60(8):646-9. PMID 4541913.',
         'Child CG, Turcotte JG. Surgery and portal hypertension. In: Child CG, ed. The Liver and Portal Hypertension. Philadelphia: Saunders; 1964:50-64.'],
  reviewed: false }
];

function byId(id) { for (var i = 0; i < CALCS.length; i++) if (CALCS[i].id === id) return CALCS[i]; return null; }
function groupLabel(id) { for (var i = 0; i < GROUPS.length; i++) if (GROUPS[i].id === id) return GROUPS[i].label; return id; }

/* run(calc, raw, units): raw[k] = text (num), option value as text (sel), boolean (chk); units[k] = 1 when the alternate unit is in use.
   Returns {state:'ok'|'missing'|'invalid', missing:[], invalid:[], res, inputs:[text]} */
function run(calc, raw, units) {
  raw = raw || {}; units = units || {};
  var v = {}, missing = [], invalid = [], shown = [];
  calc.inputs.forEach(function (i) {
    var r = raw[i.k], t = i.type || 'num';
    if (t === 'chk') { v[i.k] = !!r; if (r) shown.push(i.label); return; }
    if (t === 'sel') {
      var o = null;
      if (r !== undefined && r !== null && r !== '') (i.options || []).forEach(function (x) { if (String(x.v) === String(r)) o = x; });
      if (!o) { v[i.k] = null; if (i.req !== false) missing.push(i.label); return; }
      v[i.k] = o.v; shown.push(i.label + ': ' + o.l); return;
    }
    var s = String(r == null ? '' : r).trim().replace(',', '.');
    if (s === '') { v[i.k] = null; if (i.req !== false) missing.push(i.label); return; }
    var n = Number(s);
    if (!isFinite(n)) { v[i.k] = null; invalid.push(i.label + ' is not a number'); return; }
    var alt = !!(units[i.k] && i.alt), base = Math.round((alt ? n * i.alt.f : n) * 1e6) / 1e6, u = alt ? i.alt.unit : i.unit;
    if (base < i.min || base > i.max) {
      var lo = alt ? i.min / i.alt.f : i.min, hi = alt ? i.max / i.alt.f : i.max;
      v[i.k] = null; invalid.push(i.label + ' should be between ' + fmt(lo, 1).replace(/\.0$/, '') + ' and ' + fmt(hi, 1).replace(/\.0$/, '') + (u ? ' ' + u : ''));
      return;
    }
    v[i.k] = base; shown.push(i.label + ' ' + s + (u ? ' ' + u : ''));
  });
  if (invalid.length) return { state: 'invalid', missing: missing, invalid: invalid, res: null, inputs: shown };
  if (missing.length) return { state: 'missing', missing: missing, invalid: [], res: null, inputs: shown };
  return { state: 'ok', missing: [], invalid: [], res: calc.compute(v), inputs: shown };
}

var API = { GROUPS: GROUPS, CALCS: CALCS, byId: byId, groupLabel: groupLabel, run: run, fmt: fmt };
if (typeof module !== 'undefined' && module.exports) module.exports = API;
else root.HC_CALCS = API;
})(typeof window !== 'undefined' ? window : this);
