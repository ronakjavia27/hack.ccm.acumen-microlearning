<!-- hcm-bundle: pr-haemo-lidco | uid: gd9dwczv | rev: 1 | dialect: 1 -->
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

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

LiCl 0.15–0.3 mmol · recalibrate every ~8 h · not below 40 kg · muscle relaxant disturbs calibration up to 45 min
:::

::: card gl2
#### Must-quote

LiDCOplus is lithium-calibrated; LiDCOrapid is nomogram-based and behaves like any uncalibrated device
:::

::: card gl3
#### Classic trap

Calibrating just after a non-depolarising blocker, or in a patient on lithium
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Lithium dilution**: small LiCl bolus (0.15–0.3 mmol) via central or **peripheral** vein → arterial blood drawn past a **lithium-selective electrode** → concentration–time curve. CO = (LiCl dose × 60) / (area × (1 − PCV)) — haematocrit corrects for plasma distribution.[^1][^2]
- **PulseCO (pulse power)**: pressure waveform converted to volume waveform (non-linear compliance), **autocorrelation** → nominal SV; based on conservation of mass/power rather than waveform morphology → relatively robust to damping and reflected waves. It analyses the whole cardiac cycle, not only systole.[^1]
- It can only follow **changes** in stroke volume; the absolute value comes from calibration: lithium (Plus) or an age/height/weight nomogram (Rapid).[^1]

::: grid flow
::: card fs hd
Lithium bolus into a vein
:::

::: card fs
Lithium sensor on the arterial line draws the dilution curve → measured CO
:::

::: card fs
That value scales the pulse-power signal
:::

::: card fs go
Continuous beat-to-beat CO, SV, SVV, PPV until the next calibration
:::
:::

## 2 · Components {#components toc="2 Components"}

| Part | What it does |
| --- | --- |
| Any arterial line (radial OK) + venous access | Pressure signal and injection route |
| **Lithium sensor** (flow-through ion-selective electrode) | Reads arterial lithium concentration |
| **Peristaltic pump** drawing ~4 mL/min during calibration | Pulls blood past the sensor |
| LiCl injectate | The indicator |
| Monitor (LiDCO; now **Masimo Root** module) | Computes and trends; can pair with CNAP finger cuff non-invasively |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Peri-operative GDT (OPTIMISE), ICU CO trending without central access
- Calibrated CO with only a peripheral vein[^1]
:::

::: card
#### Contraindications (lithium calibration)

- **Patients on lithium therapy** (baseline Li falsely ↑ CO)
- Body weight **<40 kg**, first-trimester pregnancy[^1]
- **Non-depolarising NMBs** (quaternary ammonium ions interfere with the electrode) — calibrate before NMB bolus[^1]
- Pulse power unreliable: IABP, severe AR, arrhythmia, damped line[^1]
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Enter demographics + Hb/PCV (both enter the calculation); LiCl 0.3 mmol adult (reduce in small patients); recalibrate ~every 8 h or after major change.[^1]
- Outputs: CO, SV, SVV, PPV, SVR, DO₂; event-response feature to assess fluid challenge (SV ↑ ≥10%).

> [!warn] Heart rate must be steady during calibration: lithium dilution measures CO, not SV, so a large rate change at that moment miscalibrates the trace.[^1]

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Likely cause | Action |
| --- | --- | --- |
| Calibration curve poor | Line not flushing, sensor flow (pump) low, slow bolus, peripheral vein not patent | Fix each, then repeat |
| Calibration implausible | Recent NMB; patient on lithium | Wait (up to 45 min after a relaxant); use another method[^1] |
| Failed calibration | Background lithium still raised | Allow about 15 min before repeating[^1] |
| Drift | Vasoactive drug or compliance change | Recalibrate; verify waveform (fast-flush)[^1][^6] |
| Erratic beat-to-beat values | Atrial fibrillation or other arrhythmia | Read averaged trends only[^1] |
| Sudden step in CO | Kinked or changed cannula | Fix the line, then recalibrate[^1] |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

Those of the arterial line, plus blood loss into sensor waste (small), lithium toxicity (negligible at doses used; cumulative dose limits apply) and wrong-number therapy. The recommended dose can be repeated 10 times in a 40 kg anephric patient without exceeding the therapeutic range for oral lithium.[^1]

| Radial line complication | Rate[^5] | Prevent → manage |
| --- | --- | --- |
| Haematoma | 14.4% | Ultrasound, few passes → compression |
| Temporary occlusion | 19.7% | Small catheter, continuous flush → watch perfusion |
| Permanent ischaemia | 0.09% | Check the hand each shift → remove, vascular review |
| Local infection / sepsis | 0.72% / 0.13% | Asepsis → remove, culture, treat |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Rapid version shares limitations of uncalibrated devices; lithium interference issues; less used in ICU now.
- Performance may suffer with severe peripheral vasoconstriction.[^1]

| Study | What it showed | Take-home |
| --- | --- | --- |
| Linton 1993, 9 patients[^2] | Lithium vs thermodilution: r = 0.89, bias 0.3 L/min | Early validation, small |
| **OPTIMISE (Pearse, JAMA 2014; n=734)**[^3] | CO-guided (LiDCOrapid) fluid + dopexamine: primary complication outcome 36.6% vs 43.4% (NS); updated meta-analysis suggested benefit | Trial neutral, pooled data positive |
| **OPTIMISE II (BMJ 2024; n=2498)**[^4] | No reduction in infection, more cardiac events | Do not apply routinely |
{: .fit}

- Lithium dilution agrees well with thermodilution (validation studies, Linton).

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask How does LiDCOplus differ from PiCCO?
LiDCOplus calibrates with lithium dilution, can use any arterial line and a peripheral vein, and analyses pulse power over the whole cycle. PiCCO calibrates with cold, needs a central vein and a central-artery thermistor catheter, analyses the systolic area, and adds volumes and lung water.[^1]
:::

::: ask Why is haematocrit needed in the lithium calculation?
Lithium stays in plasma, so the sensor's curve reflects plasma flow. Dividing by (1 − PCV) converts it to blood flow.[^1][^2]
:::

::: ask When can you not calibrate it?
Oral lithium therapy, weight under 40 kg, first trimester, and for up to 45 min after a non-depolarising muscle relaxant.[^1]
:::

::: ask LiDCOplus or LiDCOrapid?
Plus is calibrated against lithium; Rapid estimates calibration from a nomogram, so it is for trends only, with the usual weakness when vascular tone changes.[^6]
:::

::: ask Is the recalibration interval fixed?
Manufacturers and the review say every 8 h, but recalibrate sooner after a major change in vasopressor dose, compliance or waveform shape.[^1]
:::

::: ask Did LiDCO-guided therapy improve surgical outcomes?
OPTIMISE did not reach significance for its primary outcome, and the later, larger OPTIMISE II found no reduction in infection with more cardiac events.[^3][^4]
:::

## References {#refs toc="Refs"}

::: refs
Pearse RM, Ikram K, Barry J. Equipment review: an appraisal of the LiDCO plus method of measuring cardiac output. Crit Care 2004;8:190-5. PMID 15153237. [doi:10.1186/cc2852](https://doi.org/10.1186/cc2852)
Linton RA, Band DM, Haire KM. A new method of measuring cardiac output in man using lithium dilution. Br J Anaesth 1993;71:262-6. PMID 8123404. [doi:10.1093/bja/71.2.262](https://doi.org/10.1093/bja/71.2.262)
Pearse RM, Harrison DA, MacDonald N, et al. Effect of a perioperative, cardiac output-guided hemodynamic therapy algorithm on outcomes following major gastrointestinal surgery (OPTIMISE). JAMA 2014;311:2181-90. PMID 24842135. [doi:10.1001/jama.2014.5305](https://doi.org/10.1001/jama.2014.5305)
OPTIMISE II Trial Group. Cardiac output-guided haemodynamic therapy for patients undergoing major gastrointestinal surgery: OPTIMISE II randomised clinical trial. BMJ 2024;387:e080439. PMID 39626899. [doi:10.1136/bmj-2024-080439](https://doi.org/10.1136/bmj-2024-080439)
Scheer B, Perel A, Pfeiffer UJ. Clinical review: complications and risk factors of peripheral arterial catheters. Crit Care 2002;6:199-204. PMID 12133178. [doi:10.1186/cc1489](https://doi.org/10.1186/cc1489)
Camporota L, Beale R. Pitfalls in haemodynamic monitoring based on the arterial pressure waveform. Crit Care 2010;14:124. PMID 20236463. [doi:10.1186/cc8845](https://doi.org/10.1186/cc8845)
:::
