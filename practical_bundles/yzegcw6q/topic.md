<!-- hcm-bundle: pr-ecmo-defib | uid: yzegcw6q | rev: 3 | dialect: 1 -->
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

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Biphasic VF first shock ≥150 J (ERC[^8]) · AF synchronised ≥200 J (AHA[^1]) · 4 J/kg in children (ERC)
:::

::: card gl2
#### Must-quote

"Current defibrillates; energy is only what we dial in."
:::

::: card gl3
#### Classic trap

SYNC left on in VF, so no shock is delivered.
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Current**, not energy, defibrillates. Energy stored in capacitor: **E = ½ C V²**; delivered current depends on **transthoracic impedance** (~70–80 Ω; range 25–150 Ω).
- **Waveforms**: monophasic damped sine (needs 360 J) → **biphasic** truncated exponential (BTE), rectilinear biphasic, pulsed biphasic — current reverses mid-shock; **impedance compensation**; higher first-shock success at lower energy, less myocardial injury.
- **Synchronised cardioversion**: shock timed to the R wave (avoid the vulnerable period on the T wave → VF).
- **AED**: rhythm-analysis algorithm decides "shock/no shock".

::: grid flow
::: card fs hd
Is there a pulse?
:::

::: grid fork
::: card
[NO: VF or pulseless VT]{.lab}

::: card fs st
Unsynchronised shock, then CPR
:::
:::

::: card
[YES, unstable tachycardia]{.lab}

::: card fs q
Polymorphic? Unsynchronised. Otherwise press SYNC
:::
:::
:::
:::

## 2 · Components {#components toc="2 Components"}

- Power supply (battery/mains) → **charging circuit** (step-up transformer, rectifier) → **capacitor** → **discharge circuit** (switches; inductor shaped monophasic waveforms) → electrodes.
- **Electrodes**: self-adhesive pads (hands-free; adult ~8–12 cm) or paddles with gel (firm ~8 kg pressure) · ECG monitor and leads · **energy selector, charge, shock, SYNC buttons** · impedance measurement · rhythm analysis (AED mode) · pacing module · recorder/data storage · ETCO₂/SpO₂ modules on monitor-defibrillators.

| Part | What it does |
| --- | --- |
| Capacitor | Stores the charge |
| Charging circuit | Raises voltage to charge it |
| Inductor | Shapes and lengthens the pulse |
| Pads | Deliver current and read the ECG |
| SYNC circuit | Times the shock to the R wave |
{: .fit}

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
- Elective cardioversion: AF >24–48 h without ≥3 weeks anticoagulation or TEE excluding LA thrombus (ESC 2024 lowered the limit to 24 h[^2])
- Digoxin toxicity, hypokalaemia (↑ post-shock arrhythmias) — correct first if elective
- Multifocal atrial tachycardia, sinus tachycardia (won't respond)
- Wet patient, O₂ source near chest, metal contact (safety)
:::
:::

| Indication | Why |
| --- | --- |
| VF, pulseless VT | Only a shock ends it reliably |
| Unstable tachycardia with pulse | Faster and surer than drugs |
| Elective AF, flutter | Restores sinus rhythm |
{: .fit}

| Do not shock | Why |
| --- | --- |
| Asystole, PEA | No re-entry circuit to interrupt |
| Sinus or multifocal tachycardia | Automatic rhythm, shock does not reset the cause |
| Untreated clot risk (elective) | A stunned atrium can release emboli |
{: .fit}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Situation | Energy (adult) |
| --- | --- |
| VF / pVT — biphasic | ERC 2025: first shock **≥150 J** (pulsed biphasic 130–150 J); escalate if possible[^8] · AHA: manufacturer dose (120–200 J), unknown → maximum · monophasic 360 J |
| AF (synchronised) | AHA 2025: **≥200 J** biphasic first[^1] · ERC 2025: maximum output first |
| Atrial flutter / SVT | 70–120 J, escalate (ERC 2025) |
| VT with pulse | 120–150 J, escalate (ERC 2025) |
| Paediatric | 4 J/kg (ERC); AHA 2 J/kg then 4 J/kg (max 10 J/kg / adult dose) |
{: noclass}

- **Pads**: antero-lateral (right infraclavicular + left mid-axillary V6) preferred initially; **antero-posterior** for vector change after 3 failed shocks (ERC 2025), and for elective AF cardioversion. ≥8 cm from pacemaker/ICD. For elective AF, a 468-patient trial found antero-lateral better than antero-posterior (first shock 54% vs 33%).[^3]
- **Refractory VF**: ≥3 failed shocks → check pads, vector change; DSED not routine (ERC), usefulness not established (AHA 2025, 2b).[^1]
- **Lower impedance**: good pad contact, shave hair, dry skin, end-expiration, not over breast tissue.
- Daily check: battery, test discharge, pads in date, sync function.

| Setting | Why |
| --- | --- |
| Escalate if VF persists | Higher energy converted more patients needing several shocks[^4] |
| High first energy for AF | 360 J fixed beat 125–200 J: sinus rhythm 88% vs 66%[^5] |
| Charge during compressions | Keeps the pause short |
| Child: weight-based | Smaller heart and thorax |
{: .fit}

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Cause | Action |
| --- | --- |
| == **Shock not delivered in VF** |
| **SYNC left ON** (no R waves to sync) | Switch off sync |
| == Sync marker on T wave / not on QRS |
| Poor signal in this lead | Change lead/gain until markers on each R wave |
| == "High impedance"/"check pads" |
| Poor contact, dry gel, hair | Replace/press pads |
| == Re-sync needed after each shock |
| Many devices revert to unsynchronised | Re-press SYNC |
| == Recurrent VF after shock |
| Shock success ≠ ROSC | Treat cause (4H4T), amiodarone/lidocaine, vector change |
| == ICD/pacemaker present |
| Current can damage the device | Pads ≥8 cm away or AP; interrogate device after |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

| Phase · complication | Prevent → manage |
| --- | --- |
| == Before the shock |
| Hypotension from sedation | Titrate, have vasopressor ready → fluids, support |
| **Operator/bystander shock** | Call "stand clear", look → assess the person |
| **Fire** (O₂ near sparks) | Remove O₂ ≥1 m, dry chest → smother, stop oxygen |
| == At the shock |
| Skin burns | Good contact, no overlap of pads → dress |
| Myocardial injury (troponin rise), transient ST changes | Lowest effective energy, fewest shocks → observe |
| Unsynchronised shock on T wave → VF | Check sync markers → defibrillate |
| Implanted device damage | Pads away from generator → interrogate |
| == After the shock |
| Post-shock bradycardia/asystole | Pacing pads ready → pace, CPR |
| **Thromboembolism** after cardioversion of AF | Anticoagulate as indicated → urgent stroke pathway |
| Pulmonary oedema (rare) | Watch oxygenation → treat |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Success falls with time to defibrillation (~7–10% per minute without CPR); high impedance, obesity, refractory VF. One registry model put the fall in survival at 5.5% per minute with no treatment.[^6]
- **DOSE-VF** (Cheskes, NEJM 2022; n=405 refractory VF): survival to discharge 13.3% standard vs 21.7% vector change vs 30.4% DSED[^7] — guidelines still cautious (AHA 2025 2b; ERC 2025 vector change, DSED not routine).
- **BIPHASIC** (Stiell, Circulation 2007): escalating energy (200–300–360 J) better VF termination than fixed 150 J.[^4] The gain was in patients needing more than one shock, with no survival difference.
- **AHA 2025 / ERC 2025** adult ALS guidelines; minimise peri-shock pauses (<5 s); resume CPR immediately after shock.

| Trial | What it showed |
| --- | --- |
| DOSE VF 2022, 405[^7] | DSED, not vector change, also improved good neurological outcome |
| BIPHASIC 2007, 221[^4] | Escalating: conversion 36.6% vs 24.7% in multishock patients |
| Schmidt 2021, 468[^3] | AF: antero-lateral superior to antero-posterior |
| Schmidt 2020, 276[^5] | AF: maximum energy superior, no extra harm |
{: .fit}

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - "Why biphasic?" → lower energy, lower current needed, impedance-compensated, higher first-shock success, less myocardial damage.
> - "Polymorphic VT with pulse, unstable?" → **unsynchronised** shock (sync can't lock on).

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask What actually defibrillates?
Current through the myocardium, set by the energy chosen and the chest impedance.
:::

::: ask Why synchronise?
To avoid the vulnerable period on the T wave, which can cause VF.
:::

::: ask VF persists after three shocks. What next?
Check pads and contact and treat causes. ERC advises considering vector change to antero-posterior; AHA 2025 says its value is not established.[^8][^1] DSED improved survival in one stopped-early trial.[^7]
:::

::: ask Which pad position for elective AF?
Antero-lateral did better than antero-posterior in a 468-patient randomised trial; be ready to switch.[^3]
:::

::: ask AF for 30 hours, stable, not anticoagulated. Cardiovert now?
Not by ESC 2024: the early limit is 24 h.[^2] Anticoagulate for 3 weeks or exclude thrombus by TEE first.
:::

::: ask How do you lower impedance?
Press pads well, shave hair, dry skin, shock in expiration, avoid breast tissue.
:::

::: ask Sync marker sits on the T wave. What do you do?
Do not shock; change lead or gain until it marks each R wave.
:::

## References {#refs toc="Refs"}

::: refs
Wigginton JG, Agarwal S, Bartos JA, et al. Part 9: adult advanced life support: 2025 American Heart Association guidelines for CPR and emergency cardiovascular care. Circulation 2025;152:S538-77. PMID 41122884. [doi:10.1161/CIR.0000000000001376](https://doi.org/10.1161/CIR.0000000000001376)
Rienstra M, Tzeis S, Bunting KV, et al. Spotlight on the 2024 ESC/EACTS management of atrial fibrillation guidelines: 10 novel key aspects. Europace 2024;26:euae298. PMID 39716733. [doi:10.1093/europace/euae298](https://doi.org/10.1093/europace/euae298)
Schmidt AS, Lauridsen KG, Møller DS, et al. Anterior-lateral versus anterior-posterior electrode position for cardioverting atrial fibrillation. Circulation 2021;144:1995-2003. PMID 34814700. [doi:10.1161/CIRCULATIONAHA.121.056301](https://doi.org/10.1161/CIRCULATIONAHA.121.056301)
Stiell IG, Walker RG, Nesbitt LP, et al. BIPHASIC trial: fixed lower versus escalating higher energy levels for defibrillation in out-of-hospital cardiac arrest. Circulation 2007;115:1511-7. PMID 17353443. [doi:10.1161/CIRCULATIONAHA.106.648204](https://doi.org/10.1161/CIRCULATIONAHA.106.648204)
Schmidt AS, Lauridsen KG, Torp P, et al. Maximum-fixed energy shocks for cardioverting atrial fibrillation. Eur Heart J 2020;41:626-31. PMID 31504412. [doi:10.1093/eurheartj/ehz585](https://doi.org/10.1093/eurheartj/ehz585)
Larsen MP, Eisenberg MS, Cummins RO, Hallstrom AP. Predicting survival from out-of-hospital cardiac arrest: a graphic model. Ann Emerg Med 1993;22:1652-8. PMID 8214853. [doi:10.1016/s0196-0644(05)81302-2](https://doi.org/10.1016/s0196-0644%2805%2981302-2)
Cheskes S, Verbeek PR, Drennan IR, et al. Defibrillation strategies for refractory ventricular fibrillation (DOSE VF). N Engl J Med 2022;387:1947-56. PMID 36342151. [doi:10.1056/NEJMoa2207304](https://doi.org/10.1056/NEJMoa2207304)
Soar J, Böttiger BW, Carli P, et al. European Resuscitation Council Guidelines 2025 adult advanced life support. Resuscitation 2025;215 Suppl 1:110769 (correction: 2026;229:111313). PMID 41117572. [doi:10.1016/j.resuscitation.2025.110769](https://doi.org/10.1016/j.resuscitation.2025.110769)
:::
