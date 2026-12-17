<!-- hcm-bundle: pr-haemo-lidco | uid: gd9dwczv | rev: 0 | dialect: 1 -->
---
title: "LiDCO (LiDCOplus / LiDCOrapid; now Masimo LiDCO)"
h1: "LiDCO (LiDCOplus / LiDCOrapid; now Masimo LiDCO)"
subtitle: "Pulse power analysis of the arterial waveform; LiDCOplus calibrated by lithium indicator dilution, LiDCOrapid uncalibrated (nomogram)."
system: "Cardiac Output Monitors"
subtopic: "LiDCO (LiDCOplus - LiDCOrapid; now Masimo LiDCO)"
chips: ["B3", "Cardiac Output Monitors"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1205
---

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Lithium dilution**: small LiCl bolus (0.15–0.3 mmol) via central or **peripheral** vein → arterial blood drawn past a **lithium-selective electrode** → concentration–time curve. CO = (LiCl dose × 60) / (area × (1 − PCV)) — haematocrit corrects for plasma distribution.
- **PulseCO (pulse power)**: pressure waveform converted to volume waveform (non-linear compliance), **autocorrelation** → nominal SV; based on conservation of mass/power rather than waveform morphology → relatively robust to damping and reflected waves. Calibration factor from lithium (Plus) or from age/height/weight nomogram (Rapid).

## 2 · Components {#components toc="2 Components"}

- Any arterial line (radial OK) + venous access · **lithium sensor** (flow-through ion-selective electrode) with **peristaltic pump** drawing ~4 mL/min during calibration · LiCl injectate · monitor (LiDCO; now **Masimo Root** module, can pair with CNAP finger cuff non-invasively).

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Peri-operative GDT (OPTIMISE), ICU CO trending without central access
- Calibrated CO with only a peripheral vein
:::

::: card
#### Contraindications (lithium calibration)

- **Patients on lithium therapy** (baseline Li falsely ↑ CO)
- Body weight **<40 kg**, first-trimester pregnancy
- **Non-depolarising NMBs** (quaternary ammonium ions interfere with the electrode) — calibrate before NMB bolus
- Pulse power unreliable: IABP, severe AR, arrhythmia, damped line
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Enter demographics + Hb/PCV; LiCl 0.3 mmol adult (reduce in small patients); recalibrate ~every 8 h or after major change.
- Outputs: CO, SV, SVV, PPV, SVR, DO₂; event-response feature to assess fluid challenge (SV ↑ ≥10%).

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

- Calibration curve poor → check line flushing, sensor flow (pump), bolus given rapidly, peripheral vein patency, recent NMB.
- Drift → recalibrate; verify waveform (fast-flush).

## 6 · Complications {#complications toc="6 Complications"}

- Arterial line complications · blood loss into sensor waste (small) · lithium toxicity negligible at doses used (cumulative dose limits apply) · wrong-number therapy.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Rapid version shares limitations of uncalibrated devices; lithium interference issues; less used in ICU now.
- **OPTIMISE (Pearse, JAMA 2014; n=734)**: CO-guided (LiDCOrapid) fluid + dopexamine — primary complication outcome 36.6% vs 43.4% (NS); updated meta-analysis suggested benefit.
- **OPTIMISE II (BMJ 2024; n=2498)**: no reduction in infection, more cardiac events.
- Lithium dilution agrees well with thermodilution (validation studies, Linton).
