<!-- hcm-bundle: pr-haemo-nicom | uid: ya6fhhbw | rev: 0 | dialect: 1 -->
---
title: "NICOM — bioreactance (now Baxter Starling)"
h1: "NICOM — bioreactance (now Baxter Starling)"
subtitle: "Totally non-invasive: chest sensors detect the phase shift of an alternating current caused by pulsatile thoracic aortic flow → SV/CO trends, ideal for PLR testing."
system: "Cardiac Output Monitors"
subtopic: "NICOM — bioreactance (now Baxter Starling)"
chips: ["B5", "Cardiac Output Monitors"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1207
---

## 1 · Working principle {#working-principle toc="1 Working principle"}

- High-frequency (~75 kHz) low-amplitude alternating current applied across the thorax.
- **Bioreactance** measures the **phase shift (Δφ)** between applied and received current — caused by pulsatile changes in aortic blood volume (capacitive + inductive properties). **Bioimpedance** measures amplitude changes (much noisier).
- SV = C × VET × dΦ/dt[max]{sub} (C = constant from age, sex, BSA; VET = ventricular ejection time).

## 2 · Components {#components toc="2 Components"}

- **4 dual-electrode sensor pads** (each: transmitting + receiving), placed on the chest/back — upper thorax and lower costal margin, bilaterally.
- Monitor (NICOM → **Starling SV** / Starling Fluid Management System) with built-in **PLR** and fluid-bolus workflow.
- Outputs: CO, CI, SV, SVI, TPR, **TFC** (thoracic fluid content), HR, ΔSV.

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Fluid-responsiveness assessment (PLR or bolus) in ED/ward/ICU without lines — **spontaneously breathing** patients too
- Trending SV during resuscitation; heart-failure clinics; obstetrics (pre-eclampsia)
:::

::: card
#### Contraindications / unreliable

- Severe aortic regurgitation, aortic disease, open chest
- Skin lesions/burns at sensor sites
- Electrical interference (electrocautery), excessive movement, severe arrhythmia
- Pacemaker interference possible (relative)
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Enter age, sex, height, weight; place sensors per diagram; allow signal stabilisation.
- **PLR protocol**: baseline 3 min (semi-recumbent) → PLR 3 min → **ΔSV ≥10% = responsive**.
- Normal: CI 2.5–4.0; SVI 33–47.

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

- Poor signal → reposition sensors, skin prep (dry, shaved), check contact; minimise movement/talking during test; avoid diathermy.
- Implausible absolute CO → use relative change (trend) only.

## 6 · Complications {#complications toc="6 Complications"}

- Essentially none (skin irritation); main risk = decisions based on inaccurate absolute values.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Poor agreement with thermodilution in critically ill patients (percentage errors often ~40–50%; e.g., Kupersztych-Hagege 2013) → **trend monitor**, not absolute.
- **FRESH (Douglas, Chest 2020; n=124 septic shock)**: SV-guided (PLR with Starling) resuscitation → ↓ positive fluid balance at 72 h (≈ −1.4 L), ↓ need for RRT (5.1% vs 17.5%) and mechanical ventilation (17.7% vs 34.1%).
- Bioreactance outperforms bioimpedance in noise and obese patients.
