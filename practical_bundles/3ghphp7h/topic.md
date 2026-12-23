<!-- hcm-bundle: pr-ecmo-tcp | uid: 3ghphp7h | rev: 2 | dialect: 1 -->
---
title: "Transcutaneous pacing (TCP)"
h1: "Transcutaneous pacing (TCP)"
subtitle: "External pads deliver long-duration current pulses through the chest wall to pace the heart — fast, non-invasive bridge to transvenous pacing."
system: "Defibrillation & Pacing"
subtopic: "Transcutaneous pacing (TCP)"
chips: ["B2", "Defibrillation & Pacing"]
footer: "Settings and ranges are typical adult values; device models, software and local protocols differ — check the machine in hand and your unit's protocol. For revision only."
kind: "practical"
order: 1502
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Rate 60–80 · threshold usually 40–80 mA · set 5–10 mA above
:::

::: card gl2
#### Must-quote

"Electrical capture is a wide QRS and T after every spike; then I prove it mechanically."
:::

::: card gl3
#### Classic trap

Muscle twitch or artefact read as capture.
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Current (mA) between large pads depolarises the ventricles; **long pulse width (~20–40 ms)** lowers the current needed and skeletal muscle stimulation vs short pulses.
- **Demand mode** (VVI-like): senses intrinsic QRS via ECG leads and paces only when rate below set; **fixed/asynchronous** mode: paces regardless (risk of R-on-T; used when ECG noisy).

**Why it is only a bridge**: the current must cross skin, muscle and lung, so it hurts and capture is easily lost.

## 2 · Components {#components toc="2 Components"}

- Monitor-defibrillator with **pacing module** · multifunction pads (defib + pace) · separate **3/5-lead ECG** (needed for demand sensing) · controls: **rate**, **output (mA, 0–200)**, mode (demand/fixed), start/stop pacer, pause.
- Pad position: **anterior–posterior** (anterior over cardiac apex/left parasternal = negative; posterior left infrascapular) or antero-lateral.

| Part | What it does |
| --- | --- |
| Large pads | Spread current to limit burns |
| ECG leads | Let the machine sense your beats |
| Rate dial | Sets the lower rate |
| Output dial | Current per pulse |
| Pause button | Shows the underlying rhythm |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Haemodynamically unstable bradycardia (shock, syncope, ischaemia, heart failure) refractory to atropine/drugs — **bridge to TVP**
- Mobitz II, complete heart block with instability; asystole **with P waves** (ERC)
- Standby in high-risk situations (new bifascicular block in MI, peri-procedure)
- Overdrive pacing of some tachyarrhythmias (limited)
:::

::: card
#### Contraindications / limitations

- Not effective in asystolic cardiac arrest (not recommended routinely)
- **Severe hypothermia** with bradycardia (physiological; VF risk) — relative
- Skin damage at pad sites; conscious patient without analgesia/sedation
:::
:::

| Indication | Why |
| --- | --- |
| Unstable drug-resistant bradycardia | Works in minutes, no vascular access |
| P waves without QRS | Ventricle may still respond |
| High-risk standby | Ready before block occurs |
{: .fit}

| Limitation | Why |
| --- | --- |
| Asystolic arrest | No survival benefit[^1] |
| Severe hypothermia | Cold heart fibrillates easily |
| Broken skin | Poor contact, more injury |
{: .fit}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Rate **60–80 bpm** (higher in specific cases).
- Start output low (or at a moderate level in arrest-like states) and increase until **electrical capture** — typical threshold **40–80 mA** (higher in obesity, COPD, effusion); set output **~5–10 mA above threshold**.
- Confirm **mechanical capture**: palpable **femoral** pulse, arterial line or SpO₂ pleth at paced rate (carotid pulse misleading because of muscle twitching). Judge this only after electrical capture: a palpated pulse or pleth alone can mislead.[^2][^3]
- Analgesia/sedation (fentanyl, ketamine, midazolam).

::: grid flow
::: card fs hd
Pads on, ECG leads on, analgesia
:::

::: card fs
Demand mode, rate 60–80
:::

::: card fs
Raise mA step by step
:::

::: card fs q
Wide QRS and T after every spike?
:::

::: grid fork
::: card
[NO]{.lab}

::: card fs st
Not captured: raise mA, move pads, correct K⁺ and acidosis, urgent TVP
:::
:::

::: card
[YES]{.lab}

::: card fs
Now check the output
:::
:::
:::

::: card fs q
Pulse or arterial trace at the paced rate?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs go
Add 5–10 mA, plan TVP
:::
:::

::: card
[NO]{.lab}

::: card fs st
Treat as PEA: start CPR, look for the cause
:::
:::
:::
:::

**Trap**: in a paramedic series, 19 of 23 paced patients had false electrical capture although a pulse had been documented.[^2]

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Cause | Action |
| --- | --- |
| == No capture despite high mA |
| Pad position or contact | Reposition pads (AP), check contact; urgent TVP |
| Hyperkalaemia, acidosis, ischaemia | Correct them; drugs |
| == False capture |
| Artefact mistaken for QRS | Look for wide QRS + T wave after each spike first; a pulse or pleth alone can mislead |
| == Pacer not firing in demand mode |
| Oversensing (artefact) or ECG leads off | Fix leads or switch to fixed |
| == Severe pain |
| Muscle and skin stimulation | Analgesia, sedation, lower rate/output to just above threshold |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

| Phase · complication | Prevent → manage |
| --- | --- |
| == Starting |
| **Pain**, skeletal muscle contraction | Explain, analgesia → sedate |
| Induction of VF (asynchronous mode, rare) | Use demand mode → defibrillate |
| == While pacing |
| Failure to recognise loss of capture | Continuous ECG and pulse check → raise output |
| Masking of VF on monitor by pacing artefact | Check the patient, not only the screen → stop pacer, assess |
| Skin burns (prolonged use) | Inspect pads, limit hours → dress, move to TVP |
| == Stopping |
| No underlying rhythm | Have TVP capturing first → resume pacing |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Temporary (hours), painful, unreliable capture in obesity/emphysema/effusion.
- **ERC 2025**: unstable symptomatic bradycardia refractory to drugs → establish early **transvenous pacing**; TCP as bridge or when TVP unavailable. Atropine 500 µg (ERC) / 1 mg (AHA) IV repeated to max 3 mg; avoid atropine in heart transplant and wide-QRS high-grade block.[^4]
- Prehospital pacing for asystolic arrest did not improve survival (Cummins, NEJM 1993).[^1]

| Study | What it showed |
| --- | --- |
| Cummins 1993[^1] | Asystole: 4% vs 2% discharged, no significant difference |
| Kimbrell 2024, 23[^2] | 19 of 23 had false electrical capture; retrospective, one EMS network |
| Kimbrell 2026, 253[^3] | Sustained capture in only 29 of 253 (11.5%); pleth synchrony sensitivity 58.8%, specificity 81.1% |
{: .fit}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask How do you confirm capture?
Wide QRS and T after each spike, then a pulse, arterial line or pleth at the paced rate. None of the vital signs alone is reliable.[^3] Capture with no pulse or arterial trace is PEA: start CPR.
:::

::: ask Why not feel the carotid?
Muscle twitching mimics a pulse.
:::

::: ask Why is the pulse width long?
It captures at a lower current with less skeletal muscle stimulation.
:::

::: ask Demand or fixed mode?
Demand. Fixed mode can fire on a T wave.
:::

::: ask No capture at maximum output. What next?
Move pads, check contact, correct potassium and acidosis, give chronotropes, arrange TVP.
:::

::: ask Does pacing help asystole?
Not in the trial of early prehospital pacing.[^1] The exception is asystole with P waves, where pacing may work.
:::

::: ask Is defibrillation safe with pacing pads on?
Yes, multifunction pads do both; stop pacing to see the rhythm.
:::

## References {#refs toc="Refs"}

::: refs
Cummins RO, Graves JR, Larsen MP, et al. Out-of-hospital transcutaneous pacing by emergency medical technicians in patients with asystolic cardiac arrest. N Engl J Med 1993;328:1377-82. PMID 8474514. [doi:10.1056/NEJM199305133281903](https://doi.org/10.1056/NEJM199305133281903)
Kimbrell J, Kreinbrook J, Poke D, et al. False electrical capture in prehospital transcutaneous pacing by paramedics: a case series. Prehosp Emerg Care 2024;28:928-36. PMID 38407212. [doi:10.1080/10903127.2024.2321287](https://doi.org/10.1080/10903127.2024.2321287)
Kimbrell JM, Kreinbrook JA, Smida T, et al. Vital sign parameters are not associated with electrical capture during transcutaneous pacing. Am J Emerg Med 2026;110:74-8. PMID 42600263. [doi:10.1016/j.ajem.2026.07.050](https://doi.org/10.1016/j.ajem.2026.07.050)
Soar J, Böttiger BW, Carli P, et al. European Resuscitation Council Guidelines 2025 adult advanced life support. Resuscitation 2025;215 Suppl 1:110769 (correction: 2026;229:111313). PMID 41117572. [doi:10.1016/j.resuscitation.2025.110769](https://doi.org/10.1016/j.resuscitation.2025.110769)
:::
