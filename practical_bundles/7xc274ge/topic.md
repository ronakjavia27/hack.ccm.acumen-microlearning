<!-- hcm-bundle: pr-haemo-flotrac | uid: 7xc274ge | rev: 0 | dialect: 1 -->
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

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **SV ∝ pulse pressure**: **SV = σAP × χ**, where σAP = standard deviation of arterial pressure over 20 s (100 Hz sampling) and **χ (khi)** = patient-specific vascular tone factor.
- χ derived from MAP, waveform shape (**skewness, kurtosis**), and demographics (age, sex, BSA) using Langewouters' aortic compliance — updated every minute; CO = HR × SV, updated every 20 s.
- No external calibration → "auto-calibrated"; newer software generations improved performance in vasoplegia. **Acumen HPI** (Hypotension Prediction Index) uses machine learning on the waveform to predict hypotension minutes ahead.

## 2 · Components {#components toc="2 Components"}

- **FloTrac sensor** (combined pressure transducer + flush + kit) attached to existing radial/femoral arterial catheter.
- Monitor: Vigileo (historic) → EV1000 → **HemoSphere** platform (also ClearSight finger cuff non-invasive, ForeSight NIRS, Swan-Ganz modules).
- Outputs: CO/CI, SV/SVI, **SVV**, PPV, SVR (if CVP entered/linked), dP/dt, Ea[dyn]{sub}, HPI (Acumen sensor).

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Peri-operative goal-directed therapy in high-risk surgery
- Trending CO and fluid responsiveness (SVV) when an A-line is already present
- Early shock monitoring where TPTD/PAC not justified
:::

::: card
#### Unreliable in

- Arrhythmias (AF), **IABP**, **aortic regurgitation**, aortic stenosis
- Severe vasoplegia/low SVR (sepsis, liver failure, cirrhosis/transplant), high-dose vasopressors, rapid tone changes
- Damped/under-damped arterial line; children
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Enter age, sex, height, weight; zero sensor at phlebostatic axis; verify waveform with fast-flush test.
- Normal: CI 2.5–4.0; SVI 33–47; **SVV <10–13%** (>13% → likely responsive, with "LIMITS" respected); SVR 800–1200.
- HPI scale 0–100: alarm at **≥85** (high probability of MAP <65 within minutes).

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

- Sudden CO jump with vasopressor change → χ lag → interpret **trends**, confirm with echo.
- "Signal quality" warnings → damping problems, air bubble, kink; repeat zero.
- Implausible SVV → check rhythm, spontaneous breathing, Vt, open chest.
- Very low SVR states → switch to calibrated device (TPTD) or PAC.

## 6 · Complications {#complications toc="6 Complications"}

- Device itself is non-invasive add-on; risks are those of the arterial line · **therapeutic complications** from acting on wrong numbers (fluid overload, inappropriate inotropes).

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Accuracy falls with changing vascular tone; percentage errors often >30% vs thermodilution in septic/cirrhotic patients (meta-analyses e.g., Slagt 2014) — **good for trending, weak for absolute values**.
- **HYPE (Wijnberge, JAMA 2020)**: HPI-guided care ↓ intra-operative hypotension; Maheshwari (Anesthesiology 2020): no reduction in hypotension duration in larger trial.
- **OPTIMISE II (BMJ 2024)**: CO-guided fluid + low-dose inotrope in older GI surgery patients — no ↓ infection, ↑ acute cardiac events → routine use in unselected patients not recommended.
- **SSC 2026**: insufficient evidence to recommend routine minimally invasive CO monitoring in sepsis.
