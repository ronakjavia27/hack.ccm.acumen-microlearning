/* hack.CCM clinical calculators: registry + engine. Static: no network, no storage, no server.
   Loaded by the portal (window.HC_CALCS) and by scripts/test_calculators.js (module.exports).
   Each calculator: id, title, groups[], blurb, inputs[], compute(v), formula, refs[], reviewed.
   Inputs: {k,label,type:'num'|'sel'|'chk', ...}
     num: unit, alt:{unit,f} (alt value * f = base value), min/max (BASE unit), step, hint, req (default true)
     sel: options:[{v,l}], def, ui:'seg' (segmented buttons, <=3 options), req (default true)
     chk: pts (documentation of the point value; compute() does the arithmetic)
   compute() receives base-unit numbers, the selected option's v, and booleans; it returns
     {primary:{label,value,unit}, band:{text,tone:'ok'|'warn'|'bad'|'neu'}, lines:[], warnings:[]}.
   Optional on an input: sec (heading above it), when(v) (shown and required only if true; v holds the inputs before it),
   minus (check item that subtracts). Optional on a calculator: noPts (hide the point badges on its check items).
   compute() may return {error:'...'} for entries that contradict each other.
   reviewed:false shows an "awaiting clinician review" tag until the owner signs a calculator off. */
(function (root) {
"use strict";

function fmt(x, dp) { var m = Math.pow(10, dp || 0); return (Math.round(x * m) / m).toFixed(dp || 0); }

function r6(x) { return Math.round(x * 1e6) / 1e6; }
function merge(o, x) { for (var k in x) if (x[k] !== undefined) o[k] = x[k]; return o; }
function N(k, label, unit, min, max, x) { return merge({ k: k, label: label, unit: unit, min: min, max: max, step: 'any' }, x); }
function S(k, label, opts, x) { return merge({ k: k, label: label, type: 'sel', options: opts.map(function (o) { return { v: o[0], l: o[1] }; }) }, x); }
function CHK(k, label, pts, x) { return merge({ k: k, type: 'chk', pts: pts, label: label }, x); }
function points(inputs, v) { var t = 0; inputs.forEach(function (i) { if (i.type === 'chk' && v[i.k]) t += i.minus ? -i.pts : i.pts; }); return t; }
function res(label, value, unit, text, tone, lines, warnings) {
  return { primary: { label: label, value: String(value), unit: unit }, band: { text: text, tone: tone }, lines: lines || [], warnings: warnings || [] };
}
function isP(v) { return v.cause === 'p'; }
function isN(v) { return v.cause === 'n'; }
function isGs(v) { return v.type === 'gs'; }
function isNg(v) { return v.type === 'ng'; }

/* alternate units: alt value x f = base value */
var BILI = { unit: 'umol/L', f: 1 / 17.104 }, CREAT = { unit: 'umol/L', f: 1 / 88.4 }, ALB = { unit: 'g/L', f: 0.1 },
    GLU = { unit: 'mmol/L', f: 18.016 }, UREA = { unit: 'urea mmol/L', f: 2.8 }, KPA = { unit: 'kPa', f: 7.50062 },
    LB = { unit: 'lb', f: 0.45359237 }, INCH = { unit: 'inches', f: 2.54 }, CA = { unit: 'mmol/L', f: 4.008 },
    LAC = { unit: 'mg/dL', f: 1 / 9.01 };

/* NIHSS: [key, item, options scored 0.., can be untestable] */
var LIMB = ['No drift', 'Drift', 'Some effort against gravity', 'No effort against gravity', 'No movement'];
var NIHSS = [
  ['i1a', '1a Level of consciousness', ['Alert', 'Not alert, rouses to minor stimulation', 'Needs repeated or painful stimulation', 'Unresponsive or reflex responses only']],
  ['i1b', '1b Questions (month, age)', ['Both correct', 'One correct', 'Neither correct']],
  ['i1c', '1c Commands (eyes, grip)', ['Both done', 'One done', 'Neither done']],
  ['i2', '2 Best gaze', ['Normal', 'Partial gaze palsy', 'Forced deviation']],
  ['i3', '3 Visual fields', ['No loss', 'Partial hemianopia', 'Complete hemianopia', 'Bilateral hemianopia or blind']],
  ['i4', '4 Facial palsy', ['Normal', 'Minor', 'Partial (lower face)', 'Complete']],
  ['i5a', '5a Motor, left arm', LIMB, true], ['i5b', '5b Motor, right arm', LIMB, true],
  ['i6a', '6a Motor, left leg', LIMB, true], ['i6b', '6b Motor, right leg', LIMB, true],
  ['i7', '7 Limb ataxia', ['Absent', 'In one limb', 'In two limbs'], true],
  ['i8', '8 Sensory', ['Normal', 'Mild to moderate loss', 'Severe or total loss']],
  ['i9', '9 Best language', ['No aphasia', 'Mild to moderate aphasia', 'Severe aphasia', 'Mute or global aphasia']],
  ['i10', '10 Dysarthria', ['Normal', 'Mild to moderate', 'Unintelligible or mute'], true],
  ['i11', '11 Extinction and inattention', ['None', 'In one modality', 'Profound, or in more than one modality']]
];

/* EMSE causes: [key, label, points] (Leitinger 2015) */
var EMSE_ET = [
  ['cnsa', 'CNS anomalies', 2], ['aed', 'Antiseizure drug reduction, withdrawal or poor adherence', 2], ['ms', 'Multiple sclerosis', 5],
  ['remote', 'Remote cerebrovascular disease or brain injury', 7], ['hydro', 'Hydrocephalus', 8], ['alc', 'Alcohol abuse', 10],
  ['od', 'Drug overdose', 11], ['trauma', 'Head trauma', 12], ['crypt', 'Cryptogenic', 12], ['tumour', 'Brain tumour', 16],
  ['na', 'Sodium imbalance', 17], ['metab', 'Other metabolic disorder', 22], ['cva', 'Acute cerebrovascular disease', 26],
  ['inf', 'Acute CNS infection', 33], ['anoxia', 'Anoxia', 65]
];

/* Ranson: [key (_a admission, _h 48 hours), set, label, heading] */
var RANSON = [
  ['ng_a1', 'ng', 'Age above 55 years', 'At admission'], ['ng_a2', 'ng', 'White cell count above 16 x10^9/L'], ['ng_a3', 'ng', 'Glucose above 200 mg/dL (11.1 mmol/L)'], ['ng_a4', 'ng', 'LDH above 350 IU/L'], ['ng_a5', 'ng', 'AST above 250 IU/L'],
  ['ng_h1', 'ng', 'Haematocrit fall of more than 10 points', 'Within 48 hours'], ['ng_h2', 'ng', 'BUN rise of more than 5 mg/dL'], ['ng_h3', 'ng', 'Calcium below 8 mg/dL'], ['ng_h4', 'ng', 'PaO2 below 60 mmHg'], ['ng_h5', 'ng', 'Base deficit above 4 mmol/L'], ['ng_h6', 'ng', 'Fluid sequestration above 6 L'],
  ['gs_a1', 'gs', 'Age above 70 years', 'At admission'], ['gs_a2', 'gs', 'White cell count above 18 x10^9/L'], ['gs_a3', 'gs', 'Glucose above 220 mg/dL (12.2 mmol/L)'], ['gs_a4', 'gs', 'LDH above 400 IU/L'], ['gs_a5', 'gs', 'AST above 250 IU/L'],
  ['gs_h1', 'gs', 'Haematocrit fall of more than 10 points', 'Within 48 hours'], ['gs_h2', 'gs', 'BUN rise of more than 2 mg/dL'], ['gs_h3', 'gs', 'Calcium below 8 mg/dL'], ['gs_h4', 'gs', 'Base deficit above 5 mmol/L'], ['gs_h5', 'gs', 'Fluid sequestration above 4 L']
];

var GROUPS = [
  { id: 'sepsis',       label: 'Sepsis & shock',            sys: 'Sepsis' },
  { id: 'se',           label: 'Status epilepticus',        sys: 'Neurology' },
  { id: 'dka',          label: 'DKA / HHS',                 sys: 'Endocrinology' },
  { id: 'abg',          label: 'ABG & acid-base',           sys: 'Pulmonology' },
  { id: 'ards',         label: 'ARDS & ventilation',        sys: 'Pulmonology' },
  { id: 'stroke',       label: 'Stroke',                    sys: 'Neurology' },
  { id: 'sah',          label: 'Subarachnoid haemorrhage',  sys: 'Neurology' },
  { id: 'ich',          label: 'Intracerebral haemorrhage', sys: 'Neurology' },
  { id: 'tbi',          label: 'TBI & coma',                sys: 'Neurology' },
  { id: 'electrolytes', label: 'Electrolytes',              sys: 'Nephrology' },
  { id: 'renal',        label: 'AKI & renal dosing',        sys: 'Nephrology' },
  { id: 'alf',          label: 'Acute liver failure',       sys: 'Hepatology' },
  { id: 'cld',          label: 'Chronic liver disease',     sys: 'Hepatology' },
  { id: 'pancreatitis', label: 'Acute pancreatitis',        sys: 'Gastroenterology' },
  { id: 'vte',          label: 'VTE & PE',                  sys: 'Hematology' },
  { id: 'af',           label: 'AF & bleeding risk',        sys: 'Cardiology' },
  { id: 'pneumonia',    label: 'Pneumonia',                 sys: 'Infectious Diseases' },
  { id: 'burns',        label: 'Burns & fluids',            sys: 'Trauma' },
  { id: 'dosing',       label: 'Dosing & body size',        sys: 'Multisystem' }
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
{ id: 'cockcroft-gault', title: 'Creatinine clearance (Cockcroft-Gault)', groups: ['renal', 'dosing'],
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
  reviewed: false },

/* ==================================================================== Sepsis & shock */
{ id: 'sofa2', noPts: true, title: 'SOFA-2 score', groups: ['sepsis'],
  blurb: 'Organ dysfunction across six systems (2025 update of SOFA), 0 to 24.',
  inputs: [
    S('brain', 'GCS (or motor response if GCS cannot be assessed)', [[0, '15 (or thumbs-up, fist, peace sign)'], [1, '13 to 14 (or localising to pain)'], [2, '9 to 12 (or withdrawal to pain)'], [3, '6 to 8 (or flexion to pain)'], [4, '3 to 5 (or extension, no response, generalised myoclonus)']],
      { sec: 'Brain', hint: 'Sedated patient: use the last GCS before sedation; score as 15 if unknown.' }),
    CHK('delirium', 'Receiving drug treatment for delirium (scores at least 1)', 1),
    S('oxm', 'Oxygenation measured by', [['pf', 'PaO2'], ['sf', 'SpO2']], { sec: 'Respiratory', ui: 'seg', hint: 'Use SpO2 only when PaO2 is not available and SpO2 is below 98%.' }),
    N('pao2', 'PaO2', 'mmHg', 20, 700, { alt: KPA, when: function (v) { return v.oxm !== 'sf'; } }),
    N('spo2', 'SpO2', '%', 40, 100, { when: function (v) { return v.oxm === 'sf'; } }),
    N('fio2', 'FiO2', '%', 21, 100),
    S('support', 'Respiratory support', [['none', 'None or low-flow oxygen'], ['adv', 'HFNC, CPAP, BiPAP, NIV or invasive ventilation'], ['ceil', 'Advanced support indicated but unavailable or withheld (treatment ceiling)'], ['ecmo', 'ECMO for respiratory failure']]),
    N('map', 'Mean arterial pressure', 'mmHg', 10, 200, { sec: 'Cardiovascular' }),
    N('ne', 'Noradrenaline + adrenaline, combined dose', 'mcg/kg/min', 0, 10, { req: false, hint: 'Leave empty if neither. Noradrenaline as base; count infusions running for 1 hour or more.' }),
    N('dopa', 'Dopamine, only when it is the sole vasopressor', 'mcg/kg/min', 0, 100, { req: false }),
    CHK('other', 'Any other vasopressor or inotrope (vasopressin, phenylephrine, dobutamine, milrinone and others)', 1),
    CHK('mcs', 'Mechanical circulatory support (IABP, LVAD, microaxial pump, VA-ECMO)', 4),
    CHK('maponly', 'Vasoactive drugs unavailable or withheld: score on MAP alone', 1),
    N('bili', 'Total bilirubin', 'mg/dL', 0.1, 80, { sec: 'Liver', alt: BILI }),
    N('cr', 'Creatinine', 'mg/dL', 0.1, 25, { sec: 'Kidney', alt: CREAT }),
    S('uo', 'Urine output', [[0, '0.5 mL/kg/h or more (or none of the below)'], [1, 'Below 0.5 mL/kg/h for 6 to 12 hours'], [2, 'Below 0.5 mL/kg/h for 12 hours or more'], [3, 'Below 0.3 mL/kg/h for 24 hours or more, or anuria for 12 hours or more']]),
    CHK('rrt', 'On renal replacement therapy, or meets criteria for it (creatinine >1.2 mg/dL or urine <0.3 mL/kg/h for >6 h, plus K 6.0 or more, or pH 7.20 or less with HCO3 12 or less)', 4),
    N('plt', 'Platelets', 'x10^3/uL', 1, 2000, { sec: 'Haemostasis' })
  ],
  compute: function (v) {
    var w = [], brain = Math.max(v.brain, v.delirium ? 1 : 0), resp, ratio, cv, liver, kid, hem;
    var sup = v.support === 'adv' || v.support === 'ecmo' || v.support === 'ceil';
    if (v.oxm === 'sf') {
      ratio = r6(v.spo2 / (v.fio2 / 100));
      resp = ratio > 300 ? 0 : ratio > 250 ? 1 : (ratio > 200 || !sup) ? 2 : ratio > 120 ? 3 : 4;
      if (v.spo2 >= 98 && ratio <= 300) w.push('SpO2 is 98% or more, so SpO2/FiO2 is unreliable: wean FiO2 or use PaO2.');
    } else {
      ratio = r6(v.pao2 / (v.fio2 / 100));
      resp = ratio > 300 ? 0 : ratio > 225 ? 1 : (ratio > 150 || !sup) ? 2 : ratio > 75 ? 3 : 4;
    }
    if (v.support === 'ecmo') resp = 4;
    var ne = v.ne || 0, dopa = v.dopa || 0;
    if (v.mcs) cv = 4;
    else if (ne > 0.4) cv = 4;
    else if (ne > 0.2) cv = v.other ? 4 : 3;
    else if (ne > 0) cv = v.other ? 3 : 2;
    else if (dopa > 0) cv = dopa > 40 ? 4 : dopa > 20 ? 3 : 2;
    else if (v.other) cv = 2;
    else if (v.maponly) cv = v.map >= 70 ? 0 : v.map >= 60 ? 1 : v.map >= 50 ? 2 : v.map >= 40 ? 3 : 4;
    else cv = v.map < 70 ? 1 : 0;
    if (ne > 0 && dopa > 0) w.push('Dopamine dose thresholds apply only when dopamine is the sole vasopressor; here it was ignored. Tick "any other vasopressor" to count it.');
    liver = v.bili > 12 ? 4 : v.bili > 6 ? 3 : v.bili > 3 ? 2 : v.bili > 1.2 ? 1 : 0;
    kid = v.rrt ? 4 : Math.max(v.cr > 3.5 ? 3 : v.cr > 2 ? 2 : v.cr > 1.2 ? 1 : 0, v.uo);
    hem = v.plt > 150 ? 0 : v.plt > 100 ? 1 : v.plt > 80 ? 2 : v.plt > 50 ? 3 : 4;
    var t = brain + resp + cv + liver + kid + hem;
    return res('SOFA-2', t, '/ 24', 'Higher totals mean more organ dysfunction and higher ICU mortality. There are no fixed severity classes.', 'neu',
      ['Brain ' + brain + ', respiratory ' + resp + ', cardiovascular ' + cv + ', liver ' + liver + ', kidney ' + kid + ', haemostasis ' + hem,
       (v.oxm === 'sf' ? 'SpO2/FiO2 ' : 'PaO2/FiO2 ') + fmt(ratio, 0),
       'Use the worst value of each 24 hours. Sepsis-3 was defined with the original SOFA (rise of 2 or more), not with SOFA-2.'], w);
  },
  formula: 'Six systems, 0 to 4 points each.<br>Brain: GCS 15 / 13-14 (or delirium drugs) / 9-12 / 6-8 / 3-5.<br>Respiratory: PaO2/FiO2 &gt;300 / &le;300 / &le;225 / &le;150 with advanced support / &le;75 with advanced support, or ECMO. SpO2/FiO2: &gt;300 / &le;300 / &le;250 / &le;200 / &le;120.<br>Cardiovascular: MAP &ge;70 / MAP &lt;70 / low dose (&le;0.2) or any other agent / medium dose (&gt;0.2 to 0.4) or low dose plus other / high dose (&gt;0.4), medium dose plus other, or mechanical support.<br>Liver: bilirubin &le;1.2 / &le;3 / &le;6 / &le;12 / &gt;12 mg/dL.<br>Kidney: creatinine &le;1.2 / &le;2 / &le;3.5 / &gt;3.5 mg/dL, or urine output criteria; renal replacement therapy 4.<br>Platelets: &gt;150 / &le;150 / &le;100 / &le;80 / &le;50.',
  refs: ['Ranzani OT, Singer M, Salluh JIF, et al. Development and Validation of the Sequential Organ Failure Assessment (SOFA)-2 Score. JAMA 2025;334(23):2090-2103. PMID 41159833, doi:10.1001/jama.2025.20516.'],
  reviewed: false },

{ id: 'qsofa', title: 'qSOFA', groups: ['sepsis'],
  blurb: 'Bedside warning signs of poor outcome in suspected infection.',
  inputs: [
    CHK('rr', 'Respiratory rate 22/min or more', 1),
    CHK('ment', 'Altered mentation (GCS below 15)', 1),
    CHK('sbp', 'Systolic blood pressure 100 mmHg or less', 1)
  ],
  compute: function (v) {
    var n = (v.rr ? 1 : 0) + (v.ment ? 1 : 0) + (v.sbp ? 1 : 0);
    return res('qSOFA', n, '/ 3', n >= 2 ? '2 or more: higher risk of death or prolonged ICU stay. Assess for organ dysfunction.' : 'Below 2. This does not rule out sepsis.', n >= 2 ? 'warn' : 'neu',
      ['The 2021 Surviving Sepsis Campaign advises against using qSOFA as the only screening tool.'], []);
  },
  formula: 'One point each: respiratory rate &ge;22/min, altered mentation, systolic BP &le;100 mmHg.',
  refs: ['Seymour CW, Liu VX, Iwashyna TJ, et al. Assessment of Clinical Criteria for Sepsis. JAMA 2016;315(8):762-74. PMID 26903335.',
         'Evans L, Rhodes A, Alhazzani W, et al. Surviving sepsis campaign: international guidelines for management of sepsis and septic shock 2021. Crit Care Med 2021;49(11):e1063-e1143. PMID 34605781.'],
  reviewed: false },

{ id: 'shock-index', title: 'Shock index', groups: ['sepsis'],
  blurb: 'Heart rate divided by systolic blood pressure.',
  inputs: [N('hr', 'Heart rate', '/min', 20, 300), N('sbp', 'Systolic blood pressure', 'mmHg', 30, 300)],
  compute: function (v) {
    var si = r6(v.hr / v.sbp);
    return res('Shock index', fmt(si, 2), '', si > 0.9 ? 'Above 0.9: associated with higher illness severity and need for admission.' : 'At or below 0.9. Does not exclude shock.', si > 0.9 ? 'warn' : 'ok',
      ['Beta-blockers, pacing and arrhythmias make it unreliable.'], []);
  },
  formula: 'Shock index = heart rate / systolic blood pressure.',
  refs: ['Rady MY, Smithline HA, Blake H, Nowak R, Rivers E. A comparison of the shock index and conventional vital signs to identify acute, critical illness in the emergency department. Ann Emerg Med 1994;24(4):685-90. PMID 8092595.'],
  reviewed: false },

{ id: 'map', title: 'Mean arterial pressure', groups: ['sepsis'],
  blurb: 'MAP from systolic and diastolic pressure.',
  inputs: [N('sbp', 'Systolic blood pressure', 'mmHg', 30, 300), N('dbp', 'Diastolic blood pressure', 'mmHg', 10, 200)],
  compute: function (v) {
    if (v.dbp > v.sbp) return { error: 'Diastolic pressure cannot be higher than systolic pressure' };
    var m = r6((v.sbp + 2 * v.dbp) / 3);
    return res('MAP', fmt(m, 0), 'mmHg', m < 65 ? 'Below 65 mmHg, the usual initial target in septic shock.' : 'At or above 65 mmHg.', m < 65 ? 'bad' : 'ok',
      ['Pulse pressure ' + fmt(v.sbp - v.dbp, 0) + ' mmHg', 'An estimate: a direct arterial reading is preferred when available.'], []);
  },
  formula: 'MAP = (systolic + 2 x diastolic) / 3.',
  refs: ['Evans L, Rhodes A, Alhazzani W, et al. Surviving sepsis campaign: international guidelines for management of sepsis and septic shock 2021. Crit Care Med 2021;49(11):e1063-e1143. PMID 34605781.'],
  reviewed: false },

{ id: 'lactate-clearance', title: 'Lactate clearance', groups: ['sepsis'],
  blurb: 'Percentage fall in lactate between two samples.',
  inputs: [N('a', 'First lactate', 'mmol/L', 0.1, 40, { alt: LAC }), N('b', 'Repeat lactate', 'mmol/L', 0.1, 40, { alt: LAC })],
  compute: function (v) {
    var c = r6((v.a - v.b) / v.a * 100), band;
    if (c >= 10) band = ['Fall of 10% or more, the target used in early resuscitation trials.', 'ok'];
    else if (c >= 0) band = ['Fall below 10%: reassess perfusion and other causes of raised lactate.', 'warn'];
    else band = ['Lactate has risen.', 'bad'];
    return res('Lactate clearance', fmt(c, 1), '%', band[0], band[1], ['Interpret with the clinical picture: liver failure, adrenaline and seizures raise lactate.'], []);
  },
  formula: 'Clearance = (first - repeat) / first x 100. 1 mmol/L = 9.01 mg/dL.',
  refs: ['Nguyen HB, Rivers EP, Knoblich BP, et al. Early lactate clearance is associated with improved outcome in severe sepsis and septic shock. Crit Care Med 2004;32(8):1637-42. PMID 15286537.',
         'Jones AE, Shapiro NI, Trzeciak S, et al. Lactate clearance vs central venous oxygen saturation as goals of early sepsis therapy. JAMA 2010;303(8):739-46. PMID 20179283.'],
  reviewed: false },

{ id: 'lvot-sv', title: 'Stroke volume from LVOT VTI', groups: ['sepsis'],
  blurb: 'Echo stroke volume, cardiac output and cardiac index.',
  inputs: [
    N('d', 'LVOT diameter', 'cm', 1.2, 3.5, { hint: 'Parasternal long axis, mid-systole.' }),
    N('vti', 'LVOT VTI', 'cm', 3, 50, { hint: 'Pulsed-wave Doppler, apical view. In atrial fibrillation average several beats.' }),
    N('hr', 'Heart rate', '/min', 20, 300, { req: false }),
    N('ht', 'Height', 'cm', 100, 250, { req: false, alt: INCH }),
    N('wt', 'Weight', 'kg', 20, 400, { req: false, alt: LB })
  ],
  compute: function (v) {
    var sv = Math.PI * Math.pow(v.d / 2, 2) * v.vti, lines = ['LVOT area ' + fmt(Math.PI * Math.pow(v.d / 2, 2), 2) + ' cm2'], band;
    if (v.hr != null) {
      var co = sv * v.hr / 1000; lines.push('Cardiac output ' + fmt(co, 1) + ' L/min');
      if (v.ht != null && v.wt != null) { var bsa = Math.sqrt(v.ht * v.wt / 3600); lines.push('Cardiac index ' + fmt(co / bsa, 1) + ' L/min/m2 (BSA ' + fmt(bsa, 2) + ' m2)'); }
    }
    if (v.vti < 18) band = ['VTI below the commonly quoted 18 to 22 cm: suggests a low stroke volume.', 'warn'];
    else if (v.vti <= 22) band = ['VTI within the commonly quoted 18 to 22 cm.', 'ok'];
    else band = ['VTI above 22 cm.', 'neu'];
    lines.push('A small error in diameter is squared: use the same diameter for serial measurements.');
    return res('Stroke volume', fmt(sv, 0), 'mL', band[0], band[1], lines, []);
  },
  formula: 'Stroke volume = &pi; x (LVOT diameter / 2)<sup>2</sup> x VTI. Cardiac output = stroke volume x heart rate. BSA (Mosteller) = &radic;(height cm x weight kg / 3600).',
  refs: ['Quinones MA, Otto CM, Stoddard M, Waggoner A, Zoghbi WA. Recommendations for quantification of Doppler echocardiography. J Am Soc Echocardiogr 2002;15(2):167-84. PMID 11836492.',
         'Mosteller RD. Simplified calculation of body-surface area. N Engl J Med 1987;317(17):1098. PMID 3657876.'],
  reviewed: false },

/* ==================================================================== Status epilepticus */
{ id: 'stess', title: 'STESS (status epilepticus severity)', groups: ['se'],
  blurb: 'Bedside outcome score before treatment, 0 to 6.',
  inputs: [
    S('loc', 'Consciousness before treatment', [[0, 'Alert, somnolent or confused'], [1, 'Stuporous or comatose']], { ui: 'seg' }),
    S('type', 'Worst seizure type', [['a', 'Focal (simple or complex partial), absence, or myoclonic in idiopathic generalised epilepsy'], ['b', 'Generalised convulsive'], ['c', 'Nonconvulsive status epilepticus in coma']]),
    CHK('age', 'Age 65 years or older', 2),
    S('hist', 'Previous seizures', [['y', 'Yes'], ['n', 'No or unknown']], { ui: 'seg' })
  ],
  compute: function (v) {
    var t = v.loc + { a: 0, b: 1, c: 2 }[v.type] + (v.age ? 2 : 0) + (v.hist === 'n' ? 1 : 0);
    return res('STESS', t, '/ 6', t <= 2 ? '0 to 2: favourable. Death was very unlikely in the validation study.' : '3 or more: higher risk of death.', t <= 2 ? 'ok' : 'warn',
      ['Designed to identify likely survivors; a high score predicts death poorly and must not be used to limit treatment.'], []);
  },
  formula: 'Consciousness: alert to confused 0, stuporous or comatose 1. Seizure type: focal, absence or myoclonic 0; generalised convulsive 1; nonconvulsive in coma 2. Age &ge;65: 2. No or unknown seizure history: 1.',
  refs: ['Rossetti AO, Logroscino G, Milligan TA, et al. Status Epilepticus Severity Score (STESS): a tool to orient early treatment strategy. J Neurol 2008;255(10):1561-6. PMID 18769858, doi:10.1007/s00415-008-0989-1.'],
  reviewed: false },

{ id: 'emse', title: 'EMSE (mortality in status epilepticus)', groups: ['se'],
  blurb: 'Epidemiology-based mortality score: cause, age, comorbidity and EEG.',
  inputs: [
    S('et', 'Cause of status epilepticus', EMSE_ET.map(function (e) { return [e[0], e[1] + ' (' + e[2] + ')']; }), { sec: 'Cause and age', hint: 'If there is more than one, pick the main cause.' }),
    S('age', 'Age', [[1, '21 to 30 years'], [2, '31 to 40 years'], [3, '41 to 50 years'], [5, '51 to 60 years'], [7, '61 to 70 years'], [8, '71 to 80 years'], [10, 'Above 80 years']]),
    CHK('mi', 'Myocardial infarction', 10, { sec: 'Comorbidity (10 points each)' }), CHK('chf', 'Congestive heart failure', 10), CHK('pvd', 'Peripheral vascular disease', 10), CHK('cvd', 'Cerebrovascular disease', 10),
    CHK('dem', 'Dementia', 10), CHK('lung', 'Chronic pulmonary disease', 10), CHK('ctd', 'Connective tissue disease', 10), CHK('ulcer', 'Ulcer disease', 10), CHK('liver1', 'Mild liver disease', 10), CHK('dm', 'Diabetes', 10),
    CHK('hemi', 'Hemiplegia', 20, { sec: 'Comorbidity (higher weights)' }), CHK('renal', 'Moderate or severe renal disease', 20), CHK('dmo', 'Diabetes with end-organ damage', 20), CHK('tumour', 'Any tumour, including leukaemia or lymphoma', 20),
    CHK('liver3', 'Moderate or severe liver disease', 30), CHK('mets', 'Metastatic solid tumour', 60), CHK('aids', 'AIDS', 60),
    S('eeg', 'Worst EEG pattern', [[0, 'No periodic discharges or after-status ictal discharges (0)'], [40, 'Lateralised or generalised periodic discharges, or after-status ictal discharges (40)'], [60, 'Spontaneous burst suppression (60)']], { sec: 'EEG' })
  ],
  compute: function (v) {
    var et = 0; EMSE_ET.forEach(function (e) { if (e[0] === v.et) et = e[2]; });
    /* one condition counted once at its highest weight */
    var f = {}; Object.keys(v).forEach(function (k) { f[k] = v[k]; });
    if (f.dmo) f.dm = false; if (f.liver3) f.liver1 = false; if (f.mets) f.tumour = false;
    var co = 0; this.inputs.forEach(function (i) { if (i.type === 'chk' && f[i.k]) co += i.pts; });
    var t = et + v.age + co + v.eeg;
    return res('EMSE', t, 'points', t >= 64 ? '64 or more: the cut-off linked with higher mortality.' : 'Below 64: death was uncommon below this cut-off in the derivation study.', t >= 64 ? 'warn' : 'ok',
      ['Cause ' + et + ', age ' + v.age + ', comorbidity ' + co + ', EEG ' + v.eeg, 'Better at identifying survivors than deaths (in one 698-patient validation it predicted 86% of survivors but 59% of deaths correctly): do not use it alone to limit treatment.'], []);
  },
  formula: 'EMSE = cause points + age points + comorbidity points (summed) + EEG points. Where a milder and a more severe form of the same disease are both ticked, only the higher one is counted.',
  refs: ['Leitinger M, Holler Y, Kalss G, et al. Epidemiology-based mortality score in status epilepticus (EMSE). Neurocrit Care 2015;22(2):273-82. PMID 25412806, doi:10.1007/s12028-014-0080-y.',
         'Brigo F, Turcato G, Lattanzi S, et al. Machine learning validation through decision tree analysis of the Epidemiology-Based Mortality Score in Status Epilepticus. Epilepsia 2022. PMID 35869796 (point table).'],
  reviewed: false },

{ id: 'helps2b', title: '2HELPS2B (seizure risk on EEG)', groups: ['se'],
  blurb: 'Risk of electrographic seizures in acutely ill patients on continuous EEG.',
  inputs: [
    CHK('birds', 'Brief potentially ictal rhythmic discharges (BIRDs)', 2),
    CHK('lpd', 'Lateralised periodic discharges, lateralised rhythmic delta activity, or bilateral independent periodic discharges', 1),
    CHK('prior', 'Prior seizure (history of epilepsy or a recent seizure)', 1),
    CHK('sporadic', 'Sporadic epileptiform discharges', 1),
    CHK('freq', 'Any periodic or rhythmic pattern faster than 2 Hz', 1),
    CHK('plus', '"Plus" features (superimposed rhythmic, sharp or fast activity)', 1)
  ],
  compute: function (v) {
    var t = points(this.inputs, v), risk = ['5%', '12%', '27%', '50%', '73%', '88%', 'over 95%', 'over 95%'][t];
    return res('2HELPS2B', t, '/ 7', 'Estimated seizure risk ' + risk + '.', t === 0 ? 'ok' : t <= 3 ? 'warn' : 'bad',
      ['Risk figures come from the derivation cohort; the score informs how long to monitor, not whether to treat.'], []);
  },
  formula: 'BIRDs 2; LPD, LRDA or BIPD 1; prior seizure 1; sporadic epileptiform discharges 1; frequency &gt;2 Hz 1; plus features 1. Seizure risk for 0 to 6-7 points: 5, 12, 27, 50, 73, 88, &gt;95%.',
  refs: ['Struck AF, Ustun B, Ruiz AR, et al. Association of an Electroencephalography-Based Risk Score With Seizure Probability in Hospitalized Patients. JAMA Neurol 2017;74(12):1419-1424. PMID 29052706, doi:10.1001/jamaneurol.2017.2459.'],
  reviewed: false },

{ id: 'phenytoin', title: 'Phenytoin corrected for albumin', groups: ['se', 'dosing'],
  blurb: 'Sheiner-Tozer estimate of the level at normal albumin.',
  inputs: [
    N('level', 'Measured total phenytoin', 'mcg/mL', 0.5, 80, { alt: { unit: 'umol/L', f: 1 / 3.964 } }),
    N('alb', 'Albumin', 'g/dL', 0.5, 6, { alt: ALB }),
    S('kid', 'Kidney failure (CrCl below 10 mL/min or on dialysis)', [['n', 'No'], ['y', 'Yes']], { ui: 'seg' })
  ],
  compute: function (v) {
    var c = r6(v.level / ((v.kid === 'y' ? 0.1 : 0.2) * v.alb + 0.1)), band;
    if (c < 10) band = ['Below the usual total-level range of 10 to 20 mcg/mL.', 'warn'];
    else if (c <= 20) band = ['Within the usual total-level range of 10 to 20 mcg/mL.', 'ok'];
    else band = ['Above the usual total-level range of 10 to 20 mcg/mL.', 'bad'];
    return res('Corrected phenytoin', fmt(c, 1), 'mcg/mL', band[0], band[1],
      ['Corrected level = ' + fmt(c * 3.964, 0) + ' umol/L'],
      ['The equation is often inaccurate in critical illness (and with valproate): measure the free level (usually 1 to 2 mcg/mL) when you can.']);
  },
  formula: 'Corrected = measured / (0.2 x albumin g/dL + 0.1). In kidney failure: measured / (0.1 x albumin + 0.1).',
  refs: ['Kiang TKL, Ensom MHH. A Comprehensive Review on the Predictive Performance of the Sheiner-Tozer and Derivative Equations for the Correction of Phenytoin Concentrations. Ann Pharmacother 2016;50(4):311-25. PMID 26825643, doi:10.1177/1060028016628166.',
         'Liponi DF, Winter ME, Tozer TN. Renal function and therapeutic concentrations of phenytoin. Neurology 1984;34(3):395-7. PMID 6538287 (binding in kidney failure).'],
  reviewed: false },

/* ==================================================================== DKA / HHS */
{ id: 'effective-osm', title: 'Serum osmolality (effective and total)', groups: ['dka', 'electrolytes'],
  blurb: 'Calculated tonicity from sodium and glucose.',
  inputs: [
    N('na', 'Sodium', 'mmol/L', 90, 200),
    N('glu', 'Glucose', 'mg/dL', 20, 2500, { alt: GLU }),
    N('bun', 'BUN (optional)', 'mg/dL', 1, 300, { req: false, alt: UREA })
  ],
  compute: function (v) {
    var eff = r6(2 * v.na + v.glu / 18), lines = [], band;
    if (v.bun != null) lines.push('Total calculated osmolality ' + fmt(eff + v.bun / 2.8, 0) + ' mOsm/kg');
    lines.push('HHS also needs glucose 600 mg/dL or more, ketones below 3.0 mmol/L, pH 7.3 or more and HCO3 15 mmol/L or more.');
    if (eff > 300) band = ['Effective osmolality above 300: the hyperosmolality threshold for HHS.', 'bad'];
    else if (eff < 275) band = ['Below 275: hypotonic.', 'warn'];
    else band = ['275 to 300: not hypertonic by the HHS threshold.', 'ok'];
    return res('Effective osmolality', fmt(eff, 0), 'mOsm/kg', band[0], band[1], lines, []);
  },
  formula: 'Effective = 2 x Na + glucose / 18. Total = effective + BUN / 2.8. Glucose and BUN in mg/dL.',
  refs: ['Umpierrez GE, Davis GM, ElSayed NA, et al. Hyperglycaemic crises in adults with diabetes: a consensus report. Diabetologia 2024;67(8):1455-1479. PMID 38907161, doi:10.1007/s00125-024-06183-8.'],
  reviewed: false },

{ id: 'dka-severity', noPts: true, title: 'DKA criteria and severity', groups: ['dka'],
  blurb: '2024 consensus diagnosis and mild, moderate or severe class.',
  inputs: [
    N('glu', 'Glucose', 'mg/dL', 20, 2500, { alt: GLU }),
    CHK('known', 'Known diabetes', 1),
    N('bhb', 'Blood beta-hydroxybutyrate', 'mmol/L', 0, 25),
    N('ph', 'pH', '', 6.3, 7.8),
    N('hco3', 'Bicarbonate', 'mmol/L', 1, 45),
    S('ment', 'Mental status', [['a', 'Alert'], ['d', 'Drowsy'], ['s', 'Stupor or coma']], { ui: 'seg' })
  ],
  compute: function (v) {
    var miss = [];
    if (!(v.glu >= 199.9 || v.known)) miss.push('glucose 200 mg/dL (11.1 mmol/L) or known diabetes');
    if (v.bhb < 3) miss.push('beta-hydroxybutyrate 3.0 mmol/L or more');
    if (!(v.ph < 7.3 || v.hco3 < 18)) miss.push('pH below 7.3 or bicarbonate below 18');
    if (miss.length) return res('DKA', 'Criteria not met', '', 'Missing: ' + miss.join('; ') + '.', 'neu',
      ['Without a blood ketone result, urine ketone strip 2+ or more can stand in for the ketone criterion.'], []);
    var grade = 0;
    if (v.ph <= 7.25 || v.hco3 < 15 || v.ment === 'd') grade = 1;
    if (v.ph < 7 || v.hco3 < 10 || v.bhb > 6 || v.ment === 's') grade = 2;
    var lines = ['Graded by the most severe feature present.'];
    if (v.glu < 199.9) lines.push('Glucose below 200 mg/dL: euglycaemic DKA (think of SGLT2 inhibitors, starvation, pregnancy).');
    if (v.glu >= 599.9) lines.push('Glucose 600 mg/dL or more: check effective osmolality for a mixed DKA and HHS picture.');
    return res('DKA', ['Mild', 'Moderate', 'Severe'][grade], '', ['Mild: usually ward or observation unit.', 'Moderate: usually step-down or intermediate care.', 'Severe: ICU care.'][grade], ['warn', 'bad', 'bad'][grade], lines, []);
  },
  formula: 'Diagnosis needs all three: glucose &ge;200 mg/dL or known diabetes; beta-hydroxybutyrate &ge;3.0 mmol/L; pH &lt;7.3 or HCO3 &lt;18.<br>Mild: pH &gt;7.25 to &lt;7.30 or HCO3 15 to 18, alert. Moderate: pH 7.0 to 7.25 or HCO3 10 to &lt;15, alert or drowsy. Severe: pH &lt;7.0, HCO3 &lt;10, ketones &gt;6.0, stupor or coma.',
  refs: ['Umpierrez GE, Davis GM, ElSayed NA, et al. Hyperglycaemic crises in adults with diabetes: a consensus report. Diabetologia 2024;67(8):1455-1479. PMID 38907161, doi:10.1007/s00125-024-06183-8.'],
  reviewed: false },

{ id: 'free-water', title: 'Free water deficit', groups: ['dka', 'electrolytes'],
  blurb: 'Water needed to bring a high sodium to target.',
  inputs: [
    N('na', 'Serum sodium (corrected for glucose if high)', 'mmol/L', 100, 200),
    N('wt', 'Weight', 'kg', 20, 400, { alt: LB }),
    S('tbw', 'Total body water fraction', [['m', 'Adult man (0.6)'], ['f', 'Adult woman (0.5)'], ['em', 'Older man (0.5)'], ['ef', 'Older woman (0.45)']]),
    N('tgt', 'Target sodium (optional)', 'mmol/L', 135, 150, { req: false, hint: '140 if left empty.' })
  ],
  compute: function (v) {
    var frac = { m: 0.6, f: 0.5, em: 0.5, ef: 0.45 }[v.tbw], tgt = v.tgt || 140, d = r6(frac * v.wt * (v.na / tgt - 1));
    if (d <= 0) return res('Free water deficit', '0.0', 'L', 'Sodium is at or below the target: no deficit by this formula.', 'neu', [], []);
    return res('Free water deficit', fmt(d, 1), 'L', 'Deficit to reach ' + fmt(tgt, 0) + ' mmol/L.', 'warn',
      ['Estimated total body water ' + fmt(frac * v.wt, 1) + ' L', 'Excludes ongoing losses and maintenance needs.', 'In chronic hypernatraemia lower sodium by no more than about 10 to 12 mmol/L per day, and recheck often.'], []);
  },
  formula: 'Deficit (L) = total body water x (sodium / target - 1); total body water = fraction x weight.',
  refs: ['Adrogue HJ, Madias NE. Hypernatremia. N Engl J Med 2000;342(20):1493-9. PMID 10816188.'],
  reviewed: false },

/* ==================================================================== ABG & acid-base */
{ id: 'winters', title: "Winter's formula", groups: ['abg'],
  blurb: 'Expected PaCO2 in metabolic acidosis.',
  inputs: [
    N('hco3', 'Bicarbonate', 'mmol/L', 1, 45),
    N('co2', 'Measured PaCO2 (optional)', 'mmHg', 5, 150, { req: false, alt: KPA })
  ],
  compute: function (v) {
    var mid = r6(1.5 * v.hco3 + 8), lo = mid - 2, hi = mid + 2, w = [], band = ['Compare with the measured PaCO2.', 'neu'];
    if (v.hco3 >= 22) w.push("Winter's formula applies only when there is a metabolic acidosis (low bicarbonate).");
    if (v.co2 != null) {
      if (v.co2 > hi) band = ['PaCO2 above the expected range: an added respiratory acidosis.', 'bad'];
      else if (v.co2 < lo) band = ['PaCO2 below the expected range: an added respiratory alkalosis.', 'warn'];
      else band = ['PaCO2 within the expected range: appropriate respiratory compensation.', 'ok'];
    }
    return res('Expected PaCO2', fmt(lo, 0) + ' to ' + fmt(hi, 0), 'mmHg', band[0], band[1], [], w);
  },
  formula: 'Expected PaCO2 = 1.5 x HCO3 + 8, plus or minus 2 mmHg.',
  refs: ['Albert MS, Dell RB, Winters RW. Quantitative displacement of acid-base equilibrium in metabolic acidosis. Ann Intern Med 1967;66(2):312-22. PMID 6016545.'],
  reviewed: false },

{ id: 'delta-ratio', title: 'Delta ratio', groups: ['abg', 'dka'],
  blurb: 'Looks for a second metabolic disorder alongside a high anion gap.',
  inputs: [
    N('na', 'Sodium', 'mmol/L', 80, 200), N('cl', 'Chloride', 'mmol/L', 50, 160), N('hco3', 'Bicarbonate', 'mmol/L', 1, 60),
    N('alb', 'Albumin (optional)', 'g/dL', 0.5, 7, { req: false, alt: ALB, hint: 'Used to correct the anion gap.' })
  ],
  compute: function (v) {
    var ag = r6(v.na - v.cl - v.hco3 + (v.alb != null ? 2.5 * (4 - v.alb) : 0)), dag = r6(ag - 12), dh = r6(24 - v.hco3);
    var lines = [(v.alb != null ? 'Albumin-corrected anion gap ' : 'Anion gap ') + fmt(ag, 1) + ' mmol/L', 'Reference values used: anion gap 12, bicarbonate 24 mmol/L.', 'The ratio varies widely between patients: treat it as a prompt, not a diagnosis.'];
    if (dag <= 0) return res('Delta ratio', 'Not applicable', '', 'The anion gap is not raised above 12, so there is no delta to compare.', 'neu', lines, []);
    if (dh <= 0) return res('Delta ratio', 'Not applicable', '', 'Raised anion gap with a normal or high bicarbonate: suggests an added metabolic alkalosis.', 'warn', lines, []);
    var q = r6(dag / dh), band;
    if (q < 0.4) band = ['Below 0.4: mainly a normal anion gap (hyperchloraemic) acidosis.', 'warn'];
    else if (q < 1) band = ['0.4 to 1: mixed high and normal anion gap acidosis.', 'warn'];
    else if (q <= 2) band = ['1 to 2: consistent with a high anion gap acidosis alone.', 'ok'];
    else band = ['Above 2: added metabolic alkalosis, or a pre-existing compensated respiratory acidosis.', 'warn'];
    return res('Delta ratio', fmt(q, 2), '', band[0], band[1], lines, []);
  },
  formula: 'Delta ratio = (anion gap - 12) / (24 - HCO3). The bands are conventional teaching cut-offs.',
  refs: ['Rastegar A. Use of the DeltaAG/DeltaHCO3- ratio in the diagnosis of mixed acid-base disorders. J Am Soc Nephrol 2007;18(9):2429-31. PMID 17656477.'],
  reviewed: false },

{ id: 'osmolar-gap', title: 'Osmolar gap', groups: ['abg'],
  blurb: 'Measured minus calculated osmolality, for toxic alcohols.',
  inputs: [
    N('osm', 'Measured osmolality', 'mOsm/kg', 200, 500), N('na', 'Sodium', 'mmol/L', 90, 200),
    N('glu', 'Glucose', 'mg/dL', 20, 2500, { alt: GLU }), N('bun', 'BUN', 'mg/dL', 1, 300, { alt: UREA }),
    N('etoh', 'Ethanol (optional)', 'mg/dL', 0, 1000, { req: false })
  ],
  compute: function (v) {
    var calc = r6(2 * v.na + v.glu / 18 + v.bun / 2.8 + (v.etoh || 0) / 4.6), gap = r6(v.osm - calc);
    return res('Osmolar gap', fmt(gap, 1), 'mOsm/kg', gap > 10 ? 'Above 10: unmeasured osmoles are likely (toxic alcohols, ketoacids, mannitol and others).' : 'Not raised (10 or less). A normal gap does not exclude toxic alcohol poisoning, especially late.', gap > 10 ? 'bad' : 'neu',
      ['Calculated osmolality ' + fmt(calc, 0) + ' mOsm/kg', 'Measure osmolality by freezing point depression, on the same sample.'], []);
  },
  formula: 'Gap = measured - (2 x Na + glucose/18 + BUN/2.8 + ethanol/4.6), glucose, BUN and ethanol in mg/dL.',
  refs: ['Kraut JA, Xing SX. Approach to the evaluation of a patient with an increased serum osmolal gap and high-anion-gap metabolic acidosis. Am J Kidney Dis 2011;58(3):480-4. PMID 21794966.'],
  reviewed: false },

{ id: 'aa-gradient', title: 'A-a gradient', groups: ['abg'],
  blurb: 'Alveolar to arterial oxygen difference.',
  inputs: [
    N('fio2', 'FiO2', '%', 21, 100), N('pao2', 'PaO2', 'mmHg', 20, 700, { alt: KPA }), N('co2', 'PaCO2', 'mmHg', 5, 150, { alt: KPA }),
    N('age', 'Age (optional)', 'years', 1, 120, { req: false }),
    N('patm', 'Barometric pressure (optional)', 'mmHg', 400, 800, { req: false, hint: '760 at sea level if left empty.' })
  ],
  compute: function (v) {
    var pA = r6(v.fio2 / 100 * ((v.patm || 760) - 47) - v.co2 / 0.8), g = r6(pA - v.pao2), w = [], band = ['A raised gradient points to V/Q mismatch, shunt or diffusion limitation.', 'neu'];
    var lines = ['Alveolar PO2 ' + fmt(pA, 0) + ' mmHg'];
    if (v.age != null) {
      var exp = v.age / 4 + 4; lines.push('Rough upper limit for age on room air: ' + fmt(exp, 0) + ' mmHg');
      if (v.fio2 <= 21) band = g > exp ? ['Raised for age: V/Q mismatch, shunt or diffusion limitation.', 'warn'] : ['Within the rough limit for age: consider hypoventilation or low inspired oxygen if hypoxaemic.', 'ok'];
      else w.push('The age-based limit applies only to room air.');
    }
    if (g < 0) w.push('A negative gradient usually means the FiO2 or a sample value is wrong.');
    return res('A-a gradient', fmt(g, 0), 'mmHg', band[0], band[1], lines, w);
  },
  formula: 'PAO2 = FiO2 x (barometric pressure - 47) - PaCO2 / 0.8. Gradient = PAO2 - PaO2. Rough age limit = age/4 + 4.',
  refs: ['Mellemgaard K. The alveolar-arterial oxygen difference: its size and components in normal man. Acta Physiol Scand 1966;67(1):10-20. PMID 5963295.'],
  reviewed: false },

/* ==================================================================== ARDS & ventilation */
{ id: 'pbw-vt', title: 'Predicted body weight and tidal volume', groups: ['ards', 'dosing'],
  blurb: 'Lung-protective tidal volume from height and sex.',
  inputs: [
    N('ht', 'Height', 'cm', 120, 230, { alt: INCH }),
    S('sex', 'Sex', [['m', 'Male'], ['f', 'Female']], { ui: 'seg' }),
    N('cur', 'Current tidal volume (optional)', 'mL', 50, 2000, { req: false })
  ],
  compute: function (v) {
    var p = r6((v.sex === 'm' ? 50 : 45.5) + 0.91 * (v.ht - 152.4));
    var lines = ['4 mL/kg = ' + fmt(4 * p, 0) + ' mL, 8 mL/kg = ' + fmt(8 * p, 0) + ' mL', 'Predicted body weight ' + fmt(p, 1) + ' kg', 'In ARDS also keep plateau pressure at 30 cmH2O or less.'];
    var band = ['Starting target for lung-protective ventilation in ARDS.', 'neu'];
    if (v.cur != null) {
      var k = r6(v.cur / p); lines.unshift('Current tidal volume = ' + fmt(k, 1) + ' mL/kg predicted body weight');
      band = k > 8 ? ['Current tidal volume is above 8 mL/kg.', 'bad'] : k > 6 ? ['Current tidal volume is above the 6 mL/kg target.', 'warn'] : ['Current tidal volume is 6 mL/kg or less.', 'ok'];
    }
    return res('Tidal volume at 6 mL/kg', fmt(6 * p, 0), 'mL', band[0], band[1], lines, []);
  },
  formula: 'Predicted body weight (kg): male 50 + 0.91 x (height cm - 152.4); female 45.5 + 0.91 x (height cm - 152.4).',
  refs: ['Acute Respiratory Distress Syndrome Network. Ventilation with lower tidal volumes as compared with traditional tidal volumes for acute lung injury and the acute respiratory distress syndrome. N Engl J Med 2000;342(18):1301-8. PMID 10793162.'],
  reviewed: false },

{ id: 'driving-pressure', title: 'Driving pressure and compliance', groups: ['ards'],
  blurb: 'Plateau minus PEEP, and static respiratory system compliance.',
  inputs: [
    N('pplat', 'Plateau pressure', 'cmH2O', 5, 80, { hint: 'End-inspiratory hold, passive patient.' }),
    N('peep', 'Total PEEP', 'cmH2O', 0, 35),
    N('vt', 'Tidal volume (for compliance)', 'mL', 50, 2000, { req: false })
  ],
  compute: function (v) {
    var dp = r6(v.pplat - v.peep);
    if (dp <= 0) return { error: 'Plateau pressure must be higher than PEEP' };
    var lines = [], w = [];
    if (v.vt != null) lines.push('Static compliance ' + fmt(v.vt / dp, 0) + ' mL/cmH2O');
    else lines.push('Enter the tidal volume to get static compliance.');
    if (v.pplat > 30) w.push('Plateau pressure is above 30 cmH2O.');
    lines.push('Readings are not valid with active breathing effort.');
    return res('Driving pressure', fmt(dp, 0), 'cmH2O', dp >= 15 ? '15 cmH2O or more: associated with higher mortality in ARDS.' : 'Below 15 cmH2O.', dp >= 15 ? 'warn' : 'ok', lines, w);
  },
  formula: 'Driving pressure = plateau pressure - total PEEP. Static compliance = tidal volume / driving pressure.',
  refs: ['Amato MBP, Meade MO, Slutsky AS, et al. Driving pressure and survival in the acute respiratory distress syndrome. N Engl J Med 2015;372(8):747-55. PMID 25693014.'],
  reviewed: false },

{ id: 'rox', title: 'ROX index', groups: ['ards', 'pneumonia'],
  blurb: 'Predicts failure of high-flow nasal oxygen.',
  inputs: [
    N('spo2', 'SpO2', '%', 40, 100), N('fio2', 'FiO2', '%', 21, 100), N('rr', 'Respiratory rate', '/min', 5, 80),
    S('hr', 'Hours since starting high flow', [[2, '2'], [6, '6'], [12, '12']], { ui: 'seg', req: false })
  ],
  compute: function (v) {
    var x = r6(v.spo2 / (v.fio2 / 100) / v.rr), fail = v.hr ? { 2: 2.85, 6: 3.47, 12: 3.85 }[v.hr] : null, band;
    if (x >= 4.88) band = ['4.88 or more: lower risk of intubation.', 'ok'];
    else if (fail != null && x < fail) band = ['Below ' + fail + ' at ' + v.hr + ' hours: predicts high-flow failure.', 'bad'];
    else band = ['Indeterminate: reassess within 1 to 2 hours and look at the trend.', 'warn'];
    return res('ROX', fmt(x, 2), '', band[0], band[1], ['Derived in pneumonia with hypoxaemic respiratory failure.', 'Do not delay intubation on the index alone.'], []);
  },
  formula: 'ROX = (SpO2 / FiO2 as a fraction) / respiratory rate. Failure cut-offs: below 2.85 at 2 h, 3.47 at 6 h, 3.85 at 12 h.',
  refs: ['Roca O, Caralt B, Messika J, et al. An index combining respiratory rate and oxygenation to predict outcome of nasal high-flow therapy. Am J Respir Crit Care Med 2019;199(11):1368-1376. PMID 30576221, doi:10.1164/rccm.201803-0589OC.'],
  reviewed: false },

/* ==================================================================== Stroke, SAH, ICH */
{ id: 'nihss', title: 'NIH Stroke Scale', groups: ['stroke'],
  blurb: 'Neurological deficit in acute stroke, 0 to 42.',
  inputs: NIHSS.map(function (it) {
    return S(it[0], it[1], it[2].map(function (l, i) { return [i, i + ' - ' + l]; }).concat(it[3] ? [['un', 'Untestable (amputation, fusion, intubation)']] : []));
  }),
  compute: function (v) {
    var t = 0, un = [], pos = [];
    NIHSS.forEach(function (it) { var x = v[it[0]]; if (x === 'un') un.push(it[1]); else { t += x; if (x > 0) pos.push(it[1].split(' ')[0] + ' ' + x); } });
    var band = t === 0 ? ['No measurable deficit on the scale (posterior circulation strokes can score 0).', 'ok'] : t <= 4 ? ['1 to 4: minor.', 'ok'] : t <= 15 ? ['5 to 15: moderate.', 'warn'] : t <= 20 ? ['16 to 20: moderate to severe.', 'bad'] : ['21 to 42: severe.', 'bad'];
    var lines = [pos.length ? 'Items scored: ' + pos.join(', ') : 'No items scored'];
    if (un.length) lines.push('Untestable (not added): ' + un.join(', '));
    return res('NIHSS', t, '/ 42', band[0], band[1], lines, []);
  },
  formula: 'Sum of 15 items (1a to 11, limbs scored separately). Score what the patient does, not what you think they can do.',
  refs: ['Brott T, Adams HP Jr, Olinger CP, et al. Measurements of acute cerebral infarction: a clinical examination scale. Stroke 1989;20(7):864-70. PMID 2749846.'],
  reviewed: false },

{ id: 'aspects', title: 'ASPECTS', groups: ['stroke'],
  blurb: 'Early ischaemic change on CT in middle cerebral artery stroke, 10 to 0.',
  inputs: [['c', 'Caudate'], ['l', 'Lentiform nucleus'], ['ic', 'Internal capsule'], ['i', 'Insular ribbon'], ['m1', 'M1: anterior MCA cortex'], ['m2', 'M2: MCA cortex lateral to insula'], ['m3', 'M3: posterior MCA cortex'], ['m4', 'M4: anterior territory above M1'], ['m5', 'M5: lateral territory above M2'], ['m6', 'M6: posterior territory above M3']]
    .map(function (x, n) { return CHK(x[0], x[1], 1, { minus: true, sec: n === 0 ? 'Tick each region with early ischaemic change' : undefined }); }),
  compute: function (v) {
    var on = this.inputs.filter(function (i) { return v[i.k]; }), t = 10 - on.length;
    var band = t >= 8 ? ['8 to 10: small area of early change.', 'ok'] : t >= 6 ? ['6 to 7: associated with worse function and more haemorrhage than higher scores.', 'warn'] : ['5 or less: large ischaemic core.', 'bad'];
    return res('ASPECTS', t, '/ 10', band[0], band[1], [on.length ? 'Involved: ' + on.map(function (i) { return i.label; }).join('; ') : 'No region involved'], []);
  },
  formula: '10 minus one point for each of the 10 regions showing early ischaemic change (M1 to M3 at ganglionic level, M4 to M6 above).',
  refs: ['Barber PA, Demchuk AM, Zhang J, Buchan AM. Validity and reliability of a quantitative computed tomography score in predicting outcome of hyperacute stroke before thrombolytic therapy. Lancet 2000;355(9216):1670-4. PMID 10905241.'],
  reviewed: false },

{ id: 'mrs', title: 'Modified Rankin Scale', groups: ['stroke'],
  blurb: 'Global disability after stroke, 0 to 6.',
  inputs: [S('g', 'Best description', [[0, '0 - No symptoms'], [1, '1 - No significant disability despite symptoms; does all usual activities'], [2, '2 - Slight disability; looks after own affairs but not all previous activities'], [3, '3 - Moderate disability; needs some help but walks without assistance'], [4, '4 - Moderately severe; cannot walk or attend to bodily needs without help'], [5, '5 - Severe; bedridden, incontinent, needs constant care'], [6, '6 - Dead']])],
  compute: function (v) {
    var band = v.g <= 2 ? ['0 to 2: functionally independent, the usual "good outcome" in trials.', 'ok'] : v.g === 3 ? ['3: moderate disability.', 'warn'] : ['4 to 6: severe disability or death.', 'bad'];
    return res('mRS', v.g, '/ 6', band[0], band[1], ['Record the pre-stroke score as well: it affects treatment decisions.'], []);
  },
  formula: 'Single ordinal grade, 0 (no symptoms) to 6 (dead).',
  refs: ['van Swieten JC, Koudstaal PJ, Visser MC, Schouten HJ, van Gijn J. Interobserver agreement for the assessment of handicap in stroke patients. Stroke 1988;19(5):604-7. PMID 3363593.'],
  reviewed: false },

{ id: 'hunt-hess', title: 'Hunt and Hess grade', groups: ['sah'],
  blurb: 'Clinical grade of subarachnoid haemorrhage, I to V.',
  inputs: [
    S('g', 'Clinical state', [[1, 'I - Asymptomatic, or mild headache and slight neck stiffness'], [2, 'II - Moderate to severe headache, neck stiffness, no deficit except cranial nerve palsy'], [3, 'III - Drowsiness, confusion, or mild focal deficit'], [4, 'IV - Stupor, moderate to severe hemiparesis, possible early decerebrate rigidity'], [5, 'V - Deep coma, decerebrate rigidity, moribund']]),
    CHK('sys', 'Serious systemic disease, or severe vasospasm on angiography (original scale adds one grade)', 1)
  ],
  compute: function (v) {
    var g = Math.min(5, v.g + (v.sys ? 1 : 0)), r = ['I', 'II', 'III', 'IV', 'V'][g - 1];
    return res('Hunt and Hess', 'Grade ' + r, '', g <= 2 ? 'Good clinical grade.' : g === 3 ? 'Intermediate grade.' : 'Poor grade: higher mortality.', g <= 2 ? 'ok' : g === 3 ? 'warn' : 'bad',
      ['Grade after resuscitation and treatment of hydrocephalus as well as on arrival.'], []);
  },
  formula: 'Grade I to V by clinical state; one grade higher for serious systemic disease or severe angiographic vasospasm.',
  refs: ['Hunt WE, Hess RM. Surgical risk as related to time of intervention in the repair of intracranial aneurysms. J Neurosurg 1968;28(1):14-20. PMID 5635959.'],
  reviewed: false },

{ id: 'wfns', title: 'WFNS grade', groups: ['sah'],
  blurb: 'Subarachnoid haemorrhage grade from GCS and motor deficit.',
  inputs: [
    N('gcs', 'GCS total', '', 3, 15, { step: 1 }),
    S('md', 'Major focal motor deficit', [['n', 'No'], ['y', 'Yes']], { ui: 'seg' })
  ],
  compute: function (v) {
    if (v.gcs !== Math.round(v.gcs)) return { error: 'GCS must be a whole number' };
    if (v.gcs === 15 && v.md === 'y') return res('WFNS', 'Not defined', '', 'The scale does not define GCS 15 with a motor deficit; record both findings.', 'neu', [], []);
    var g = v.gcs === 15 ? 1 : v.gcs >= 13 ? (v.md === 'y' ? 3 : 2) : v.gcs >= 7 ? 4 : 5, r = ['I', 'II', 'III', 'IV', 'V'][g - 1];
    return res('WFNS', 'Grade ' + r, '', g <= 2 ? 'Good clinical grade.' : g === 3 ? 'Intermediate grade.' : 'Poor grade.', g <= 2 ? 'ok' : g === 3 ? 'warn' : 'bad', [], []);
  },
  formula: 'I: GCS 15, no motor deficit. II: 13 to 14, none. III: 13 to 14 with deficit. IV: 7 to 12. V: 3 to 6.',
  refs: ['Report of World Federation of Neurological Surgeons Committee on a Universal Subarachnoid Hemorrhage Grading Scale. J Neurosurg 1988;68(6):985-6. PMID 3131498.'],
  reviewed: false },

{ id: 'modified-fisher', noPts: true, title: 'Modified Fisher scale', groups: ['sah'],
  blurb: 'CT grade predicting symptomatic vasospasm, 0 to 4.',
  inputs: [
    S('sah', 'Cisternal subarachnoid blood', [['0', 'None'], ['thin', 'Thin'], ['thick', 'Thick']], { ui: 'seg' }),
    CHK('ivh', 'Intraventricular blood in both lateral ventricles', 1)
  ],
  compute: function (v) {
    var g = v.sah === 'thick' ? (v.ivh ? 4 : 3) : v.ivh ? 2 : v.sah === 'thin' ? 1 : 0;
    var text = ['Grade 0: no subarachnoid or intraventricular blood.', 'Grade 1: reference group (with grade 0) for vasospasm risk.', 'Grade 2: odds of symptomatic vasospasm about 1.6 times grade 0 to 1.', 'Grade 3: odds of symptomatic vasospasm about 1.6 times grade 0 to 1.', 'Grade 4: odds of symptomatic vasospasm about 2.2 times grade 0 to 1.'][g];
    var lines = v.sah === '0' && v.ivh ? ['Intraventricular blood without cisternal blood is counted as grade 2 here.'] : [];
    return res('Modified Fisher', 'Grade ' + g, '', text, g <= 1 ? 'ok' : g <= 3 ? 'warn' : 'bad', lines, []);
  },
  formula: '1: thin SAH, no IVH. 2: thin SAH with IVH. 3: thick SAH, no IVH. 4: thick SAH with IVH. IVH means blood in both lateral ventricles.',
  refs: ['Frontera JA, Claassen J, Schmidt JM, et al. Prediction of symptomatic vasospasm after subarachnoid hemorrhage: the modified Fisher scale. Neurosurgery 2006;59(1):21-7. PMID 16823296.'],
  reviewed: false },

{ id: 'ich-score', title: 'ICH score', groups: ['ich'],
  blurb: '30-day mortality grade for spontaneous intracerebral haemorrhage.',
  inputs: [
    S('gcs', 'GCS', [['a', '13 to 15'], ['b', '5 to 12'], ['c', '3 to 4']], { ui: 'seg' }),
    N('vol', 'Haematoma volume', 'mL', 0.1, 400, { hint: 'ABC/2: largest diameter A x perpendicular B x (slices with blood x slice thickness) C, in cm, divided by 2.' }),
    CHK('ivh', 'Intraventricular haemorrhage', 1), CHK('infra', 'Infratentorial origin', 1), CHK('age', 'Age 80 years or older', 1)
  ],
  compute: function (v) {
    var t = { a: 0, b: 1, c: 2 }[v.gcs] + (v.vol >= 30 ? 1 : 0) + (v.ivh ? 1 : 0) + (v.infra ? 1 : 0) + (v.age ? 1 : 0);
    var m = ['0%', '13%', '26%', '72%', '97%', '100%', 'not observed (expected near 100%)'][t];
    return res('ICH score', t, '/ 6', '30-day mortality in the derivation cohort: ' + m + '.', t === 0 ? 'ok' : t <= 2 ? 'warn' : 'bad',
      ['A small single-centre cohort: do not use the score alone to withdraw or limit care.'], []);
  },
  formula: 'GCS 3-4: 2, 5-12: 1, 13-15: 0. Volume &ge;30 mL: 1. Intraventricular blood: 1. Infratentorial: 1. Age &ge;80: 1.',
  refs: ['Hemphill JC 3rd, Bonovich DC, Besmertis L, Manley GT, Johnston SC. The ICH score: a simple, reliable grading scale for intracerebral hemorrhage. Stroke 2001;32(4):891-7. PMID 11283388, doi:10.1161/01.str.32.4.891.'],
  reviewed: false },

/* ==================================================================== Electrolytes */
{ id: 'corrected-ca', title: 'Calcium corrected for albumin', groups: ['electrolytes', 'pancreatitis'],
  blurb: 'Total calcium adjusted for low albumin.',
  inputs: [N('ca', 'Total calcium', 'mg/dL', 2, 20, { alt: CA }), N('alb', 'Albumin', 'g/dL', 0.5, 7, { alt: ALB })],
  compute: function (v) {
    var c = r6(v.ca + 0.8 * (4 - v.alb)), band;
    if (c < 8.5) band = ['Below 8.5 mg/dL after correction.', 'warn'];
    else if (c <= 10.5) band = ['Within 8.5 to 10.5 mg/dL after correction.', 'ok'];
    else band = ['Above 10.5 mg/dL after correction.', 'warn'];
    return res('Corrected calcium', fmt(c, 1), 'mg/dL', band[0], band[1], [fmt(c / 4.008, 2) + ' mmol/L'],
      ['Albumin correction is unreliable in critical illness: measure ionised calcium.']);
  },
  formula: 'Corrected Ca (mg/dL) = measured Ca + 0.8 x (4.0 - albumin g/dL). Ca mmol/L x 4.008 = mg/dL.',
  refs: ['Payne RB, Little AJ, Williams RB, Milner JR. Interpretation of serum calcium in patients with abnormal serum proteins. Br Med J 1973;4(5893):643-6. PMID 4758544 (the original adjustment used a factor of 1; 0.8 is the common later convention).'],
  reviewed: false },

{ id: 'na-limit', title: 'Sodium correction limit', groups: ['electrolytes'],
  blurb: 'How far a low sodium may safely have risen by now.',
  inputs: [
    N('start', 'Sodium when correction started', 'mmol/L', 80, 135),
    N('now', 'Current sodium', 'mmol/L', 80, 170),
    N('hrs', 'Hours since correction started', 'h', 0.5, 120),
    S('risk', 'Risk of osmotic demyelination', [['std', 'Standard'], ['high', 'High']], { ui: 'seg', hint: 'High: sodium 105 or below, hypokalaemia, alcohol use disorder, malnutrition, advanced liver disease.' })
  ],
  compute: function (v) {
    var days = Math.max(1, Math.ceil(v.hrs / 24 - 1e-9)), first = v.risk === 'high' ? 8 : 10, limit = first + 8 * (days - 1), rise = r6(v.now - v.start), band;
    if (rise > limit) band = ['Above the limit: stop sodium-raising therapy and consider re-lowering with expert help.', 'bad'];
    else if (rise >= 0.75 * limit) band = ['Close to the limit: recheck sodium soon and watch urine output.', 'warn'];
    else band = ['Within the limit.', 'ok'];
    return res('Rise so far', fmt(rise, 1), 'mmol/L', band[0], band[1],
      ['Limit by hour ' + days * 24 + ': ' + limit + ' mmol/L, a ceiling sodium of ' + fmt(v.start + limit, 0),
       'Limits are ceilings, not targets.'], []);
  },
  formula: 'Standard risk: 10 mmol/L in the first 24 h, then 8 per 24 h (European guideline). High risk: 8 mmol/L per 24 h (US expert panel).',
  refs: ['Spasovski G, Vanholder R, Allolio B, et al. Clinical practice guideline on diagnosis and treatment of hyponatraemia. Eur J Endocrinol 2014;170(3):G1-47. PMID 24569125, doi:10.1530/EJE-13-1020.',
         'Verbalis JG, Goldsmith SR, Greenberg A, et al. Diagnosis, evaluation, and treatment of hyponatremia: expert panel recommendations. Am J Med 2013;126(10 Suppl 1):S1-42. PMID 24074529.'],
  reviewed: false },

{ id: 'fena', title: 'Fractional excretion of sodium (FENa)', groups: ['renal'],
  blurb: 'Separates sodium-avid from tubular causes of oliguric AKI.',
  inputs: [
    N('una', 'Urine sodium', 'mmol/L', 1, 300), N('pna', 'Plasma sodium', 'mmol/L', 90, 200),
    N('ucr', 'Urine creatinine', 'mg/dL', 1, 600, { alt: CREAT }), N('pcr', 'Plasma creatinine', 'mg/dL', 0.1, 25, { alt: CREAT })
  ],
  compute: function (v) {
    var f = r6(v.una * v.pcr / (v.pna * v.ucr) * 100), band;
    if (f < 1) band = ['Below 1%: sodium-avid state, such as reduced kidney perfusion.', 'neu'];
    else if (f <= 2) band = ['1 to 2%: indeterminate.', 'neu'];
    else band = ['Above 2%: suggests tubular injury.', 'warn'];
    return res('FENa', fmt(f, 2), '%', band[0], band[1], ['Unreliable with diuretics (consider fractional excretion of urea), CKD, sepsis and contrast injury.'], []);
  },
  formula: 'FENa = (urine Na x plasma creatinine) / (plasma Na x urine creatinine) x 100.',
  refs: ['Espinel CH. The FENa test. Use in the differential diagnosis of acute renal failure. JAMA 1976;236(6):579-81. PMID 947239.'],
  reviewed: false },

/* ==================================================================== AKI & renal */
{ id: 'kdigo', noPts: true, title: 'KDIGO AKI stage', groups: ['renal'],
  blurb: 'Stage of acute kidney injury from creatinine and urine output.',
  inputs: [
    N('base', 'Baseline creatinine', 'mg/dL', 0.1, 20, { alt: CREAT }),
    N('cur', 'Current creatinine', 'mg/dL', 0.1, 25, { alt: CREAT }),
    S('win', 'Time over which it rose', [['48h', 'Within 48 h'], ['7d', 'Within 7 days'], ['old', 'Longer or unknown']], { ui: 'seg' }),
    S('uo', 'Urine output', [[0, '0.5 mL/kg/h or more (or not measured)'], [1, 'Below 0.5 mL/kg/h for 6 to 12 hours'], [2, 'Below 0.5 mL/kg/h for 12 hours or more'], [3, 'Below 0.3 mL/kg/h for 24 hours or more, or anuria for 12 hours or more']]),
    CHK('rrt', 'Renal replacement therapy started', 1)
  ],
  compute: function (v) {
    var ratio = r6(v.cur / v.base), rise = r6(v.cur - v.base), cs = 0;
    var aki = (ratio >= 1.5 && v.win !== 'old') || (rise >= 0.3 && v.win === '48h');
    if (aki) cs = (ratio >= 3 || v.cur >= 4) ? 3 : ratio >= 2 ? 2 : 1;
    var s = v.rrt ? 3 : Math.max(cs, v.uo), w = [];
    if (v.win === 'old' && ratio >= 1.5) w.push('A rise of unknown timing is not counted: judge whether it is acute.');
    return res('KDIGO AKI', s ? 'Stage ' + s : 'Criteria not met', '', s ? 'Stage is set by the worse of creatinine and urine output.' : 'No AKI by these values.', s === 0 ? 'ok' : s === 1 ? 'warn' : 'bad',
      ['Creatinine ' + fmt(ratio, 2) + ' x baseline (change ' + (rise >= 0 ? '+' : '') + fmt(rise, 2) + ' mg/dL): creatinine stage ' + cs + ', urine stage ' + v.uo], w);
  },
  formula: 'AKI: creatinine rise &ge;0.3 mg/dL within 48 h, or &ge;1.5 x baseline within 7 days, or urine output &lt;0.5 mL/kg/h for 6 h.<br>Stage 1: 1.5-1.9 x or +0.3. Stage 2: 2.0-2.9 x. Stage 3: 3 x, or creatinine &ge;4.0 mg/dL, or renal replacement therapy.',
  refs: ['Kellum JA, Lameire N, KDIGO AKI Guideline Work Group. Diagnosis, evaluation, and management of acute kidney injury: a KDIGO summary (Part 1). Crit Care 2013;17(1):204. PMID 23394211.'],
  reviewed: false },

{ id: 'body-weight', title: 'Ideal and adjusted body weight', groups: ['renal', 'dosing'],
  blurb: 'Devine ideal weight, adjusted weight and BMI for dosing.',
  inputs: [
    N('ht', 'Height', 'cm', 120, 230, { alt: INCH }),
    S('sex', 'Sex', [['m', 'Male'], ['f', 'Female']], { ui: 'seg' }),
    N('wt', 'Actual weight (optional)', 'kg', 20, 400, { req: false, alt: LB })
  ],
  compute: function (v) {
    var inches = r6(v.ht / 2.54), ibw = r6((v.sex === 'm' ? 50 : 45.5) + 2.3 * (inches - 60)), lines = [], w = [];
    if (inches < 60) w.push('The Devine formula was not built for heights below 60 inches (152 cm).');
    if (v.wt != null) {
      lines.push('Adjusted body weight ' + (v.wt > ibw ? fmt(ibw + 0.4 * (v.wt - ibw), 1) + ' kg' : 'not used (actual weight is at or below ideal)'));
      lines.push('Actual weight is ' + fmt(v.wt / ibw * 100, 0) + '% of ideal', 'BMI ' + fmt(v.wt / Math.pow(v.ht / 100, 2), 1) + ' kg/m2');
    }
    return res('Ideal body weight', fmt(ibw, 1), 'kg', 'Which weight to dose on is drug-specific: check the product information.', 'neu', lines, w);
  },
  formula: 'Ideal (Devine): male 50 kg, female 45.5 kg, plus 2.3 kg per inch over 60 inches. Adjusted = ideal + 0.4 x (actual - ideal).',
  refs: ['Pai MP, Paladino JA. The origin of the "ideal" body weight equations. Ann Pharmacother 2000;34(9):1066-9. PMID 10981254.'],
  reviewed: false },

/* ==================================================================== Liver */
{ id: 'meld', noPts: true, title: 'MELD 3.0, MELD-Na and MELD', groups: ['cld', 'alf'],
  blurb: 'Short-term mortality risk in end-stage liver disease.',
  inputs: [
    N('bili', 'Total bilirubin', 'mg/dL', 0.1, 80, { alt: BILI }), N('inr', 'INR', '', 0.5, 20), N('cr', 'Creatinine', 'mg/dL', 0.1, 25, { alt: CREAT }),
    N('na', 'Sodium', 'mmol/L', 90, 180), N('alb', 'Albumin', 'g/dL', 0.5, 7, { alt: ALB }),
    S('sex', 'Sex', [['m', 'Male'], ['f', 'Female']], { ui: 'seg' }),
    CHK('hd', 'Dialysis twice or more, or 24 h of continuous haemodiafiltration, in the past week', 1)
  ],
  compute: function (v) {
    var b = Math.max(1, v.bili), i = Math.max(1, v.inr), c0 = Math.max(1, v.cr);
    var na = Math.min(137, Math.max(125, v.na)), al = Math.min(3.5, Math.max(1.5, v.alb));
    var c4 = v.hd ? 4 : Math.min(4, c0), c3 = v.hd ? 3 : Math.min(3, c0), ln = Math.log;
    var meld = Math.round(9.57 * ln(c4) + 3.78 * ln(b) + 11.2 * ln(i) + 6.43);
    var mna = meld > 11 ? Math.round(meld + 1.32 * (137 - na) - 0.033 * meld * (137 - na)) : meld;
    var m3 = Math.round((v.sex === 'f' ? 1.33 : 0) + 4.56 * ln(b) + 0.82 * (137 - na) - 0.24 * (137 - na) * ln(b) + 9.09 * ln(i) + 11.14 * ln(c3) + 1.85 * (3.5 - al) - 1.83 * (3.5 - al) * ln(c3) + 6);
    var lines = ['MELD-Na ' + mna + ', MELD ' + meld, 'MELD-Na adds sodium only when MELD is above 11.'];
    if (m3 > 40 || mna > 40 || meld > 40) lines.push('US organ allocation caps these scores at 40.');
    return res('MELD 3.0', m3, '', 'Higher scores mean higher 90-day mortality without transplant.', m3 < 15 ? 'neu' : m3 < 30 ? 'warn' : 'bad', lines, []);
  },
  formula: 'MELD = 9.57 ln(creatinine) + 3.78 ln(bilirubin) + 11.2 ln(INR) + 6.43. MELD-Na = MELD + 1.32 (137 - Na) - 0.033 MELD (137 - Na).<br>MELD 3.0 = 1.33 (female) + 4.56 ln(bili) + 0.82 (137 - Na) - 0.24 (137 - Na) ln(bili) + 9.09 ln(INR) + 11.14 ln(creat) + 1.85 (3.5 - alb) - 1.83 (3.5 - alb) ln(creat) + 6.<br>Values below 1.0 count as 1.0; Na kept within 125 to 137, albumin 1.5 to 3.5; creatinine capped at 4 (MELD) or 3 (MELD 3.0).',
  refs: ['Kim WR, Mannalithara A, Heimbach JK, et al. MELD 3.0: The Model for End-Stage Liver Disease Updated for the Modern Era. Gastroenterology 2021;161(6):1887-1895. PMID 34481845, doi:10.1053/j.gastro.2021.08.050.'],
  reviewed: false },

{ id: 'saag', title: 'Serum-ascites albumin gradient (SAAG)', groups: ['cld'],
  blurb: 'Is ascites due to portal hypertension?',
  inputs: [N('s', 'Serum albumin', 'g/dL', 0.3, 7, { alt: ALB }), N('a', 'Ascitic fluid albumin', 'g/dL', 0, 6, { alt: ALB })],
  compute: function (v) {
    var g = r6(v.s - v.a);
    return res('SAAG', fmt(g, 1), 'g/dL', g >= 1.1 ? '1.1 or more: portal hypertension (cirrhosis, heart failure, hepatic vein block).' : 'Below 1.1: not from portal hypertension (cancer, tuberculosis, pancreatic, nephrotic).', g >= 1.1 ? 'warn' : 'neu',
      ['Take both samples on the same day.'], []);
  },
  formula: 'SAAG = serum albumin - ascitic fluid albumin.',
  refs: ['Runyon BA, Montano AA, Akriviadis EA, et al. The serum-ascites albumin gradient is superior to the exudate-transudate concept in the differential diagnosis of ascites. Ann Intern Med 1992;117(3):215-20. PMID 1616215.'],
  reviewed: false },

{ id: 'maddrey', title: 'Maddrey discriminant function', groups: ['cld'],
  blurb: 'Severity of alcohol-related hepatitis.',
  inputs: [N('pt', 'Prothrombin time', 's', 8, 150), N('ctl', 'Control prothrombin time', 's', 8, 20), N('bili', 'Total bilirubin', 'mg/dL', 0.1, 80, { alt: BILI })],
  compute: function (v) {
    var d = r6(4.6 * (v.pt - v.ctl) + v.bili);
    return res('Discriminant function', fmt(d, 1), '', d >= 32 ? '32 or more: severe disease with high short-term mortality; assess for corticosteroids and contraindications.' : 'Below 32: non-severe by this score.', d >= 32 ? 'bad' : 'ok', [], []);
  },
  formula: 'DF = 4.6 x (prothrombin time - control) + bilirubin (mg/dL).',
  refs: ['Maddrey WC, Boitnott JK, Bedine MS, et al. Corticosteroid therapy of alcoholic hepatitis. Gastroenterology 1978;75(2):193-9. PMID 352788.',
         'Carithers RL Jr, Herlong HF, Diehl AM, et al. Methylprednisolone therapy in patients with severe alcoholic hepatitis. Ann Intern Med 1989;110(9):685-90. PMID 2648927.'],
  reviewed: false },

{ id: 'kings', noPts: true, title: "King's College criteria", groups: ['alf'],
  blurb: 'Poor prognosis in acute liver failure: when to refer for transplant.',
  inputs: [
    S('cause', 'Cause', [['p', 'Paracetamol'], ['n', 'Not paracetamol']], { ui: 'seg' }),
    CHK('ph', 'Arterial pH below 7.3 after fluid resuscitation', 1, { when: isP, sec: 'Either this alone' }),
    CHK('pinr', 'INR above 6.5', 1, { when: isP, sec: 'Or all three of these' }),
    CHK('pcr', 'Creatinine above 3.4 mg/dL (300 umol/L)', 1, { when: isP }),
    CHK('phe', 'Encephalopathy grade III or IV', 1, { when: isP }),
    CHK('ninr', 'INR above 6.5', 1, { when: isN, sec: 'Either this alone (with encephalopathy)' }),
    CHK('nage', 'Age below 10 or above 40 years', 1, { when: isN, sec: 'Or any three of these' }),
    CHK('net', 'Unfavourable cause: non-A non-B (indeterminate) hepatitis, halothane, or drug reaction', 1, { when: isN }),
    CHK('njau', 'Jaundice to encephalopathy longer than 7 days', 1, { when: isN }),
    CHK('ninr2', 'INR above 3.5', 1, { when: isN }),
    CHK('nbil', 'Bilirubin above 17.4 mg/dL (300 umol/L)', 1, { when: isN })
  ],
  compute: function (v) {
    var met, lines = [];
    if (v.cause === 'p') { var three = (v.pinr ? 1 : 0) + (v.pcr ? 1 : 0) + (v.phe ? 1 : 0); met = v.ph || three === 3; lines.push('pH criterion ' + (v.ph ? 'met' : 'not met') + '; ' + three + ' of 3 combined features'); }
    else { var n = ['nage', 'net', 'njau', 'ninr2', 'nbil'].filter(function (k) { return v[k]; }).length; met = v.ninr || n >= 3; lines.push('INR above 6.5 ' + (v.ninr ? 'present' : 'absent') + '; ' + n + ' of 5 other features'); }
    lines.push('Specific but not sensitive: a patient can do badly without meeting them. Repeat often and discuss early with a transplant centre.');
    return res("King's College criteria", met ? 'Met' : 'Not met', '', met ? 'Poor prognosis without transplant: urgent transplant referral.' : 'Not met at present.', met ? 'bad' : 'warn', lines, []);
  },
  formula: 'Paracetamol: pH &lt;7.3, or INR &gt;6.5 with creatinine &gt;3.4 mg/dL and grade III-IV encephalopathy.<br>Other causes: INR &gt;6.5, or three of: age &lt;10 or &gt;40, unfavourable cause, jaundice to encephalopathy &gt;7 days, INR &gt;3.5, bilirubin &gt;17.4 mg/dL.',
  refs: ["O'Grady JG, Alexander GJ, Hayllar KM, Williams R. Early indicators of prognosis in fulminant hepatic failure. Gastroenterology 1989;97(2):439-45. PMID 2490426."],
  reviewed: false },

/* ==================================================================== Pancreatitis */
{ id: 'ranson', title: 'Ranson criteria', groups: ['pancreatitis'],
  blurb: 'Severity of acute pancreatitis at admission and 48 hours.',
  inputs: [S('type', 'Cause', [['ng', 'Not gallstone'], ['gs', 'Gallstone']], { ui: 'seg' })].concat(
    RANSON.map(function (r) { return CHK(r[0], r[2], 1, { when: r[1] === 'gs' ? isGs : isNg, sec: r[3] }); })),
  compute: function (v) {
    var n = 0, adm = 0;
    RANSON.forEach(function (r) { if (v[r[0]]) { n++; if (r[0].indexOf('_a') > 0) adm++; } });
    var total = v.type === 'gs' ? 10 : 11;
    return res('Ranson', n, '/ ' + total, n >= 3 ? '3 or more: predicts severe pancreatitis.' : '2 or fewer: severe disease less likely.', n >= 3 ? 'bad' : 'ok',
      ['At admission ' + adm + ', by 48 hours ' + (n - adm), 'The score is complete only at 48 hours.'], []);
  },
  formula: 'One point per criterion; admission and 48-hour items. Gallstone pancreatitis uses its own thresholds and omits PaO2.',
  refs: ['Ranson JH, Rifkind KM, Roses DF, Fink SD, Eng K, Spencer FC. Prognostic signs and the role of operative management in acute pancreatitis. Surg Gynecol Obstet 1974;139(1):69-81. PMID 4834279.',
         'Ranson JH. Etiological and prognostic factors in human acute pancreatitis: a review. Am J Gastroenterol 1982;77(9):633-8. PMID 7051819 (usually cited for the gallstone thresholds).'],
  reviewed: false },

{ id: 'atlanta', noPts: true, title: 'Revised Atlanta severity', groups: ['pancreatitis'],
  blurb: 'Mild, moderately severe or severe acute pancreatitis.',
  inputs: [
    S('of', 'Organ failure (modified Marshall score 2 or more)', [['none', 'None'], ['trans', 'Under 48 h'], ['pers', 'Over 48 h']], { ui: 'seg', hint: 'Score 2 or more: PaO2/FiO2 300 or less, creatinine 1.9 mg/dL or more, or systolic BP below 90 not responding to fluid.' }),
    CHK('local', 'Local complication (acute fluid collection, necrosis, pseudocyst, walled-off necrosis)', 1),
    CHK('syst', 'Systemic complication (worsening of a pre-existing disease such as COPD or coronary disease)', 1)
  ],
  compute: function (v) {
    var g = v.of === 'pers' ? 2 : (v.of === 'trans' || v.local || v.syst) ? 1 : 0;
    return res('Atlanta class', ['Mild', 'Moderately severe', 'Severe'][g], '', ['No organ failure and no local or systemic complication.', 'Transient organ failure, or a local or systemic complication, without persistent organ failure.', 'Persistent organ failure (more than 48 hours).'][g], ['ok', 'warn', 'bad'][g], ['The class can only be fixed after 48 hours.'], []);
  },
  formula: 'Mild: no organ failure or complications. Moderately severe: organ failure under 48 h and/or complications. Severe: organ failure over 48 h.',
  refs: ['Banks PA, Bollen TL, Dervenis C, et al. Classification of acute pancreatitis - 2012: revision of the Atlanta classification and definitions by international consensus. Gut 2013;62(1):102-11. PMID 23100216.'],
  reviewed: false },

/* ==================================================================== VTE, AF, pneumonia */
{ id: 'wells-pe', title: 'Wells score for PE', groups: ['vte'],
  blurb: 'Pre-test probability of pulmonary embolism.',
  inputs: [
    CHK('dvt', 'Clinical signs of DVT', 3), CHK('alt', 'PE is the most likely diagnosis', 3), CHK('hr', 'Heart rate above 100', 1.5),
    CHK('immob', 'Immobilised 3 days or more, or surgery in the past 4 weeks', 1.5), CHK('prev', 'Previous DVT or PE', 1.5), CHK('haem', 'Haemoptysis', 1), CHK('ca', 'Cancer (treated within 6 months, or palliative)', 1)
  ],
  compute: function (v) {
    var t = points(this.inputs, v), tier = t < 2 ? 'low' : t <= 6 ? 'moderate' : 'high';
    return res('Wells PE', String(t), 'points', t > 4 ? 'PE likely (above 4): imaging.' : 'PE unlikely (4 or less): a D-dimer can help rule it out.', t > 4 ? 'warn' : 'ok',
      ['Three-level reading: ' + tier + ' probability', 'Not validated for ventilated or unstable ICU patients.'], []);
  },
  formula: 'DVT signs 3; PE most likely 3; heart rate &gt;100 1.5; immobility or surgery 1.5; previous VTE 1.5; haemoptysis 1; cancer 1. Above 4: PE likely.',
  refs: ['Wells PS, Anderson DR, Rodger M, et al. Derivation of a simple clinical model to categorize patients probability of pulmonary embolism. Thromb Haemost 2000;83(3):416-20. PMID 10744147.'],
  reviewed: false },

{ id: 'wells-dvt', title: 'Wells score for DVT', groups: ['vte'],
  blurb: 'Pre-test probability of deep vein thrombosis.',
  inputs: [
    CHK('ca', 'Active cancer (treatment within 6 months, or palliative)', 1), CHK('par', 'Paralysis, paresis or recent plaster immobilisation of a leg', 1),
    CHK('bed', 'Bedridden 3 days or more, or major surgery within 12 weeks', 1), CHK('tend', 'Tenderness along the deep veins', 1), CHK('whole', 'Entire leg swollen', 1),
    CHK('calf', 'Calf swelling 3 cm or more than the other leg', 1), CHK('pit', 'Pitting oedema confined to the symptomatic leg', 1), CHK('coll', 'Collateral superficial veins (not varicose)', 1),
    CHK('prev', 'Previously documented DVT', 1), CHK('alt', 'An alternative diagnosis is at least as likely', 2, { minus: true })
  ],
  compute: function (v) {
    var t = points(this.inputs, v);
    return res('Wells DVT', t, 'points', t >= 2 ? 'DVT likely (2 or more): ultrasound.' : 'DVT unlikely (below 2): a D-dimer can help rule it out.', t >= 2 ? 'warn' : 'ok', ['Derived in outpatients, not in ICU patients.'], []);
  },
  formula: 'One point for each of nine features; minus 2 if another diagnosis is at least as likely. 2 or more: DVT likely.',
  refs: ['Wells PS, Anderson DR, Rodger M, et al. Evaluation of D-dimer in the diagnosis of suspected deep-vein thrombosis. N Engl J Med 2003;349(13):1227-35. PMID 14507948.'],
  reviewed: false },

{ id: 'spesi', title: 'sPESI (simplified PE severity)', groups: ['vte'],
  blurb: '30-day mortality risk in confirmed pulmonary embolism.',
  inputs: [
    CHK('age', 'Age above 80 years', 1), CHK('ca', 'Cancer', 1), CHK('cp', 'Chronic heart failure or chronic lung disease', 1),
    CHK('hr', 'Heart rate 110 or more', 1), CHK('sbp', 'Systolic blood pressure below 100 mmHg', 1), CHK('sat', 'Oxygen saturation below 90%', 1)
  ],
  compute: function (v) {
    var t = points(this.inputs, v);
    return res('sPESI', t, '/ 6', t === 0 ? '0: low risk (30-day mortality about 1%).' : '1 or more: higher risk (30-day mortality about 11%).', t === 0 ? 'ok' : 'warn',
      ['Also assess right ventricle and troponin; haemodynamic instability means high-risk PE whatever the score.'], []);
  },
  formula: 'One point each: age &gt;80, cancer, chronic cardiopulmonary disease, heart rate &ge;110, systolic BP &lt;100, saturation &lt;90%.',
  refs: ['Jimenez D, Aujesky D, Moores L, et al. Simplification of the pulmonary embolism severity index for prognostication in patients with acute symptomatic pulmonary embolism. Arch Intern Med 2010;170(15):1383-9. PMID 20696966.'],
  reviewed: false },

{ id: 'chads-vasc', title: 'CHA2DS2-VASc', groups: ['af'],
  blurb: 'Stroke risk in atrial fibrillation.',
  inputs: [
    S('age', 'Age', [[0, 'Below 65'], [1, '65 to 74'], [2, '75 or over']], { ui: 'seg' }),
    S('sex', 'Sex', [['m', 'Male'], ['f', 'Female']], { ui: 'seg' }),
    CHK('chf', 'Heart failure or LV dysfunction', 1), CHK('htn', 'Hypertension', 1), CHK('dm', 'Diabetes', 1),
    CHK('stroke', 'Previous stroke, TIA or thromboembolism', 2), CHK('vasc', 'Vascular disease (previous MI, peripheral arterial disease, aortic plaque)', 1)
  ],
  compute: function (v) {
    var va = v.age + points(this.inputs, v), t = va + (v.sex === 'f' ? 1 : 0);
    var band = va === 0 ? ['Low risk: no risk factor other than sex.', 'ok'] : va === 1 ? ['One risk factor: consider anticoagulation.', 'warn'] : ['Two or more risk factors: anticoagulation recommended unless contraindicated.', 'bad'];
    return res('CHA2DS2-VASc', t, '/ 9', band[0], band[1], ['CHA2DS2-VA (2024 ESC, without the sex point) = ' + va, 'New-onset AF in critical illness is a different situation: the score was not derived there.'], []);
  },
  formula: 'CHF 1, hypertension 1, age 75+ 2, diabetes 1, stroke 2, vascular disease 1, age 65-74 1, female 1.',
  refs: ['Lip GYH, Nieuwlaat R, Pisters R, Lane DA, Crijns HJGM. Refining clinical risk stratification for predicting stroke and thromboembolism in atrial fibrillation using a novel risk factor-based approach. Chest 2010;137(2):263-72. PMID 19762550.',
         'Van Gelder IC, Rienstra M, Bunting KV, et al. 2024 ESC Guidelines for the management of atrial fibrillation. Eur Heart J 2024;45(36):3314-3414. PMID 39210723.'],
  reviewed: false },

{ id: 'has-bled', title: 'HAS-BLED', groups: ['af'],
  blurb: 'Bleeding risk on anticoagulation in atrial fibrillation.',
  inputs: [
    CHK('h', 'Uncontrolled hypertension (systolic above 160 mmHg)', 1), CHK('ren', 'Abnormal renal function (dialysis, transplant, creatinine 2.26 mg/dL or more)', 1), CHK('liv', 'Abnormal liver function (cirrhosis, or bilirubin >2x with enzymes >3x normal)', 1),
    CHK('s', 'Previous stroke', 1), CHK('b', 'Bleeding history or predisposition', 1), CHK('l', 'Labile INR (on a vitamin K antagonist)', 1),
    CHK('e', 'Age above 65 years', 1), CHK('drug', 'Antiplatelet drugs or NSAIDs', 1), CHK('alc', 'Alcohol, 8 or more drinks a week', 1)
  ],
  compute: function (v) {
    var t = points(this.inputs, v);
    return res('HAS-BLED', t, '/ 9', t >= 3 ? '3 or more: high bleeding risk. Correct what can be changed and follow up closely.' : t >= 1 ? '1 to 2: moderate bleeding risk.' : '0: low bleeding risk.', t >= 3 ? 'bad' : t >= 1 ? 'warn' : 'ok',
      ['A high score is not on its own a reason to withhold anticoagulation.'], []);
  },
  formula: 'One point each: hypertension, renal, liver, stroke, bleeding, labile INR, elderly, drugs, alcohol.',
  refs: ['Pisters R, Lane DA, Nieuwlaat R, et al. A novel user-friendly score (HAS-BLED) to assess 1-year risk of major bleeding in patients with atrial fibrillation: the Euro Heart Survey. Chest 2010;138(5):1093-100. PMID 20299623.'],
  reviewed: false },

{ id: 'curb65', title: 'CURB-65', groups: ['pneumonia'],
  blurb: 'Severity of community-acquired pneumonia.',
  inputs: [
    CHK('c', 'New confusion', 1), CHK('u', 'Urea above 7 mmol/L (BUN above 19 mg/dL)', 1), CHK('r', 'Respiratory rate 30/min or more', 1),
    CHK('b', 'Systolic below 90 mmHg or diastolic 60 mmHg or less', 1), CHK('a', 'Age 65 years or older', 1)
  ],
  compute: function (v) {
    var t = points(this.inputs, v);
    return res('CURB-65', t, '/ 5', t <= 1 ? '0 to 1: low mortality risk; home treatment may be suitable.' : t === 2 ? '2: intermediate risk; hospital treatment.' : '3 to 5: severe pneumonia; assess for critical care.', t <= 1 ? 'ok' : t === 2 ? 'warn' : 'bad',
      ['Does not capture hypoxaemia: check oxygenation separately.'], []);
  },
  formula: 'One point each: confusion, urea &gt;7 mmol/L, respiratory rate &ge;30, BP &lt;90 systolic or &le;60 diastolic, age &ge;65.',
  refs: ['Lim WS, van der Eerden MM, Laing R, et al. Defining community acquired pneumonia severity on presentation to hospital: an international derivation and validation study. Thorax 2003;58(5):377-82. PMID 12728155, doi:10.1136/thorax.58.5.377.'],
  reviewed: false },

/* ==================================================================== Burns & dosing */
{ id: 'parkland', title: 'Parkland formula (burns)', groups: ['burns'],
  blurb: 'Starting crystalloid volume in the first 24 hours after a burn.',
  inputs: [
    N('wt', 'Weight', 'kg', 3, 400, { alt: LB }),
    N('tbsa', 'Burn area (partial and full thickness)', '% TBSA', 1, 100),
    N('hrs', 'Hours since the burn (optional)', 'h', 0, 8, { req: false })
  ],
  compute: function (v) {
    var tot = r6(4 * v.wt * v.tbsa), half = tot / 2, w = [];
    var lines = ['First 8 h from the burn: ' + fmt(half, 0) + ' mL (' + fmt(half / 8, 0) + ' mL/h)', 'Next 16 h: ' + fmt(half, 0) + ' mL (' + fmt(half / 16, 0) + ' mL/h)'];
    if (v.hrs != null && v.hrs > 0 && v.hrs < 8) lines.push('If none has been given yet: ' + fmt(half / (8 - v.hrs), 0) + ' mL/h until hour 8');
    if (v.tbsa < 20) w.push('Formula-based resuscitation is usually for burns of about 20% TBSA or more.');
    lines.push('Lower starting volumes (2 to 4 mL/kg/%) are also accepted. Titrate to urine output, about 0.5 mL/kg/h in adults.');
    return res('24-hour volume', fmt(tot, 0), 'mL', "Ringer's lactate estimate: a starting point, not a fixed prescription.", 'neu', lines, w);
  },
  formula: '4 mL x weight (kg) x % TBSA burned; half in the first 8 hours from the time of the burn, half over the next 16. Exclude superficial (first-degree) burns.',
  refs: ['Baxter CR, Shires T. Physiological response to crystalloid resuscitation of severe burns. Ann N Y Acad Sci 1968;150(3):874-94. PMID 4973463.'],
  reviewed: false },

{ id: 'maintenance', title: 'Maintenance fluids (4-2-1)', groups: ['burns', 'dosing'],
  blurb: 'Holliday-Segar maintenance volume by weight.',
  inputs: [N('wt', 'Weight', 'kg', 2, 250, { alt: LB })],
  compute: function (v) {
    var a = Math.min(v.wt, 10), b = Math.min(Math.max(v.wt - 10, 0), 10), c = Math.max(v.wt - 20, 0);
    var h = r6(4 * a + 2 * b + c), d = r6(100 * a + 50 * b + 20 * c), w = [];
    if (v.wt > 70) w.push('In larger adults 4-2-1 gives more than usually needed.');
    return res('Hourly rate (4-2-1)', fmt(h, 0), 'mL/h', 'Derived in children: review daily against fluid balance and electrolytes.', 'neu',
      ['Daily volume (100/50/20): ' + fmt(d, 0) + ' mL', 'Adult guidance of 25 to 30 mL/kg/day: ' + fmt(25 * v.wt, 0) + ' to ' + fmt(30 * v.wt, 0) + ' mL'], w);
  },
  formula: '4 mL/kg/h for the first 10 kg, 2 for the next 10, 1 for each kg above 20. Daily: 100, 50 and 20 mL/kg.',
  refs: ['Holliday MA, Segar WE. The maintenance need for water in parenteral fluid therapy. Pediatrics 1957;19(5):823-32. PMID 13431307.'],
  reviewed: false },

{ id: 'infusion', title: 'Infusion rate: dose to mL/h', groups: ['dosing'],
  blurb: 'Converts mcg/kg/min and other doses to pump rate, and back.',
  inputs: [
    S('dir', 'Work out', [['rate', 'mL/h from dose'], ['dose', 'Dose from mL/h']], { ui: 'seg' }),
    S('unit', 'Dose unit', [['kgmin', 'mcg/kg/min'], ['min', 'mcg/min'], ['mgkgh', 'mg/kg/h']], { ui: 'seg' }),
    N('mg', 'Drug in the syringe or bag', 'mg', 0.001, 100000),
    N('ml', 'Total volume', 'mL', 1, 2000),
    N('wt', 'Weight', 'kg', 0.5, 400, { alt: LB, when: function (v) { return v.unit !== 'min'; } }),
    N('dose', 'Dose', '', 0.0001, 100000, { when: function (v) { return v.dir !== 'dose'; } }),
    N('rate', 'Pump rate', 'mL/h', 0.01, 2000, { when: function (v) { return v.dir === 'dose'; } })
  ],
  compute: function (v) {
    var conc = v.mg * 1000 / v.ml, perH = v.unit === 'kgmin' ? v.wt * 60 : v.unit === 'min' ? 60 : v.wt * 1000;
    var u = { kgmin: 'mcg/kg/min', min: 'mcg/min', mgkgh: 'mg/kg/h' }[v.unit];
    var lines = ['Concentration ' + fmt(conc, conc < 10 ? 2 : 1) + ' mcg/mL'];
    var note = 'Arithmetic only: no dose is recommended. Check the dose unit, the concentration and salt versus base.';
    if (v.dir === 'dose') {
      var d = v.rate * conc / perH;
      return res('Dose', fmt(d, d < 1 ? 3 : 2), u, note, 'neu', lines, []);
    }
    var r = v.dose * perH / conc, w = [];
    if (r > 200) w.push('A very high pump rate: check the units and the concentration.');
    return res('Pump rate', fmt(r, r < 10 ? 2 : 1), 'mL/h', note, 'neu', lines, w);
  },
  formula: 'mL/h = dose x weight x 60 / concentration (mcg/mL) for mcg/kg/min; without weight for mcg/min; dose x weight x 1000 / concentration for mg/kg/h.',
  refs: ['Unit arithmetic: concentration = drug amount / total volume; rate = dose delivered per hour / concentration.'],
  reviewed: false }
];

function byId(id) { for (var i = 0; i < CALCS.length; i++) if (CALCS[i].id === id) return CALCS[i]; return null; }
function groupLabel(id) { for (var i = 0; i < GROUPS.length; i++) if (GROUPS[i].id === id) return GROUPS[i].label; return id; }

/* run(calc, raw, units): raw[k] = text (num), option value as text (sel), boolean (chk); units[k] = 1 when the alternate unit is in use.
   Returns {state:'ok'|'missing'|'invalid', missing:[], invalid:[], res, inputs:[text]} */
function run(calc, raw, units) {
  raw = raw || {}; units = units || {};
  var v = {}, missing = [], invalid = [], shown = [], hidden = {};
  function num(x) { return String(Number(x.toPrecision(4))); }
  calc.inputs.forEach(function (i) {
    var r = raw[i.k], t = i.type || 'num';
    if (i.when && !i.when(v)) { hidden[i.k] = true; v[i.k] = t === 'chk' ? false : null; return; }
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
      v[i.k] = null; invalid.push(i.label + ' should be between ' + num(lo) + ' and ' + num(hi) + (u ? ' ' + u : ''));
      return;
    }
    v[i.k] = base; shown.push(i.label + ' ' + s + (u ? ' ' + u : ''));
  });
  if (invalid.length) return { state: 'invalid', missing: missing, invalid: invalid, res: null, inputs: shown, hidden: hidden };
  if (missing.length) return { state: 'missing', missing: missing, invalid: [], res: null, inputs: shown, hidden: hidden };
  var out = calc.compute(v);
  if (out.error) return { state: 'invalid', missing: [], invalid: [out.error], res: null, inputs: shown, hidden: hidden };
  return { state: 'ok', missing: [], invalid: [], res: out, inputs: shown, hidden: hidden };
}

var API = { GROUPS: GROUPS, CALCS: CALCS, byId: byId, groupLabel: groupLabel, run: run, fmt: fmt };
if (typeof module !== 'undefined' && module.exports) module.exports = API;
else root.HC_CALCS = API;
})(typeof window !== 'undefined' ? window : this);
