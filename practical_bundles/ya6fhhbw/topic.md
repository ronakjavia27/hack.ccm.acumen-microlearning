<!-- hcm-bundle: pr-haemo-nicom | uid: ya6fhhbw | rev: 1 | dialect: 1 -->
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

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

75 kHz · 4 sensor pads · PLR 3 min, ΔSV ≥10% = responsive · CI 2.5–4.0 · SVI 33–47
:::

::: card gl2
#### Must-quote

Non-invasive trend monitor; works in spontaneously breathing patients · FRESH 2020
:::

::: card gl3
#### Classic trap

Treating the absolute CO as accurate
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- High-frequency (~75 kHz) low-amplitude alternating current applied across the thorax.[^1]
- **Bioreactance** measures the **phase shift (Δφ)** between applied and received current — caused by pulsatile changes in aortic blood volume (capacitive + inductive properties). **Bioimpedance** measures amplitude changes (much noisier, low signal-to-noise).[^1]
- SV = C × VET × dΦ/dt[max]{sub} (C = constant from age, sex, BSA; VET = ventricular ejection time). CO = SV × HR.[^1]

::: grid flow
::: card fs hd
Alternating current across the chest
:::

::: card fs
Aortic blood volume changes with each beat
:::

::: card fs
Received current shifts in phase
:::

::: card fs go
Peak rate of phase change × ejection time → SV trend
:::
:::

## 2 · Components {#components toc="2 Components"}

| Part | What it does |
| --- | --- |
| **4 dual-electrode sensor pads** (each: transmitting + receiving), placed on the chest/back — upper thorax and lower costal margin, bilaterally | Box the thoracic aorta with current and voltage sensing |
| Monitor (NICOM → **Starling SV** / Starling Fluid Management System) | Built-in **PLR** and fluid-bolus workflow |
| Outputs: CO, CI, SV, SVI, TPR, **TFC** (thoracic fluid content), HR, ΔSV | TFC is a trend of chest fluid |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Fluid-responsiveness assessment (PLR or bolus) in ED/ward/ICU without lines — **spontaneously breathing** patients too
- Trending SV during resuscitation; heart-failure clinics; obstetrics (pre-eclampsia)
:::

::: card
#### Contraindications / unreliable

- Severe aortic regurgitation, aortic disease, open chest (the signal no longer reflects forward aortic flow)
- Skin lesions/burns at sensor sites
- Electrical interference (electrocautery), excessive movement, severe arrhythmia
- Pacemaker interference possible (relative)
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Enter age, sex, height, weight (they set the constant C); place sensors per diagram; allow signal stabilisation.
- **PLR protocol**: baseline 3 min (semi-recumbent) → PLR 3 min → **ΔSV ≥10% = responsive**. Move the bed, not the legs, and do not touch the patient during the test.
- Why SV and not BP: a rise in flow after leg raising predicts fluid response far better than a rise in pressure.[^5]

| Value | Normal |
| --- | --- |
| CI | 2.5–4.0 |
| SVI | 33–47 |
{: .fit}

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Likely cause | Action |
| --- | --- | --- |
| Poor signal | Pad contact, hair, sweat | Reposition sensors, skin prep (dry, shaved), check contact |
| Noisy values during a test | Movement, talking | Minimise movement; repeat the test |
| Sudden spikes | Diathermy | Avoid diathermy while measuring |
| Implausible absolute CO | Device limitation | Use relative change (trend) only |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

Essentially none (skin irritation); main risk = decisions based on inaccurate absolute values. **In use**: check the skin under the pads. **Removal**: peel gently. There are no insertion complications.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Agreement with thermodilution depends heavily on the population: close after cardiac surgery, poor in critically ill patients in shock → **trend monitor**, not absolute.[^2][^3]

| Study | What it showed | Take-home |
| --- | --- | --- |
| Squara 2007, 110 patients after cardiac surgery[^2] | Against PA thermodilution: bias 0.16 L/min; detected directional changes with 93% sensitivity and specificity | Good in stable postoperative patients |
| Kupersztych-Hagege 2013, 48 ICU patients[^3] | Percentage error 82% against PiCCO; PLR changes did not predict fluid response | Poor in the critically ill |
| Peyton 2010 meta-analysis, bioimpedance[^6] | Percentage error 42.9% | No method in this class met 30% |
| **FRESH (Douglas, Chest 2020; n=124 septic shock)**[^4] | SV-guided (PLR with Starling) resuscitation → ↓ positive fluid balance at 72 h (≈ −1.4 L), ↓ need for RRT (5.1% vs 17.5%) and mechanical ventilation (17.7% vs 34.1%) | Protocol may help outcomes |
{: .fit}

- Percentage errors often ~40–50% have been quoted; Kupersztych-Hagege 2013 itself found a larger one.[^3]
- Bioreactance outperforms bioimpedance in noise and obese patients.

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Bioreactance or bioimpedance: what is the difference?
Both pass current across the thorax. Bioimpedance reads changes in voltage amplitude; bioreactance reads the phase shift, which gives a better signal-to-noise ratio.[^1]
:::

::: ask Why is it attractive for passive leg raising?
It gives continuous SV with no line, so the transient rise during the first minutes of leg raising can be caught, in ventilated or breathing patients.[^5]
:::

::: ask Would you trust the absolute cardiac output?
No. Validation ranges from good after cardiac surgery to a percentage error of 82% in ICU patients, so follow changes only.[^2][^3]
:::

::: ask What did FRESH show?
In septic shock, guiding fluid and vasopressor by PLR-induced SV change reduced fluid balance, renal replacement and ventilation. It was a modest-sized trial with a fluid-balance primary outcome.[^4]
:::

::: ask What can spoil the signal?
Movement, poor pad contact, diathermy, severe arrhythmia, aortic regurgitation or aortic disease and an open chest.
:::

::: ask What is thoracic fluid content?
A device estimate of fluid in the chest from the electrical signal. Follow its trend; it is not lung water as measured by thermodilution.
:::

## References {#refs toc="Refs"}

::: refs
Keren H, Burkhoff D, Squara P. Evaluation of a noninvasive continuous cardiac output monitoring system based on thoracic bioreactance. Am J Physiol Heart Circ Physiol 2007;293:H583-9. PMID 17384132. [doi:10.1152/ajpheart.00195.2007](https://doi.org/10.1152/ajpheart.00195.2007)
Squara P, Denjean D, Estagnasie P, et al. Noninvasive cardiac output monitoring (NICOM): a clinical validation. Intensive Care Med 2007;33:1191-4. PMID 17458538. [doi:10.1007/s00134-007-0640-0](https://doi.org/10.1007/s00134-007-0640-0)
Kupersztych-Hagege E, Teboul JL, Artigas A, et al. Bioreactance is not reliable for estimating cardiac output and the effects of passive leg raising in critically ill patients. Br J Anaesth 2013;111:961-6. PMID 23985531. [doi:10.1093/bja/aet282](https://doi.org/10.1093/bja/aet282)
Douglas IS, Alapat PM, Corl KA, et al. Fluid response evaluation in sepsis hypotension and shock: a randomized clinical trial. Chest 2020;158:1431-45. PMID 32353418. [doi:10.1016/j.chest.2020.04.025](https://doi.org/10.1016/j.chest.2020.04.025)
Monnet X, Marik P, Teboul JL. Passive leg raising for predicting fluid responsiveness: a systematic review and meta-analysis. Intensive Care Med 2016;42:1935-47. PMID 26825952. [doi:10.1007/s00134-015-4134-1](https://doi.org/10.1007/s00134-015-4134-1)
Peyton PJ, Chong SW. Minimally invasive measurement of cardiac output during surgery and critical care: a meta-analysis of accuracy and precision. Anesthesiology 2010;113:1220-35. PMID 20881596. [doi:10.1097/ALN.0b013e3181ee3130](https://doi.org/10.1097/ALN.0b013e3181ee3130)
:::
