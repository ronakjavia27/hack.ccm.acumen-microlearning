<!-- hcm-bundle: pr-haemo-picco | uid: 3bss3rtw | rev: 1 | dialect: 1 -->
---
title: "PiCCO / transpulmonary thermodilution (TPTD)"
h1: "PiCCO / transpulmonary thermodilution (TPTD)"
subtitle: "Cold bolus in a central vein, temperature curve in a femoral artery → calibrated CO + volumetric preload (GEDV) + lung water (EVLW); then continuous pulse-contour CO."
system: "Cardiac Output Monitors"
subtopic: "PiCCO - transpulmonary thermodilution (TPTD)"
chips: ["B1", "Cardiac Output Monitors"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1203
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

GEDI 680–800 · ELWI 3–7 mL/kg · PVPI 1–3 · 3 cold boluses of 15–20 mL · CI 3.0–5.0
:::

::: card gl2
#### Must-quote

Calibrated CO plus lung water and permeability at the bedside; recalibrate before trusting pulse contour when tone changes
:::

::: card gl3
#### Classic trap

GEDV measures preload, not fluid responsiveness. Test responsiveness separately
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

**Two machines in one**: intermittent thermodilution measures and calibrates; arterial pulse contour then tracks CO beat to beat.

- **Stewart–Hamilton**: CO = (T[blood]{sub} − T[injectate]{sub}) × V[inj]{sub} × K / ∫ΔT[b]{sub}dt — measured from the femoral (or axillary) arterial thermistor after passing through right heart, lungs, left heart. A smaller area under the temperature curve means a higher CO.
- **Curve analysis** gives two times: **MTt** (mean transit time) and **DSt** (exponential downslope time).
- CO × MTt is the whole volume the cold passed through; CO × DSt is its largest single mixing chamber, the lungs. The other volumes are subtraction and ratios.[^1]
- **Pulse contour**: area under the systolic part of the arterial curve, calibrated by TPTD (patient-specific aortic impedance) → continuous beat-to-beat CO, SVV, PPV, dPmax.

::: grid flow
::: card fs hd
Cold bolus into the superior vena cava
:::

::: card fs
Right heart → lungs → left heart → femoral thermistor: one temperature curve
:::

::: card fs
CO from the area · MTt and DSt from the shape
:::

::: card fs go
CO, GEDV, EVLW, PVPI · calibration of pulse contour
:::
:::

| Derived volume | Formula |
| --- | --- |
| Intrathoracic thermal volume | ITTV = CO × MTt |
| Pulmonary thermal volume | PTV = CO × DSt (largest mixing chamber) |
| **Global end-diastolic volume** | GEDV = ITTV − PTV (all 4 chambers) |
| Intrathoracic blood volume | ITBV = 1.25 × GEDV |
| **Extravascular lung water** | EVLW = ITTV − ITBV |
| Pulmonary vascular permeability index | PVPI = EVLW / PBV (PBV ≈ 0.25 × GEDV) |
{: .fit}

## 2 · Components {#components toc="2 Components"}

| Part | What it does |
| --- | --- |
| **Thermistor-tipped arterial catheter** (e.g., 5 Fr, 20 cm femoral; long axillary/brachial alternatives) | Measures blood temperature + arterial pressure |
| **CVC** (IJ/SC, tip in SVC) with **injectate temperature sensor housing** on a lumen | Delivers the cold bolus and tells the monitor when and how cold |
| Pressure transducer with flush | Arterial waveform for pulse contour |
| PiCCO module/monitor (Getinge PulsioFlex/PiCCO module) | Computes and trends |
| Cold saline syringes; optional CeVOX ScvO₂ probe | Indicator; venous saturation |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Shock not responding to initial therapy: CO/SV monitoring is advised (ESICM 2025);[^8] TPTD or PAC are the advanced devices
- **ARDS** with shock — fluid management guided by **EVLW/PVPI** (distinguish permeability vs hydrostatic oedema)[^1]
- Burns, major surgery/transplant, SAH (vasospasm triple-H era), cardiac surgery
- Mixed shock needing preload + contractility + lung water together
:::

::: card
#### Contraindications / limitations of measurement

- Femoral access contraindicated (grafts, PVD, burns) → axillary; femoral vascular prosthesis is a stated contraindication[^1]
- Intracardiac shunts, **severe aortic stenosis**, **aortic aneurysm** (↑ GEDV), large valve regurgitation, ECMO (indicator loss), CRRT near injection site, large PE/lung resection (EVLW ↓)
- IABP (pulse contour invalid)
:::
:::

| Situation | What goes wrong |
| --- | --- |
| ECMO | The technique cannot be used[^1] |
| CRRT | Studies show continuous haemofiltration does not disturb CO, GEDV or EVLW[^1] |
| Pulmonary embolism | Indicator cannot reach vessels → EVLW underestimated[^1] |
| Large pleural effusion | Cold diffuses into the fluid → EVLW may be overestimated[^1] |
| RV dilatation | GEDV high and GEF/CFI low although the LV is normal[^1] |
| CO below about 2 L/min | The device gives no value[^1] |
{: .fit}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | Normal | Meaning |
| --- | --- | --- |
| CI | 3.0–5.0 L/min/m² | Flow |
| SVI | 40–60 mL/m² | Stroke volume |
| **GEDI** | **680–800 mL/m²** | Volumetric preload |
| ITBI | 850–1000 mL/m² | Preload |
| **ELWI** | **3–7 mL/kg** (>10 = pulmonary oedema) | Lung water; independent mortality predictor |
| **PVPI** | 1–3 (**>3 = permeability oedema**) | Capillary leak |
| GEF | 25–35% | Global contractility |
| CFI | 4.5–6.5 /min | Contractility (CI/GEDI) |
| dPmax | 1200–2000 mmHg/s | LV contractility |
| SVV / PPV | ≤10% | Fluid responsiveness |
| SVRI | 1700–2400 dyn·s·cm⁻⁵·m² | Afterload |
{: .fit}

- Calibration: **3 boluses of 15–20 mL cold (<8 °C) saline** within ~10 min, at random phase of respiration; average; **recalibrate every ~8 h** and after major haemodynamic/therapy change.
- **Why three**: averaging lets the device detect a true CO change of about 12%.[^1]
- **Why recalibrate sooner**: agreement with thermodilution stayed within a 30% percentage error only up to 1 h after calibration (59 ICU patients). If a CO value will change management and an hour has passed, calibrate first.[^2]
- Enter height/weight (predicted body weight for indexing ELWI, so that obesity does not hide lung water), correct for femoral CVC injection (GEDV overestimated).[^1]

::: grid flow
::: card fs q
Low CI?
:::

::: card fs
Check **GEDI** and **SVV/PLR**
:::

::: grid fork
::: card
[LOW GEDI / RESPONSIVE]{.lab}

::: card fs
Fluid — **unless ELWI >10** → cautious, consider vasopressor/inotrope
:::
:::

::: card
[NORMAL/HIGH GEDI]{.lab}

::: card fs
Low GEF/CFI → inotrope · high ELWI → negative balance/diuretics/RRT
:::
:::
:::
:::

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Likely cause | Action |
| --- | --- | --- |
| **Implausible TPTD values** | Injectate temperature or volume, slow or uneven injection, leak, wrong site, concurrent fast cold infusions, thermistor connection | Check each; repeat 3 boluses |
| "Thermodilution curve abnormal/noisy" | Poor signal-to-noise; indicator loss (ECMO, shunt) | Colder/larger bolus (20 mL); look for a shunt |
| Pulse-contour CO drifting from TPTD | Vasopressor change, rhythm change, >8 h | **Recalibrate** |
| Damped arterial trace | Bubble, clot, kink | Fast-flush test |
| Arrhythmia | Beat-to-beat variation | Rely on TPTD, not pulse contour |
| Injection through a femoral CVC | Inferior vena cava adds volume; same-side lines interfere | Use the opposite groin or a neck line[^1] |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

Those of a femoral arterial line and a CVC, volume load from repeated boluses (~60 mL per calibration) and misinterpretation. In a prospective series of 514 PiCCO catheters:[^3]

| Phase · complication | Rate | Prevent → manage |
| --- | --- | --- |
| == Insertion |
| Oozing | 3.3% | Correct coagulopathy where possible → pressure |
| Small haematoma | 4.5% | Ultrasound, single clean puncture → compress, watch for retroperitoneal bleeding |
| == In use |
| Catheter-related infection (site inflammation 2%) | 0.78% | Asepsis, daily review → remove, culture |
| Ischaemia; pulse loss | 0.4% each | Check distal perfusion each shift → remove |
| Femoral artery thrombosis | 0.2% | Flush system, smallest catheter → remove, vascular review |
| == Removal |
| Oozing | 3.5% | Firm compression → prolong pressure |
| Small haematoma | 1.2% | Same → observe |
{: .fit}

No bleeding over 50 mL was recorded in that series.[^3]

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Intermittent calibration; GEDV is a static preload marker (doesn't predict responsiveness alone); errors with shunts, AS, aneurysm, ECMO, CRRT; no PA pressures or RV specific data.

| Study | What it showed | Take-home |
| --- | --- | --- |
| **Sakka (Chest 2002)**, 373 patients, retrospective[^4] | EVLWI independently predicts mortality; maximum 14.3 vs 10.2 mL/kg in non-survivors vs survivors | Prognostic marker |
| **Mitchell (ARRD 1992)**, 101 patients with a PA catheter[^5] | EVLW-guided management ↓ ventilator and ICU days, with less positive balance | Lung water can steer fluids |
| **Goepfert (Anesthesiology 2013)**, 100 cardiac surgery patients[^6] | GEDI/TPTD-guided GDT ↓ complications (40 vs 63) and ICU stay (42 vs 62 h) | Protocol matters |
| Trof (Crit Care Med 2012), 120 shock patients, TPTD vs PA catheter[^7] | Same ventilator-free days, organ failure and mortality; more ventilator days with TPTD in non-septic shock | No proven outcome gain |
{: .fit}

- **ESICM 2025**: TPTD or PAC may be considered when CO monitoring is required.

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask How does one cold injection give CO, preload and lung water?
The area under the temperature curve gives CO (Stewart–Hamilton). CO × mean transit time gives the whole thermal volume; CO × downslope time gives the pulmonary volume. The difference is GEDV; 1.25 × GEDV estimates intrathoracic blood volume; what remains of the thermal volume is EVLW.[^1]
:::

::: ask What is PVPI and why do you want it?
EVLW divided by pulmonary blood volume. A high value (above 3) points to leaky capillaries (ARDS); a lower value with raised EVLW points to hydrostatic oedema.[^1]
:::

::: ask When would you recalibrate?
Before acting on a CO value if more than 1 h has passed, and after any large change in vasopressor dose, rhythm or clinical state.[^1][^2]
:::

::: ask GEDI is low. Will the patient respond to fluid?
Not necessarily. Like all static preload markers GEDV predicts responsiveness poorly. Use passive leg raise, end-expiratory occlusion or SVV where valid; use GEDI to understand the type of shock and to confirm that fluid actually raised preload.[^1]
:::

::: ask Would you use PiCCO on VA-ECMO or CRRT?
Not on ECMO: the indicator is lost into the circuit. CRRT does not materially disturb TPTD measurements in the published studies.[^1]
:::

::: ask PiCCO or pulmonary artery catheter?
TPTD gives lung water, permeability, volumetric preload and fast pulse-contour CO. The PAC gives pulmonary pressures, separate right-sided data and true mixed venous saturation, so it is preferred in acute right heart failure and pulmonary hypertension.[^1]
:::

::: ask Where do you put the catheter, and what are the risks?
Usually femoral; axillary, brachial or long radial are alternatives. Serious complications are uncommon: ischaemia 0.4%, thrombosis 0.2%, catheter infection 0.78%.[^1][^3]
:::

## References {#refs toc="Refs"}

::: refs
Monnet X, Teboul JL. Transpulmonary thermodilution: advantages and limits. Crit Care 2017;21:147. PMID 28625165. [doi:10.1186/s13054-017-1739-5](https://doi.org/10.1186/s13054-017-1739-5)
Hamzaoui O, Monnet X, Richard C, et al. Effects of changes in vascular tone on the agreement between pulse contour and transpulmonary thermodilution cardiac output measurements within an up to 6-hour calibration-free period. Crit Care Med 2008;36:434-40. PMID 18091547. [doi:10.1097/01.CCM.OB013E318161FEC4](https://doi.org/10.1097/01.CCM.OB013E318161FEC4)
Belda FJ, Aguilar G, Teboul JL, et al. Complications related to less-invasive haemodynamic monitoring. Br J Anaesth 2011;106:482-6. PMID 21205627. [doi:10.1093/bja/aeq377](https://doi.org/10.1093/bja/aeq377)
Sakka SG, Klein M, Reinhart K, Meier-Hellmann A. Prognostic value of extravascular lung water in critically ill patients. Chest 2002;122:2080-6. PMID 12475851. [doi:10.1378/chest.122.6.2080](https://doi.org/10.1378/chest.122.6.2080)
Mitchell JP, Schuller D, Calandrino FS, Schuster DP. Improved outcome based on fluid management in critically ill patients requiring pulmonary artery catheterization. Am Rev Respir Dis 1992;145:990-8. PMID 1586077. [doi:10.1164/ajrccm/145.5.990](https://doi.org/10.1164/ajrccm/145.5.990)
Goepfert MS, Richter HP, Zu Eulenburg C, et al. Individually optimized hemodynamic therapy reduces complications and length of stay in the intensive care unit. Anesthesiology 2013;119:824-36. PMID 23732173. [doi:10.1097/ALN.0b013e31829bd770](https://doi.org/10.1097/ALN.0b013e31829bd770)
Trof RJ, Beishuizen A, Cornet AD, et al. Volume-limited versus pressure-limited hemodynamic management in septic and nonseptic shock. Crit Care Med 2012;40:1177-85. PMID 22202713. [doi:10.1097/CCM.0b013e31823bc5f9](https://doi.org/10.1097/CCM.0b013e31823bc5f9)
Monnet X, Messina A, Greco M, et al. ESICM guidelines on circulatory shock and hemodynamic monitoring 2025. Intensive Care Med 2025;51:1971-2012. PMID 41236566. [doi:10.1007/s00134-025-08137-z](https://doi.org/10.1007/s00134-025-08137-z)
:::
