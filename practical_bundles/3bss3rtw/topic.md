<!-- hcm-bundle: pr-haemo-picco | uid: 3bss3rtw | rev: 0 | dialect: 1 -->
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

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Stewart–Hamilton**: CO = (T[blood]{sub} − T[injectate]{sub}) × V[inj]{sub} × K / ∫ΔT[b]{sub}dt — measured from the femoral (or axillary) arterial thermistor after passing through right heart, lungs, left heart.
- **Curve analysis** gives two times: **MTt** (mean transit time) and **DSt** (exponential downslope time).
- **Pulse contour**: area under the systolic part of the arterial curve, calibrated by TPTD (patient-specific aortic impedance) → continuous beat-to-beat CO, SVV, PPV, dPmax.

| Derived volume | Formula |
| --- | --- |
| Intrathoracic thermal volume | ITTV = CO × MTt |
| Pulmonary thermal volume | PTV = CO × DSt (largest mixing chamber) |
| **Global end-diastolic volume** | GEDV = ITTV − PTV (all 4 chambers) |
| Intrathoracic blood volume | ITBV = 1.25 × GEDV |
| **Extravascular lung water** | EVLW = ITTV − ITBV |
| Pulmonary vascular permeability index | PVPI = EVLW / PBV (PBV ≈ 0.25 × GEDV) |
{: noclass}

## 2 · Components {#components toc="2 Components"}

- **Thermistor-tipped arterial catheter** (e.g., 5 Fr, 20 cm femoral; long axillary/brachial alternatives) — measures blood temperature + arterial pressure.
- **CVC** (IJ/SC, tip in SVC) with **injectate temperature sensor housing** on a lumen.
- Pressure transducer with flush; PiCCO module/monitor (Getinge PulsioFlex/PiCCO module); cold saline syringes. Optional CeVOX ScvO₂ probe.

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Shock not responding to initial therapy (ESICM 2025: TPTD or PAC)
- **ARDS** with shock — fluid management guided by **EVLW/PVPI** (distinguish permeability vs hydrostatic oedema)
- Burns, major surgery/transplant, SAH (vasospasm triple-H era), cardiac surgery
- Mixed shock needing preload + contractility + lung water together
:::

::: card
#### Contraindications / limitations of measurement

- Femoral access contraindicated (grafts, PVD, burns) → axillary
- Intracardiac shunts, **severe aortic stenosis**, **aortic aneurysm** (↑ GEDV), large valve regurgitation, ECMO (indicator loss), CRRT near injection site, large PE/lung resection (EVLW ↓)
- IABP (pulse contour invalid)
:::
:::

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
{: noclass}

- Calibration: **3 boluses of 15–20 mL cold (<8 °C) saline** within ~10 min, at random phase of respiration; average; **recalibrate every ~8 h** and after major haemodynamic/therapy change.
- Enter height/weight (predicted body weight for indexing ELWI), correct for femoral CVC injection (GEDV overestimated).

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

- **Implausible TPTD values** → check injectate temperature/volume, rapid smooth injection, injection site (femoral CVC), concurrent fast cold infusions, thermistor connection.
- "Thermodilution curve abnormal/noisy" → poor signal-to-noise: use colder/larger bolus (20 mL), check for indicator loss (ECMO, shunt).
- Pulse-contour CO drifting from TPTD → **recalibrate** (vasopressor change, rhythm change, >8 h).
- Damped arterial trace → fast-flush test; arrhythmia → rely on TPTD not pulse contour.

## 6 · Complications {#complications toc="6 Complications"}

- Those of femoral arterial line (bleeding, retroperitoneal haematoma, ischaemia, infection, pseudoaneurysm) and CVC · volume load from repeated boluses (~60 mL per calibration) · misinterpretation.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Intermittent calibration; GEDV is a static preload marker (doesn't predict responsiveness alone); errors with shunts, AS, aneurysm, ECMO, CRRT; no PA pressures or RV specific data.
- **Sakka (Chest 2002)**: EVLWI independently predicts mortality. **Mitchell (ARRD 1992)**: EVLW-guided management ↓ ventilator and ICU days.
- **Goepfert (Anesthesiology 2013)**: GEDI/TPTD-guided GDT after cardiac surgery ↓ complications and ICU stay. Trof (Crit Care 2012): TPTD- vs CVP-guided fluids in shock — no outcome difference.
- **ESICM 2025**: TPTD or PAC may be considered when CO monitoring is required.
