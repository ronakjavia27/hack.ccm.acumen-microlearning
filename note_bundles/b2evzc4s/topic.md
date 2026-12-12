<!-- hcm-bundle: nava-neural-triggering-eadi | uid: b2evzc4s | rev: 0 | dialect: 1 -->
---
title: "NAVA: Neural Triggering and the EAdi Signal"
h1: "🧠 NAVA: Neural Triggering and the EAdi Signal"
subtitle: "How neurally adjusted ventilatory assist works, how to set it up and read EAdi, how to troubleshoot, and what the trials show"
system: "Pulmonology"
subtopic: "Ventilatory Modes"
chips: ["EAdi catheter", "Neural trigger and cycle", "NAVA level", "Synchrony", "Troubleshooting", "Evidence"]
footer: "Sources: published meta-analysis and trial abstracts via PubMed, user source note. Retrieved 2026-12-08. · Educational summary, confirm with local protocol."
date_added: "2026-12-09"
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** NAVA is a **proportional, patient-triggered, patient-cycled** mode. A special nasogastric catheter records the **electrical activity of the diaphragm (EAdi)**. The ventilator starts a breath when EAdi rises, delivers airway pressure proportional to EAdi through the breath, and cycles off when EAdi falls. The patient controls rate, inspiratory time and tidal volume through neural drive. It **improves synchrony**, but randomised trials have not shown a clear clinical advantage over pressure support, so use it as a tool for asynchrony problems rather than a routine mode.[^1][^2]

- It needs an intact respiratory drive and an intact phrenic nerve to diaphragm pathway.
- It does not replace a lung-protective strategy: PEEP, tidal volume limits and overall targets still apply.
- This page is the focused NAVA topic; the companion page on NAVA, P0.1 and SmartCare covers the three together.

## Why NAVA: the physiological rationale {#why toc="Rationale"}

::: grid g2
::: card teal
#### Normal breathing

Respiratory centres drive the phrenic nerve and the diaphragm contracts, giving negative intrathoracic pressure and airflow. Neural output sets when to breathe, how hard and for how long.
:::

::: card red
#### Problem with conventional modes

- Trigger delay: pressure or flow changes are detected after the diaphragm has started to contract.
- Cycle mismatch: fixed flow or time criteria may not match the neural end of inspiration.
- Fixed pressure support can over- or under-assist as demand changes.
- Leaks and intrinsic PEEP disturb triggering and cycling.
:::
:::

> [!info] **What NAVA changes.** The control signal is the neural drive itself, so triggering and cycling follow the diaphragm, and support rises and falls with neural output breath by breath. The aim is better neuro-mechanical coupling and avoidance of both over-assistance and under-assistance, both of which can harm the diaphragm.[^3]

## The signal and how pressure is generated {#signal toc="Signal and pressure"}

::: steps
- **Catheter** A nasogastric or orogastric tube with an array of electrodes near the tip, positioned at the level of the diaphragm in the oesophagus.
- **Detection** The electrodes record diaphragm muscle activity in microvolts. Signal processing locates the diaphragm along the array, subtracts signals above and below it (which have opposite phase) and filters out interference, leaving the EAdi trace.
- **Trigger** A rise in EAdi triggers the breath, before airflow or pressure change.
- **Support** Airway pressure above PEEP equals the **NAVA level** multiplied by the EAdi at that moment, updated continuously through inspiration.
- **Cycle** The breath ends when EAdi falls to a set fraction of its peak, by default about 70% on the commonly used platform.
:::

> [!pearl] **Key relationship:** **pressure above PEEP = NAVA level (cm H₂O per µV) × EAdi**. A higher neural drive gives more pressure; the same NAVA level keeps the same proportionality between drive and support. Peak pressure above PEEP reflects peak EAdi for that breath.

## Starting and titrating {#start toc="Starting"}

::: grid g2
::: card green
#### Prerequisites

- Spontaneous respiratory drive: not apnoeic, not deeply sedated, not paralysed.
- Intact phrenic nerve and diaphragm.
- A NAVA-capable ventilator and an EAdi catheter.
- Cautions as for any nasogastric tube, such as oesophageal pathology or bleeding risk.
:::

::: card blue
#### Catheter placement

- Insert like a nasogastric tube and confirm it is in the stomach by the usual methods.
- Use the ventilator positioning display: aim for a clear EAdi signal with minimal cardiac (QRS) interference.
- Check position on X-ray when the signal or tube position is in doubt.
:::
:::

::: steps
- **Set the basics** Mode NAVA, PEEP and FiO₂ by your lung-protective strategy, a backup rate or pressure-controlled backup for apnoea or signal loss, and an upper pressure limit alarm.
- **Choose a starting NAVA level** Follow your unit protocol and the manufacturer's guidance. Adjust the level in small steps while watching the response.
- **Titrate to the goal** Comfortable breathing pattern, acceptable tidal volume, stable gases, and EAdi that is reduced but not abolished. Too low a level leaves a high EAdi, fatigue and distress; too high a level lowers EAdi and leaves the diaphragm inactive.
- **Reassess** Review EAdi peaks, respiratory rate, tidal volume, accessory muscle use, comfort and blood gases whenever the clinical picture changes.
:::

## Reading the EAdi waveform {#read toc="Reading EAdi"}

| Feature | Meaning |
| --- | --- |
| **Baseline** | Near zero at end-expiration |
| **Peak** | Neural inspiratory drive for that breath |
| **Smooth phasic bursts** | Good signal |
| **Noisy, erratic or constantly high** | Artefact, poor catheter position or very high drive |
| **Rising trend** | Increasing drive: pain, anxiety, hypoxaemia, acidosis or increased load |
| **Falling trend** | Improving condition, over-assistance or sedation |
{: thead}

EAdi can also be used as a **respiratory drive monitor** when the patient is on another mode, as long as the catheter is in place.

## Troubleshooting {#trouble}

::: grid g2
::: card orange
#### No or poor EAdi

- Causes: catheter too high or low, faulty catheter, deep sedation, neuromuscular block, central apnoea, severe diaphragm dysfunction or phrenic injury.
- Actions: reposition with the positioning tool, lighten sedation if excessive, confirm spontaneous effort, replace the catheter if faulty, use backup ventilation while there is no reliable signal.
:::

::: card purple
#### Cardiac artefact

- QRS-like spikes on the trace, usually a catheter close to the heart.
- Move the catheter slightly and use the positioning and filtering functions.
:::

::: card red
#### Asynchrony despite NAVA

- Check secretions, bronchospasm, a kinked tube, a NAVA level that is too low or too high, pain and agitation.
- Optimise the level, treat the cause, and consider another mode if severe.
:::

::: card blue
#### High EAdi with distress

- High neural drive: hypoxaemia, hypercapnia, acidosis, pain, anxiety, a stiff or obstructed lung.
- Treat the cause first; reassess the NAVA level or the whole strategy.
:::
:::

## Advantages, limits and comparison {#proscons toc="Pros and cons"}

| Feature | Conventional (pressure support, SIMV) | NAVA |
| --- | --- | --- |
| Trigger | Pressure or flow | EAdi |
| Cycle-off | Flow, time or pressure criteria | EAdi falling to a set fraction of its peak |
| Support pattern | Fixed level or limited proportionality | Continuously proportional to EAdi |
| Leaks | Impair triggering and cycling | Less affected |
| Intrinsic PEEP | Can delay or fail triggering | Triggering less affected |
| Breathing variability | Often reduced | Preserved |
| Hardware | Standard | EAdi catheter and NAVA ventilator |
| Best suited for | Most patients | Spontaneous drive with asynchrony, high work of breathing, non-invasive ventilation, children |
{: thead}

::: grid g2
::: card green
#### Advantages

- Better patient–ventilator synchrony.
- Support matched to demand breath by breath.
- Less influenced by leaks and intrinsic PEEP.
- Plausible protection against over-unloading of the diaphragm.
:::

::: card red
#### Limits

- Needs drive and an intact phrenic pathway.
- Special catheter and ventilator, with training and cost.
- Signal artefact or loss may force a fall-back mode.
- Outcome benefit is not established.
:::
:::

## Evidence {#evid}

::: trial
tag benefit: Synchrony
t: NAVA versus pressure support: asynchrony
meta: Pettenuzzo et al. · Crit Care Med 2019 · 26 studies (522 patients), 16 in the meta-analysis
row: **Result:** NAVA reduced the asynchrony index (mean difference −8.12 points; very low-quality evidence) and severe asynchrony (index above 10%; odds ratio 0.42; moderate-quality evidence). Clinical outcome effects were not established.[^1]
take: **Take-home:** NAVA improves synchrony.
:::

::: trial
tag mixed: Weaning
t: NAVA as a weaning mode
meta: Yuan et al. · Crit Care 2021 · 7 randomised or crossover studies, 693 patients
row: **Result:** weaning success was higher with NAVA than with other partial support modes (odds ratio 1.93). NAVA was also associated with shorter ventilation, lower hospital mortality (odds ratio 0.58) and more ventilator-free days. The authors present these as suggestive findings for difficult-to-wean patients.[^4]
take: **Take-home:** pooled small trials point to benefit; large definitive confirmation is still lacking.
:::

::: trial
tag mixed: Randomised trial
t: NAVA in acute respiratory failure
meta: Kacmarek et al. · Intensive Care Med 2020 · 306 patients
row: **Result:** median ventilator-free days at day 28 were 22 with NAVA against 18 with conventional ventilation; hospital deaths 25.5% against 30.7%.[^5]
take: **Take-home:** signal of benefit against a conventional control.
:::

::: trial
tag neutral: Randomised trial
t: NAVA versus pressure support in early weaning
meta: Demoule et al. · Crit Care 2016
row: **Result:** ventilator-free days were not significantly different (median 21 against 17, p = 0.12), and stay and mortality did not differ.[^2]
take: **Take-home:** against pressure support, a clear clinical advantage is not shown.
:::

## Corrections to the source note {#corr toc="Corrections"}

> [!warn] **Outcome evidence.** The note says no mortality or ventilator-free day benefit is proven in adults. Newer randomised data and a 2021 meta-analysis of weaning trials show signals of benefit (ventilator-free days, weaning success, hospital mortality), mostly from small trials and against mixed comparators. The page states both the signal and its limits.

> [!warn] **Pressure formula.** The note writes pressure as the NAVA level times the peak-minus-minimum EAdi for the breath. In operation, pressure is updated continuously from the instantaneous EAdi, so peak pressure reflects peak EAdi. The page uses that form.

> [!warn] **Numbers not reproduced.** The suggested starting NAVA level of 1 to 2 cm H₂O per µV and titration steps of 0.2 to 0.5, the 9-electrode catheter and 16 ms sampling were not matched to a source here and are replaced by "follow the unit protocol and manufacturer guidance".

> [!warn] **"Independent of" claims.** The note says triggering is independent of leaks, circuit mechanics and intrinsic PEEP. The page says "less affected", since signal quality, catheter position and mechanics still matter. The claim that NAVA reduces sedation requirements is not supported here and is omitted.

## Pearls {#pearls}

- NAVA responds to neural output, not to airway mechanics.
- Pressure above PEEP = NAVA level × EAdi.
- Best candidate: spontaneous drive with asynchrony or high work of breathing.
- No EAdi: think deep sedation, paralysis, apnoea or a catheter problem.
- Aim for reduced but present EAdi: not high with distress, not near zero.
- Use the EAdi trend as a drive monitor.
- Lung protection still depends on PEEP and tidal volume limits.

## Sources {#sources}

Published trial and meta-analysis abstracts via PubMed and the journals, and the user's source note; retrieved 2026-12-08. Confirm with local protocol and the ventilator manual.
{: .small}

::: refs
1. [Pettenuzzo T et al. Effect of NAVA on patient-ventilator interaction in mechanically ventilated adults: systematic review and meta-analysis, Crit Care Med 2019](https://doi.org/10.1097/CCM.0000000000003719)
2. [Demoule A et al. Comparison of NAVA and pressure support during the early phase of weaning from mechanical ventilation: randomised controlled study, Crit Care 2016](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4798043/)
3. [Sinderby C et al. Neural control of mechanical ventilation in respiratory failure, Nat Med 1999](https://doi.org/10.1038/71012)
4. [Yuan X et al. NAVA as a weaning mode for adults with invasive mechanical ventilation: systematic review and meta-analysis, Crit Care 2021](https://doi.org/10.1186/s13054-021-03644-z)
5. [Kacmarek RM et al. Neurally adjusted ventilatory assist in acute respiratory failure: a randomized controlled trial, Intensive Care Med 2020](https://link.springer.com/content/pdf/10.1007/s00134-020-06181-5.pdf)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::

