<!-- hcm-bundle: pr-haemo-odm | uid: cjzfj3nf | rev: 1 | dialect: 1 -->
---
title: "Oesophageal Doppler monitor (ODM; e.g., CardioQ-ODM+)"
h1: "Oesophageal Doppler monitor (ODM; e.g., CardioQ-ODM+)"
subtitle: "Doppler probe in the oesophagus measures descending aortic blood velocity → stroke distance × aortic area (nomogram) = SV; FTc and peak velocity add preload/contractility clues."
system: "Cardiac Output Monitors"
subtopic: "Oesophageal Doppler monitor (ODM; e.g., CardioQ-ODM+)"
chips: ["B4", "Cardiac Output Monitors"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1206
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

4 MHz · 35–40 cm from teeth · FTc 330–360 ms · bolus 200–250 mL, repeat while SV rises >10%
:::

::: card gl2
#### Must-quote

Good for tracking change, weaker for absolute CO · NICE MTG3 (2011) · FEDORA 2018
:::

::: card gl3
#### Classic trap

A drifting probe looks like a falling stroke volume. Refocus before treating
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Doppler equation**: Δf = 2 f₀ v cosθ / c → blood velocity. Probe angle fixed ~45° to aorta. Because v depends on cos θ, a probe that rotates changes the reading even when flow does not.
- Velocity–time integral = **stroke distance (SD)**; SV = SD × aortic cross-sectional area (from **nomogram** of age, height, weight) — corrected because descending aorta carries ~70% of CO.
- Waveform shape: **FTc** (systolic flow time corrected to HR 60) ≈ preload/afterload; **PV** (peak velocity) ≈ contractility; **mean acceleration**.

::: grid flow
::: card fs hd
Probe in the oesophagus behind the descending aorta
:::

::: card fs
Velocity–time waveform
:::

::: grid fork
::: card
[AREA UNDER CURVE]{.lab}

::: card fs
Stroke distance → SV, CO
:::
:::

::: card
[SHAPE]{.lab}

::: card fs
Base width (FTc) and height (PV)
:::
:::
:::
:::

## 2 · Components {#components toc="2 Components"}

| Part | What it does |
| --- | --- |
| Disposable probe (~6 mm) with **4 MHz continuous-wave** transducer at tip | Sends and receives the ultrasound |
| Depth markers | Reproduce the insertion depth |
| Monitor with audio Doppler signal and waveform display | Guides focusing; calculates SV |
| Probes for oral or nasal use | Short-term vs longer-term monitoring |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Intra-operative goal-directed fluid therapy (colorectal, major abdominal)
- Sedated, ventilated ICU patients for short-term SV trending
:::

::: card
#### Contraindications

- Oesophageal varices, stricture, tumour, recent oesophageal/upper airway surgery, pharyngo-oesophageal pathology (trauma and bleeding risk)
- Severe coagulopathy, facial/skull base fracture (nasal route)
- Aortic coarctation/dissection, **IABP**, thoracic aortic aneurysm (flow or aortic size no longer fits the model)
- Awake patient (poor tolerance)
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Insert ~**35–40 cm** (oral, from teeth) / 40–45 cm (nasal) ≈ T5–T6; rotate and adjust depth for the **sharpest, loudest** aortic signal with a clean triangular waveform.

| Value | Normal | Reading it |
| --- | --- | --- |
| **FTc** | **330–360 ms** | <330 → hypovolaemia or high afterload; >360 → vasodilatation |
| **PV** | ~90–120 cm/s (20 y), 70–100 (50 y), 50–80 (70 y) | Falls with age and with poor contractility |
| SD | ~10–20 cm | Surrogate for SV |
{: .fit}

- **GDT protocol**: 200–250 mL colloid/crystalloid bolus; repeat while SV ↑ >10%; stop when SV no longer rises. The aim is the top of the Frank–Starling curve, not a target number.

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Waveform | Interpretation |
| --- | --- |
| Narrow base (↓FTc), normal PV | Hypovolaemia → fluid challenge |
| Narrow base, ↓PV | ↑ Afterload → vasodilator/less vasopressor |
| ↓PV, ↓slope | LV failure → inotrope |
| Wide base (↑FTc), ↑PV | Vasodilatation (sepsis, epidural) |
{: .fit}

| Problem | Likely cause | Action |
| --- | --- | --- |
| Weak/noisy signal | Probe migrated | Re-focus (depth/rotation), increase gain; check audio |
| Sudden SV change after moving the patient | Probe position | Re-focus after every patient move |
| Signal lost during surgery | Diathermy interference, surgical manipulation | Wait, then refocus |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

| Phase | Complication | Prevent → manage |
| --- | --- | --- |
| Insertion | Oesophageal/pharyngeal trauma, bleeding (varices), perforation (rare), misplacement into trachea, nasal bleeding | Screen contraindications, lubricate, never force → stop, inspect, refer |
| In use | Pressure injury; therapeutic errors from malposition | Check position, refocus before acting → remove if not needed |
| Removal | Mucosal trauma | Gentle withdrawal → observe |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Operator-dependent, needs sedation, probe migration, nomogram assumptions; distribution of flow altered by thoracic epidural, aortic cross-clamp, pregnancy; not continuous without refocusing.
- Against pulmonary thermodilution (11 studies, 314 patients): pooled bias 0.19 L/min; agreement 52% for absolute CO but 86% for **changes** in CO.[^1]
- Pooled percentage error 42.1%, above the 30% acceptance limit.[^6]

| Study | What it showed | Take-home |
| --- | --- | --- |
| Gan 2002, 100 patients, major surgery[^2] | Doppler-guided fluid: hospital stay 5 vs 7 days (mean) | Early positive trial |
| **FEDORA (Calvo-Vecino, BJA 2018; n=420)**[^3] | ODM-guided GDT ↓ moderate complications (8.6% vs 16.6%) in low–moderate risk surgery; no mortality difference | Supports GDT |
| Srinivasa 2013, colectomy within ERAS[^4] | More colloid, no difference in recovery or complications | Little extra benefit |
| Phan 2014, colorectal within ERAS[^5] | More fluid, same length of stay and complications | Little extra benefit |
{: .fit}

- **NICE MTG3 (2011)** supported ODM in surgery (older trials of GDT reduced complications/LOS). Trials within ERAS pathways (e.g., Srinivasa 2013, Phan 2014) showed little additional benefit.

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Why is aortic area a source of error?
It is not measured; it is taken from a nomogram of age, height and weight, and the aorta's calibre also changes with blood pressure. The device then assumes a fixed share of output goes down the descending aorta.
:::

::: ask FTc is 280 ms. What does it mean?
A short corrected flow time: hypovolaemia or high afterload. Give a bolus and watch whether SV rises; if it does not, think of afterload.
:::

::: ask FTc and peak velocity are both low.
Raised afterload or poor contractility. Peak velocity reflects contractility; review vasopressor dose and consider echo before adding fluid.
:::

::: ask Why use it for change rather than absolute CO?
In pooled validation the clinical agreement for absolute CO was only 52%, against 86% for changes in CO.[^1]
:::

::: ask Would you use it in an awake patient or with an IABP?
No. Awake patients tolerate it poorly, and balloon counterpulsation distorts descending aortic flow.
:::

::: ask Does Doppler-guided fluid therapy improve outcome?
Early trials and FEDORA showed fewer complications or shorter stay; trials inside enhanced recovery programmes showed little extra benefit.[^2][^3][^4][^5]
:::

## References {#refs toc="Refs"}

::: refs
Dark PM, Singer M. The validity of trans-esophageal Doppler ultrasonography as a measure of cardiac output in critically ill adults. Intensive Care Med 2004;30:2060-6. PMID 15368037. [doi:10.1007/s00134-004-2430-2](https://doi.org/10.1007/s00134-004-2430-2)
Gan TJ, Soppitt A, Maroof M, et al. Goal-directed intraoperative fluid administration reduces length of hospital stay after major surgery. Anesthesiology 2002;97:820-6. PMID 12357146. [doi:10.1097/00000542-200210000-00012](https://doi.org/10.1097/00000542-200210000-00012)
Calvo-Vecino JM, Ripollés-Melchor J, Mythen MG, et al. Effect of goal-directed haemodynamic therapy on postoperative complications in low-moderate risk surgical patients (FEDORA trial). Br J Anaesth 2018;120:734-44. PMID 29576114. [doi:10.1016/j.bja.2017.12.018](https://doi.org/10.1016/j.bja.2017.12.018)
Srinivasa S, Taylor MH, Singh PP, et al. Randomized clinical trial of goal-directed fluid therapy within an enhanced recovery protocol for elective colectomy. Br J Surg 2013;100:66-74. PMID 23132508. [doi:10.1002/bjs.8940](https://doi.org/10.1002/bjs.8940)
Phan TD, D'Souza B, Rattray MJ, et al. A randomised controlled trial of fluid restriction compared to oesophageal Doppler-guided goal-directed fluid therapy in elective major colorectal surgery within an Enhanced Recovery After Surgery program. Anaesth Intensive Care 2014;42:752-60. PMID 25342408. [doi:10.1177/0310057X1404200611](https://doi.org/10.1177/0310057X1404200611)
Peyton PJ, Chong SW. Minimally invasive measurement of cardiac output during surgery and critical care: a meta-analysis of accuracy and precision. Anesthesiology 2010;113:1220-35. PMID 20881596. [doi:10.1097/ALN.0b013e3181ee3130](https://doi.org/10.1097/ALN.0b013e3181ee3130)
:::
