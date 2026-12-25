<!-- hcm-bundle: pr-haemo-flotrac | uid: 7xc274ge | rev: 2 | dialect: 1 -->
---
title: "FloTrac / Vigileo (now HemoSphere)"
h1: "FloTrac / Vigileo (now HemoSphere)"
subtitle: "Uncalibrated (auto-calibrated) arterial pulse-contour CO from any existing arterial line; Vigileo monitor replaced by EV1000 → HemoSphere (Edwards → BD)."
system: "Cardiac Output Monitors"
subtopic: "FloTrac - Vigileo (now HemoSphere)"
chips: ["B2", "Cardiac Output Monitors"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1204
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

100 Hz over 20 s · SVV <10–13% · CI 2.5–4.0 · SVI 33–47 · SVR 800–1200 · HPI alarm ≥85
:::

::: card gl2
#### Must-quote

Accuracy depends on vascular tone · OPTIMISE II 2024 · SSC 2026: insufficient evidence in septic shock
:::

::: card gl3
#### Classic trap

A CO jump after a vasopressor change may be the algorithm, not the patient
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

**SV ∝ pulse pressure**: the more blood ejected into the aorta, the more the pressure values spread around the mean.

::: formula
**SV = σAP × χ** · CO = HR × SV
:::

::: grid flow
::: card fs hd
Arterial waveform sampled at 100 Hz over 20 s (about 2000 points)
:::

::: card fs
**σAP** = standard deviation of those pressures around MAP (tracks pulse pressure)[^1]
:::

::: card fs
**χ (khi)** = scaling factor for vessel compliance and tone: demographics (age, sex, BSA; Langewouters' aortic compliance) + MAP + waveform **skewness, kurtosis**
:::

::: card fs go
SV = σAP × χ → CO = HR × SV, updated every 20 s
:::
:::

- **Skewness** (asymmetry of the wave) is used to adjust for vascular tone; **kurtosis** (peakedness) for differences between arterial sites.[^2]
- χ is updated every minute. Version 1.03 recalculated it only every 10 minutes; from 1.07 the window is 1 minute.[^1]
- No external calibration → "auto-calibrated". The price: when tone changes sharply, χ under-corrects for vasoconstriction and over-corrects for vasodilatation, so "CO" starts to follow blood pressure.[^2]
- Later software improved accuracy, mainly in normal and low-output states; dependence on vascular tone remains.[^3]

## 2 · Components {#components toc="2 Components"}

| Part | What it does |
| --- | --- |
| **FloTrac sensor** | Pressure transducer and flush set on an existing radial or femoral arterial catheter |
| Monitor | Vigileo (historic) → EV1000 → **HemoSphere** (same platform takes ClearSight finger cuff, ForeSight NIRS and Swan-Ganz modules) |
| Acumen sensor | Adds **Acumen HPI** (Hypotension Prediction Index), a machine-learning alarm for coming hypotension |
{: .fit}

| Output | What it tells you |
| --- | --- |
| CO / CI, SV / SVI | Flow |
| **SVV**, PPV | Fluid responsiveness in controlled ventilation |
| SVR | Afterload; needs CVP entered or linked: SVR = 80 × (MAP − CVP) ÷ CO |
| dP/dt | Upstroke slope of the arterial wave |
| Ea[dyn]{sub} | PPV ÷ SVV: how much arterial pressure is likely to rise with a given rise in SV |
| HPI | Likelihood that MAP will fall below 65 mmHg |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Peri-operative goal-directed therapy in high-risk surgery
- Trending CO and fluid responsiveness (SVV) when an A-line is already present
- Early shock monitoring where TPTD/PAC not justified
:::

::: card
#### Contraindications

- None specific to the sensor
- Those of arterial cannulation: local infection, poor distal circulation, no suitable artery
:::
:::

| Unreliable in | Why |
| --- | --- |
| Arrhythmias (AF) | SV differs beat to beat, so SVV is not interpretable |
| **IABP** | Balloon inflation reshapes the arterial wave |
| **Aortic regurgitation** | Diastolic run-off widens pulse pressure; forward flow is overstated |
| Aortic stenosis | Damped, slow upstroke does not reflect SV in the usual way |
| Severe vasoplegia (sepsis, liver failure, cirrhosis or transplant), high-dose vasopressors, rapid tone changes | χ cannot keep up with the tone[^2][^3] |
| Damped or under-damped line | σAP is measured from a false waveform |
| Children | Model built for adults |
{: .fit}

Balloon pumps and aortic regurgitation are also listed limits for LiDCO plus.[^5]
{: .small}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

1. Enter age, sex, height, weight (they set the compliance estimate).
2. Zero and level the sensor at the phlebostatic axis. A 10 cm level error shifts pressure by about 7 mmHg.
3. Run a fast-flush test: damping changes the very spread of pressure that SV is calculated from.

| Value | Typical adult range |
| --- | --- |
| CI | 2.5–4.0 L/min/m² |
| SVI | 33–47 mL/m² |
| SVR | 800–1200 dyn·s·cm⁻⁵ |
| SVV | **SVV <10–13%**; >13% → likely responsive, with "LIMITS" respected |
| HPI (0–100) | Alarm at **≥85** (high probability of MAP <65 within minutes) |
{: .fit}

- A meta-analysis of arterial-waveform studies (not FloTrac alone) found mean thresholds of 11.6 ± 1.9% for SVV and 12.5 ± 1.6% for PPV, only in controlled ventilation without spontaneous breaths.[^6]
- In preload-dependent ventilated patients, Ea[dyn]{sub} above 0.89 predicted a rise in MAP with fluid (25 patients).[^10]

::: figure svv-cycle alt="Arterial pressure beats rising and falling over two ventilator breaths, with the largest and smallest stroke volumes marked"
SVV (%) = (SVmax − SVmin) ÷ SVmean × 100: beats swing with each controlled breath, and a bigger swing suggests preload responsiveness.[^6]
<svg viewBox="0 0 420 204">
<path d="M14.0 112.0 L17.3 70.8 L19.9 45.5 L23.8 64.1 L27.7 84.1 L30.3 78.8 L34.3 88.1 L40.1 100.7 L46.7 112.0 L49.9 68.3 L52.5 41.5 L56.5 61.2 L60.4 82.4 L63.0 76.7 L66.9 86.6 L72.8 100.0 L79.3 112.0 L82.6 74.8 L85.2 51.9 L89.1 68.8 L93.1 86.8 L95.7 82.0 L99.6 90.4 L105.5 101.8 L112.0 112.0 L115.3 83.8 L117.9 66.5 L121.8 79.2 L125.7 92.9 L128.3 89.2 L132.3 95.6 L138.1 104.3 L144.7 112.0 L147.9 86.3 L150.5 70.5 L154.5 82.1 L158.4 94.6 L161.0 91.3 L164.9 97.1 L170.8 105.0 L177.3 112.0 L180.6 79.8 L183.2 60.1 L187.1 74.6 L191.1 90.2 L193.7 86.0 L197.6 93.3 L203.5 103.2 L210.0 112.0 L213.3 70.8 L215.9 45.5 L219.8 64.1 L223.7 84.1 L226.3 78.8 L230.3 88.1 L236.1 100.7 L242.7 112.0 L245.9 68.3 L248.5 41.5 L252.5 61.2 L256.4 82.4 L259.0 76.7 L262.9 86.6 L268.8 100.0 L275.3 112.0 L278.6 74.8 L281.2 51.9 L285.1 68.8 L289.1 86.8 L291.7 82.0 L295.6 90.4 L301.5 101.8 L308.0 112.0 L311.3 83.8 L313.9 66.5 L317.8 79.2 L321.7 92.9 L324.3 89.2 L328.3 95.6 L334.1 104.3 L340.7 112.0 L343.9 86.3 L346.5 70.5 L350.5 82.1 L354.4 94.6 L357.0 91.3 L360.9 97.1 L366.8 105.0 L373.3 112.0 L376.6 79.8 L379.2 60.1 L383.1 74.6 L387.1 90.2 L389.7 86.0 L393.6 93.3 L399.5 103.2 L406.0 112.0" fill="none" stroke="var(--red)" stroke-width="2" stroke-linejoin="round"/>
<line x1="230.5" y1="37.5" x2="266.5" y2="37.5" stroke="var(--blue)" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="248.5" y="31.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--blue)">SVmax</text>
<line x1="328.5" y1="66.5" x2="364.5" y2="66.5" stroke="var(--purple)" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="346.5" y="60.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--purple)">SVmin</text>
<text x="14" y="130" font-size="11" fill="var(--muted)">Arterial pressure</text>
<path d="M14.0 178.0 L16.0 172.7 L18.0 167.4 L20.0 162.1 L22.0 156.8 L24.0 152.0 L26.0 152.0 L28.0 152.0 L30.0 152.0 L32.0 152.0 L34.0 152.0 L36.0 152.0 L38.0 152.0 L40.0 152.0 L42.0 152.0 L44.0 152.0 L46.0 152.0 L48.0 152.0 L50.0 152.0 L52.0 152.0 L54.0 152.0 L56.0 152.0 L58.0 152.0 L60.0 152.0 L62.0 152.0 L64.0 152.0 L66.0 152.0 L68.0 152.0 L70.0 152.0 L72.0 152.0 L74.0 152.0 L76.0 152.0 L78.0 152.0 L80.0 152.0 L82.0 152.0 L84.0 152.0 L86.0 154.4 L88.0 157.7 L90.0 161.0 L92.0 164.3 L94.0 167.7 L96.0 171.0 L98.0 174.3 L100.0 177.6 L102.0 178.0 L104.0 178.0 L106.0 178.0 L108.0 178.0 L110.0 178.0 L112.0 178.0 L114.0 178.0 L116.0 178.0 L118.0 178.0 L120.0 178.0 L122.0 178.0 L124.0 178.0 L126.0 178.0 L128.0 178.0 L130.0 178.0 L132.0 178.0 L134.0 178.0 L136.0 178.0 L138.0 178.0 L140.0 178.0 L142.0 178.0 L144.0 178.0 L146.0 178.0 L148.0 178.0 L150.0 178.0 L152.0 178.0 L154.0 178.0 L156.0 178.0 L158.0 178.0 L160.0 178.0 L162.0 178.0 L164.0 178.0 L166.0 178.0 L168.0 178.0 L170.0 178.0 L172.0 178.0 L174.0 178.0 L176.0 178.0 L178.0 178.0 L180.0 178.0 L182.0 178.0 L184.0 178.0 L186.0 178.0 L188.0 178.0 L190.0 178.0 L192.0 178.0 L194.0 178.0 L196.0 178.0 L198.0 178.0 L200.0 178.0 L202.0 178.0 L204.0 178.0 L206.0 178.0 L208.0 178.0 L210.0 178.0 L212.0 172.7 L214.0 167.4 L216.0 162.1 L218.0 156.8 L220.0 152.0 L222.0 152.0 L224.0 152.0 L226.0 152.0 L228.0 152.0 L230.0 152.0 L232.0 152.0 L234.0 152.0 L236.0 152.0 L238.0 152.0 L240.0 152.0 L242.0 152.0 L244.0 152.0 L246.0 152.0 L248.0 152.0 L250.0 152.0 L252.0 152.0 L254.0 152.0 L256.0 152.0 L258.0 152.0 L260.0 152.0 L262.0 152.0 L264.0 152.0 L266.0 152.0 L268.0 152.0 L270.0 152.0 L272.0 152.0 L274.0 152.0 L276.0 152.0 L278.0 152.0 L280.0 152.0 L282.0 154.4 L284.0 157.7 L286.0 161.0 L288.0 164.3 L290.0 167.7 L292.0 171.0 L294.0 174.3 L296.0 177.6 L298.0 178.0 L300.0 178.0 L302.0 178.0 L304.0 178.0 L306.0 178.0 L308.0 178.0 L310.0 178.0 L312.0 178.0 L314.0 178.0 L316.0 178.0 L318.0 178.0 L320.0 178.0 L322.0 178.0 L324.0 178.0 L326.0 178.0 L328.0 178.0 L330.0 178.0 L332.0 178.0 L334.0 178.0 L336.0 178.0 L338.0 178.0 L340.0 178.0 L342.0 178.0 L344.0 178.0 L346.0 178.0 L348.0 178.0 L350.0 178.0 L352.0 178.0 L354.0 178.0 L356.0 178.0 L358.0 178.0 L360.0 178.0 L362.0 178.0 L364.0 178.0 L366.0 178.0 L368.0 178.0 L370.0 178.0 L372.0 178.0 L374.0 178.0 L376.0 178.0 L378.0 178.0 L380.0 178.0 L382.0 178.0 L384.0 178.0 L386.0 178.0 L388.0 178.0 L390.0 178.0 L392.0 178.0 L394.0 178.0 L396.0 178.0 L398.0 178.0 L400.0 178.0 L402.0 178.0 L404.0 178.0 L406.0 178.0" fill="none" stroke="var(--teal)" stroke-width="2"/>
<text x="14" y="198" font-size="11" fill="var(--muted)">Airway pressure: two controlled breaths</text>
</svg>
:::

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Likely cause | Action |
| --- | --- | --- |
| Sudden CO jump with a vasopressor change | χ lags or mis-corrects for tone | Read **trends** with care; confirm with echo |
| "Signal quality" warning | Damping problem, air bubble, kink | Fast-flush test, clear bubbles and kinks, repeat zero |
| Implausible SVV | Irregular rhythm, spontaneous breaths, low Vt, open chest, raised abdominal pressure | Check rhythm and ventilator; use passive leg raise or a tidal volume challenge |
| CO does not fit the patient | Wrong height or weight; poor waveform | Re-enter data; check the line |
| Very low SVR state | Algorithm out of its range | Switch to a calibrated device (TPTD) or PAC |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

The sensor adds no invasiveness of its own: the risks are those of the arterial line, plus **therapeutic complications** from acting on wrong numbers (fluid overload, inappropriate inotropes).

Radial cannulation, pooled from 19,617 cases (major complications under 1% across radial, femoral and axillary sites):[^11]

| Complication | Mean rate | Prevent → manage |
| --- | --- | --- |
| Haematoma (insertion, removal) | 14.4% | Ultrasound, fewest passes, firm pressure → compress, check distal perfusion |
| Temporary arterial occlusion | 19.7% (range 1.5–35%) | Small catheter, continuous flush, short duration → watch the hand; usually resolves |
| Permanent ischaemic damage | 0.09% | Check perfusion each shift → remove, urgent vascular review |
| Local infection | 0.72% | Asepsis, daily review → remove, culture |
| Sepsis | 0.13% | As above → remove, blood cultures, antibiotics |
| Pseudoaneurysm | 0.09% | Adequate pressure after removal → ultrasound, vascular referral |
{: .fit}

- Also guard against disconnection (rapid blood loss) and accidental intra-arterial drug injection: label the line and keep alarms on.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

Accuracy falls with changing vascular tone: **good for trending, weak for absolute values**, and even trending suffers when tone shifts.[^3] A percentage error of 30% or less against thermodilution is the usual bar.[^4]

| Study | What it showed | Take-home |
| --- | --- | --- |
| Slagt 2014, systematic review, 65 papers, 2234 patients[^3] | Error ≤30% with recent software mainly in normal and low-output states without large tone changes | Depends on the patient |
| Peyton 2010, meta-analysis[^4] | Pulse-contour devices pooled: percentage error 41.3% vs bolus thermodilution | Not interchangeable |
| **HYPE (Wijnberge, JAMA 2020)**, one centre, 68 randomised[^13] | HPI-guided care: less intra-operative hypotension (time-weighted 0.10 vs 0.44 mmHg) | Preliminary |
| Maheshwari, Anesthesiology 2020, pilot, 214 patients[^14] | No reduction in hypotension; half of alerts were not acted on | An alarm helps only if followed |
| **OPTIMISE II (BMJ 2024)**, 2498 older patients, major GI surgery[^15] | CO-guided fluid + low-dose inotrope: infection 23.2% vs 22.7%; cardiac events at 24 h 3.0% vs 1.7% | Not routine in unselected patients |
{: .fit}

- HPI's validation study (area under curve 0.95 at 15 minutes) was co-authored by the manufacturer's staff.[^12]
- **SSC 2026**: for adults with septic shock, insufficient evidence to make a recommendation on minimally invasive or non-invasive CO monitoring.[^16]

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask How does it get stroke volume from a radial line?
It takes the standard deviation of arterial pressure (**σAP**) over 20 s and multiplies it by **χ**, a factor for compliance and tone built from demographics, MAP, skewness and kurtosis. CO = HR × SV.[^1][^2]
:::

::: ask Why is no calibration needed, and what do you lose?
Compliance and tone are *estimated* instead of measured against an indicator. In vasodilatation, vasoconstriction or instability the estimate drifts from thermodilution, more so at a peripheral artery.[^2]
:::

::: ask CO rises sharply after you increase noradrenaline. Real?
Not necessarily. With a rise in tone the algorithm under-corrects, so calculated CO can follow blood pressure. Check with echo; if decisions depend on it, use a calibrated method.[^2]
:::

::: ask When is SVV not valid?
Remember **LIMITS**:[^7]

- **L**ow heart rate to respiratory rate ratio
- **I**rregular heart beats
- **M**echanical ventilation with low tidal volume
- **I**ncreased abdominal pressure
- **T**horax open
- **S**pontaneous breathing
:::

::: ask Ventilated at 6 mL/kg with SVV 8%. Is the patient unresponsive to fluid?
You cannot tell. Do a **tidal volume challenge**: raise Vt from 6 to 8 mL/kg predicted body weight for 1 minute. A rise in SVV of 2.5 points or more (PPV 3.5 points) predicted fluid responsiveness (ICU study, 20 patients).[^8]
:::

::: ask The patient is breathing spontaneously. What now?
**Passive leg raise** and watch CO, not pulse pressure. A rise in CO of about 10% predicts fluid responsiveness (pooled sensitivity 0.85, specificity 0.91).[^9]
:::

::: ask What is the Hypotension Prediction Index, and would you rely on it?
A machine-learning score (0–100) from waveform features, alarming at 85.[^12][^14] Trials disagree on whether it cuts hypotension,[^13][^14] and they measured hypotension, not patient outcomes. Treat it as a prompt to look for the cause.
:::

::: ask What is dynamic arterial elastance for?
Ea[dyn]{sub} = PPV ÷ SVV. In a fluid-responsive hypotensive patient, a high value suggests fluid will raise MAP; a low value suggests a vasopressor is needed to raise pressure.[^10]
:::

## References {#refs toc="Refs"}

::: refs
Prasser C, Bele S, Keyl C, et al. Evaluation of a new arterial pressure-based cardiac output device requiring no external calibration. BMC Anesthesiol 2007;7:9. PMID 17996086. [doi:10.1186/1471-2253-7-9](https://doi.org/10.1186/1471-2253-7-9)
Camporota L, Beale R. Pitfalls in haemodynamic monitoring based on the arterial pressure waveform. Crit Care 2010;14:124. PMID 20236463. [doi:10.1186/cc8845](https://doi.org/10.1186/cc8845)
Slagt C, Malagon I, Groeneveld ABJ. Systematic review of uncalibrated arterial pressure waveform analysis to determine cardiac output and stroke volume variation. Br J Anaesth 2014;112:626-37. PMID 24431387. [doi:10.1093/bja/aet429](https://doi.org/10.1093/bja/aet429)
Peyton PJ, Chong SW. Minimally invasive measurement of cardiac output during surgery and critical care: a meta-analysis of accuracy and precision. Anesthesiology 2010;113:1220-35. PMID 20881596. [doi:10.1097/ALN.0b013e3181ee3130](https://doi.org/10.1097/ALN.0b013e3181ee3130)
Pearse RM, Ikram K, Barry J. Equipment review: an appraisal of the LiDCO plus method of measuring cardiac output. Crit Care 2004;8:190-5. PMID 15153237. [doi:10.1186/cc2852](https://doi.org/10.1186/cc2852)
Marik PE, Cavallazzi R, Vasu T, et al. Dynamic changes in arterial waveform derived variables and fluid responsiveness in mechanically ventilated patients: a systematic review. Crit Care Med 2009;37:2642-7. PMID 19602972. [doi:10.1097/CCM.0b013e3181a590da](https://doi.org/10.1097/CCM.0b013e3181a590da)
Michard F, Chemla D, Teboul JL. Applicability of pulse pressure variation: how many shades of grey? Crit Care 2015;19:144. PMID 25887325. [doi:10.1186/s13054-015-0869-x](https://doi.org/10.1186/s13054-015-0869-x)
Myatra SN, Prabu NR, Divatia JV, et al. The changes in pulse pressure variation or stroke volume variation after a "tidal volume challenge" reliably predict fluid responsiveness during low tidal volume ventilation. Crit Care Med 2017;45:415-21. PMID 27922879. [doi:10.1097/CCM.0000000000002183](https://doi.org/10.1097/CCM.0000000000002183)
Monnet X, Marik P, Teboul JL. Passive leg raising for predicting fluid responsiveness: a systematic review and meta-analysis. Intensive Care Med 2016;42:1935-47. PMID 26825952. [doi:10.1007/s00134-015-4134-1](https://doi.org/10.1007/s00134-015-4134-1)
Monge García MI, Gil Cano A, Gracia Romero M. Dynamic arterial elastance to predict arterial pressure response to volume loading in preload-dependent patients. Crit Care 2011;15:R15. PMID 21226909. [doi:10.1186/cc9420](https://doi.org/10.1186/cc9420)
Scheer B, Perel A, Pfeiffer UJ. Clinical review: complications and risk factors of peripheral arterial catheters. Crit Care 2002;6:199-204. PMID 12133178. [doi:10.1186/cc1489](https://doi.org/10.1186/cc1489)
Hatib F, Jian Z, Buddi S, et al. Machine-learning algorithm to predict hypotension based on high-fidelity arterial pressure waveform analysis. Anesthesiology 2018;129:663-74. PMID 29894315. [doi:10.1097/ALN.0000000000002300](https://doi.org/10.1097/ALN.0000000000002300)
Wijnberge M, Geerts BF, Hol L, et al. Effect of a machine learning-derived early warning system for intraoperative hypotension vs standard care (HYPE). JAMA 2020;323:1052-60. PMID 32065827. [doi:10.1001/jama.2020.0592](https://doi.org/10.1001/jama.2020.0592)
Maheshwari K, Shimada T, Yang D, et al. Hypotension Prediction Index for prevention of hypotension during moderate- to high-risk noncardiac surgery. Anesthesiology 2020;133:1214-22. PMID 32960954. [doi:10.1097/ALN.0000000000003557](https://doi.org/10.1097/ALN.0000000000003557)
OPTIMISE II Trial Group. Cardiac output-guided haemodynamic therapy for patients undergoing major gastrointestinal surgery: OPTIMISE II randomised clinical trial. BMJ 2024;387:e080439. PMID 39626899. [doi:10.1136/bmj-2024-080439](https://doi.org/10.1136/bmj-2024-080439)
Prescott HC, Antonelli M, Alhazzani W, et al. Surviving Sepsis Campaign: international guidelines for management of sepsis and septic shock 2026. Crit Care Med 2026;54:725-812. PMID 41869847. [doi:10.1097/CCM.0000000000007075](https://doi.org/10.1097/CCM.0000000000007075)
:::
