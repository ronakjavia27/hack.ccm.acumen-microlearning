<!-- hcm-bundle: pr-ecmo-defib | uid: yzegcw6q | rev: 0 | dialect: 1 -->
---
title: "Defibrillator (manual, AED, synchronised cardioversion)"
h1: "Defibrillator (manual, AED, synchronised cardioversion)"
subtitle: "Capacitor stores energy and discharges a brief current through the chest → simultaneous depolarisation of a critical mass of myocardium → terminates re-entry, allowing the SA node to resume."
system: "Defibrillation & Pacing"
subtopic: "Defibrillator (manual, AED, synchronised cardioversion)"
chips: ["B1", "Defibrillation & Pacing"]
footer: "Settings and ranges are typical adult values; device models, software and local protocols differ — check the machine in hand and your unit's protocol. For revision only."
kind: "practical"
order: 1501
---

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Current**, not energy, defibrillates. Energy stored in capacitor: **E = ½ C V²**; delivered current depends on **transthoracic impedance** (~70–80 Ω; range 25–150 Ω).
- **Waveforms**: monophasic damped sine (needs 360 J) → **biphasic** truncated exponential (BTE), rectilinear biphasic, pulsed biphasic — current reverses mid-shock; **impedance compensation**; higher first-shock success at lower energy, less myocardial injury.
- **Synchronised cardioversion**: shock timed to the R wave (avoid the vulnerable period on the T wave → VF).
- **AED**: rhythm-analysis algorithm decides "shock/no shock".

## 2 · Components {#components toc="2 Components"}

- Power supply (battery/mains) → **charging circuit** (step-up transformer, rectifier) → **capacitor** → **discharge circuit** (switches; inductor shaped monophasic waveforms) → electrodes.
- **Electrodes**: self-adhesive pads (hands-free; adult ~8–12 cm) or paddles with gel (firm ~8 kg pressure) · ECG monitor and leads · **energy selector, charge, shock, SYNC buttons** · impedance measurement · rhythm analysis (AED mode) · pacing module · recorder/data storage · ETCO₂/SpO₂ modules on monitor-defibrillators.

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- **Unsynchronised**: VF, pulseless VT, polymorphic VT/torsades with pulse but unstable (can't sync reliably)
- **Synchronised**: unstable tachyarrhythmias with pulse — AF, flutter, SVT, monomorphic VT; elective cardioversion of AF/flutter
:::

::: card
#### Contraindications / cautions

- Non-shockable rhythms (asystole, PEA)
- Elective cardioversion: AF >24–48 h without ≥3 weeks anticoagulation or TEE excluding LA thrombus
- Digoxin toxicity, hypokalaemia (↑ post-shock arrhythmias) — correct first if elective
- Multifocal atrial tachycardia, sinus tachycardia (won't respond)
- Wet patient, O₂ source near chest, metal contact (safety)
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Situation | Energy (adult) |
| --- | --- |
| VF / pVT — biphasic | ERC 2025: first shock **≥150 J** (pulsed biphasic 130–150 J); escalate if possible · AHA: manufacturer dose (120–200 J), unknown → maximum · monophasic 360 J |
| AF (synchronised) | AHA 2025: **≥200 J** biphasic first · ERC 2025: maximum output first |
| Atrial flutter / SVT | 70–120 J, escalate (ERC 2025) |
| VT with pulse | 120–150 J, escalate (ERC 2025) |
| Paediatric | 4 J/kg (ERC); AHA 2 J/kg then 4 J/kg (max 10 J/kg / adult dose) |
{: noclass}

- **Pads**: antero-lateral (right infraclavicular + left mid-axillary V6) preferred initially; **antero-posterior** for vector change after 3 failed shocks (ERC 2025), and for elective AF cardioversion. ≥8 cm from pacemaker/ICD.
- **Refractory VF**: ≥3 failed shocks → check pads, vector change; DSED not routine (ERC), usefulness not established (AHA 2025, 2b).
- **Lower impedance**: good pad contact, shave hair, dry skin, end-expiration, not over breast tissue.
- Daily check: battery, test discharge, pads in date, sync function.

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Fix |
| --- | --- |
| **Shock not delivered in VF** | **SYNC left ON** (no R waves to sync) → switch off sync |
| Sync marker on T wave / not on QRS | Change lead/gain until markers on each R wave |
| "High impedance"/"check pads" | Poor contact, dry gel, hair — replace/press pads |
| Re-sync needed after each shock | Many devices revert to unsynchronised — re-press SYNC |
| Recurrent VF after shock | Shock success ≠ ROSC; treat cause (4H4T), amiodarone/lidocaine, vector change |
| ICD/pacemaker present | Pads ≥8 cm away or AP; interrogate device after |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

- Skin burns · myocardial injury (troponin rise), transient ST changes · post-shock bradycardia/asystole or VF (unsynchronised shock on T wave) · **thromboembolism** after cardioversion of AF · implanted device damage · **operator/bystander shock** · **fire** (O₂ near sparks — remove O₂ ≥1 m) · pulmonary oedema (rare) · hypotension from sedation.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Success falls with time to defibrillation (~7–10% per minute without CPR); high impedance, obesity, refractory VF.
- **DOSE-VF** (Cheskes, NEJM 2022; n=405 refractory VF): survival to discharge 13.3% standard vs 21.7% vector change vs 30.4% DSED — guidelines still cautious (AHA 2025 2b; ERC 2025 vector change, DSED not routine).
- **BIPHASIC** (Stiell, Circulation 2007): escalating energy (200–300–360 J) better VF termination than fixed 150 J.
- **AHA 2025 / ERC 2025** adult ALS guidelines; minimise peri-shock pauses (<5 s); resume CPR immediately after shock.

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - "Why biphasic?" → lower energy, lower current needed, impedance-compensated, higher first-shock success, less myocardial damage.
> - "Polymorphic VT with pulse, unstable?" → **unsynchronised** shock (sync can't lock on).
