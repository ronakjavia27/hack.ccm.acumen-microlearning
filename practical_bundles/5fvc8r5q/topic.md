<!-- hcm-bundle: pr-haemo-comap | uid: 5fvc8r5q | rev: 2 | dialect: 1 -->
---
title: "Cardiac output monitors at a glance"
h1: "Cardiac output monitors at a glance"
subtitle: "Sort by invasiveness and whether they are calibrated — examiners usually start with \"classify CO monitors\"."
system: "Cardiac Output Monitors"
subtopic: "Cardiac output monitors at a glance"
chips: ["Summary", "Cardiac Output Monitors"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1201
---

## Overview {#overview toc="Overview"}

| Device | Principle | Needs | Calibrated? | Unique outputs | Main weakness |
| --- | --- | --- | --- | --- | --- |
| PAC | Pulmonary-artery thermodilution | PAC | Reference | PAP, PAOP, SvO₂, PVR | Most invasive |
| **PiCCO** | Transpulmonary thermodilution + pulse contour | CVC + femoral thermistor A-line | Yes (TPTD) | GEDV, EVLW, PVPI, GEF, CFI | Recalibration, femoral line |
| **LiDCO** (plus) | Lithium dilution + pulse power | Any A-line + vein | Yes (Li) / Rapid: no | CO, SVV, PPV | Lithium/NMB issues |
| **FloTrac** | Pulse contour (SD of pressure × χ) | Any A-line | No (auto-calibrated) | CO, SVV, HPI (Acumen) | Low SVR, rapid tone change |
| **Oesophageal Doppler** | Doppler of descending aorta | Oesophageal probe | No (nomogram) | FTc, PV, SD | Operator, probe position |
| **NICOM/Starling** | Bioreactance (phase shift) | 4 chest sensors | No | SV with PLR, TFC | Poor absolute accuracy |
| Echocardiography | LVOT VTI × LVOT area | Probe + skill | — | Mechanism of shock | Intermittent |
{: noclass}

## Why each one wins {#why-each-wins toc="Why"}

| Monitor | Choose it when | Be careful when |
| --- | --- | --- |
| Echo | You need the **type** of shock first; repeat to follow cardiac function[^1] | Poor windows; needs skill; intermittent |
| PAC | Refractory shock with RV failure; pulmonary pressures needed[^1] | Routine use in shock is advised against[^1] |
| PiCCO | Severe shock, especially with ARDS (lung water)[^1] | Femoral arterial and central venous access needed |
| LiDCO plus | Calibrated CO from an existing arterial line | Lithium therapy, weight under 40 kg, first trimester; relaxants disturb calibration for up to 45 min[^4] |
| FloTrac | Quick trend and SVV from any arterial line | Changing vascular tone[^3] |
| Oesophageal Doppler | Theatre fluid titration without an arterial line | Awake patient, oesophageal disease; probe drifts |
| Bioreactance | No line available (ED, ward); SV change with passive leg raise | Absolute values |
{: .fit}

## Which one when {#which-one toc="Which one"}

This path follows the 2014 ESICM consensus.[^1] The 2025 ESICM guideline likewise advises echocardiography first and CO or SV monitoring when initial therapy fails.[^11]

::: grid flow
::: card fs hd
Patient in shock
:::

::: card fs
**Echocardiography** first, to find the type of shock[^1]
:::

::: card fs q
Responding to initial treatment?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs go
No routine CO measurement[^1]
:::
:::

::: card
[NO]{.lab}

::: card fs
Measure CO and SV to judge each fluid or inotrope step[^1]
:::
:::
:::

::: card fs q
Severe shock, ARDS or RV dysfunction?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs go
**TPTD** or **PAC**; choose PAC for RV dysfunction[^1]
:::
:::

::: card
[NO]{.lab}

::: card fs go
A less invasive device, only if validated in shock[^1]
:::
:::
:::
:::

- **Vasoplegia or fast-changing tone**: distrust uncalibrated pulse contour; prefer indicator dilution through a femoral artery.[^3]
- **Theatre**: CO-guided fluid plus low-dose inotrope did not cut infection after major GI surgery in older patients, and early cardiac events rose.[^8]
- **Septic shock**: SSC 2026 found insufficient evidence to make a recommendation on minimally invasive or non-invasive CO monitoring.[^9]

## Judging a monitor {#judging toc="Validation"}

Agreement is judged by **Bland–Altman** analysis against a reference (usually bolus thermodilution).

::: formula
PE (%) = 1.96 × SD ÷ mean CO × 100
:::

- **Bias** = mean difference (accuracy); **limits of agreement** = bias ± 1.96 SD (precision). SD = standard deviation of the differences; PE = percentage error.
- Critchley & Critchley: **percentage error <30%** (limits of agreement up to ±30%) = acceptable to replace the reference.[^5]
- **Trending ability** (concordance, polar plot) matters more at the bedside than absolute values. Bland–Altman does not test it. On a four-quadrant plot with a 15% exclusion zone, concordance above 92% indicates good trending.[^6]
- A pooled analysis found that none of pulse contour (41.3%), oesophageal Doppler (42.1%), CO₂ rebreathing (44.5%) or bioimpedance (42.9%) met the 30% limit.[^7]

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Classify cardiac output monitors.
- **Invasive**: PAC
- **Less invasive, calibrated**: PiCCO, LiDCO plus
- **Less invasive, uncalibrated**: FloTrac, LiDCOrapid, oesophageal Doppler
- **Non-invasive**: bioreactance, echocardiography
:::

::: ask Why is 30% the acceptance limit?
It combines the error of the new method with the error of the reference, which is itself imperfect.[^5]
:::

::: ask A new device has a small bias but a percentage error of 45%. Do you use it?
Not as a substitute for absolute values: individual readings scatter too widely. It may still be useful if a trend analysis shows that it follows changes reliably.[^6][^7]
:::

::: ask Does every patient in shock need a cardiac output monitor?
No. Not if they respond to initial treatment. Measure CO when they do not, to judge the response to fluid or inotropes.[^1]
:::

::: ask Does the pulmonary artery catheter improve survival?
PAC-Man (1041 ICU patients) found no clear benefit or harm: hospital mortality 68% with and 66% without.[^2] The 2014 ESICM consensus recommended against routine use in shock (Level 1, quality A).[^1]
:::

::: ask How do you test fluid responsiveness without a line or a ventilator?
Passive leg raise with a real-time SV or CO reading (bioreactance, echo VTI). A rise of about 10% predicts response.[^10]
:::

## References {#refs toc="Refs"}

::: refs
Cecconi M, De Backer D, Antonelli M, et al. Consensus on circulatory shock and hemodynamic monitoring. Task force of the European Society of Intensive Care Medicine. Intensive Care Med 2014;40:1795-815. PMID 25392034. [doi:10.1007/s00134-014-3525-z](https://doi.org/10.1007/s00134-014-3525-z)
Harvey S, Harrison DA, Singer M, et al. Assessment of the clinical effectiveness of pulmonary artery catheters in management of patients in intensive care (PAC-Man): a randomised controlled trial. Lancet 2005;366:472-7. PMID 16084255. [doi:10.1016/S0140-6736(05)67061-4](https://doi.org/10.1016/S0140-6736%2805%2967061-4)
Camporota L, Beale R. Pitfalls in haemodynamic monitoring based on the arterial pressure waveform. Crit Care 2010;14:124. PMID 20236463. [doi:10.1186/cc8845](https://doi.org/10.1186/cc8845)
Pearse RM, Ikram K, Barry J. Equipment review: an appraisal of the LiDCO plus method of measuring cardiac output. Crit Care 2004;8:190-5. PMID 15153237. [doi:10.1186/cc2852](https://doi.org/10.1186/cc2852)
Critchley LA, Critchley JA. A meta-analysis of studies using bias and precision statistics to compare cardiac output measurement techniques. J Clin Monit Comput 1999;15:85-91. PMID 12578081. [doi:10.1023/a:1009982611386](https://doi.org/10.1023/a:1009982611386)
Critchley LA, Lee A, Ho AM. A critical review of the ability of continuous cardiac output monitors to measure trends in cardiac output. Anesth Analg 2010;111:1180-92. PMID 20736431. [doi:10.1213/ANE.0b013e3181f08a5b](https://doi.org/10.1213/ANE.0b013e3181f08a5b)
Peyton PJ, Chong SW. Minimally invasive measurement of cardiac output during surgery and critical care: a meta-analysis of accuracy and precision. Anesthesiology 2010;113:1220-35. PMID 20881596. [doi:10.1097/ALN.0b013e3181ee3130](https://doi.org/10.1097/ALN.0b013e3181ee3130)
OPTIMISE II Trial Group. Cardiac output-guided haemodynamic therapy for patients undergoing major gastrointestinal surgery: OPTIMISE II randomised clinical trial. BMJ 2024;387:e080439. PMID 39626899. [doi:10.1136/bmj-2024-080439](https://doi.org/10.1136/bmj-2024-080439)
Prescott HC, Antonelli M, Alhazzani W, et al. Surviving Sepsis Campaign: international guidelines for management of sepsis and septic shock 2026. Crit Care Med 2026;54:725-812. PMID 41869847. [doi:10.1097/CCM.0000000000007075](https://doi.org/10.1097/CCM.0000000000007075)
Monnet X, Marik P, Teboul JL. Passive leg raising for predicting fluid responsiveness: a systematic review and meta-analysis. Intensive Care Med 2016;42:1935-47. PMID 26825952. [doi:10.1007/s00134-015-4134-1](https://doi.org/10.1007/s00134-015-4134-1)
Monnet X, Messina A, Greco M, et al. ESICM guidelines on circulatory shock and hemodynamic monitoring 2025. Intensive Care Med 2025;51:1971-2012. PMID 41236566. [doi:10.1007/s00134-025-08137-z](https://doi.org/10.1007/s00134-025-08137-z)
:::
