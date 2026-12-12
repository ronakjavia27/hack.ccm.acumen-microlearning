<!-- hcm-bundle: intellivent-asv-closed-loop-ventilation | uid: kjmqc24k | rev: 0 | dialect: 1 -->
---
title: "INTELLiVENT-ASV: Closed-Loop Ventilation"
h1: "🤖 INTELLiVENT-ASV: Closed-Loop Ventilation"
subtitle: "How the three controllers work, how to set targets, and what the trials do and do not show"
system: "Pulmonology"
subtopic: "Closed-Loop Ventilation"
chips: ["Closed-loop", "Adaptive support ventilation", "PetCO₂ and SpO₂ targets", "Quick Wean", "Lung protection", "Evidence"]
footer: "Sources: published trial and review abstracts via PubMed, user source note. Retrieved 2026-12-08. · Educational summary, confirm with local protocol."
date_added: "2026-12-09"
---

## What it is {#overview toc="Overview"}

> [!pearl] **In 30 seconds:** INTELLiVENT-ASV is a **fully closed-loop** mode built on adaptive support ventilation. You choose a patient type and **target ranges for end-tidal CO₂ and oxygen saturation**; the ventilator then adjusts **respiratory rate, tidal volume, PEEP and FiO₂** breath by breath, within safety limits, and moves between controlled and supported breathing as the patient's effort changes. It reduces manual adjustments and delivers safe ventilation, but **trials have not shown better patient outcomes** such as shorter ventilation or lower mortality.[^1]

- It is a Hamilton Medical feature; availability depends on the model and on regional regulatory approval.
- One mode can cover the course from intubation to weaning, without switching between pressure control and pressure support.

## The controllers {#ctrl toc="Controllers"}

::: grid g2
::: card teal
#### Ventilation (CO₂) controller

- Target: end-tidal CO₂.
- Adjusts the minute ventilation target, then picks respiratory rate and tidal volume from the minimal-work-of-breathing principle and the measured respiratory time constant.
- Applies lung-protective limits on tidal volume and pressure.
:::

::: card blue
#### Oxygenation controller

- Target: pulse oximetry saturation.
- Adjusts FiO₂ and PEEP together, guided by the saturation response.
- Works to avoid both hypoxaemia and hyperoxaemia.
:::

::: card purple
#### Lung protection and mechanics

- Monitors driving pressure and mechanical power.
- Shows compliance and resistance on a graphic (Dynamic Lung) to help the clinician.
:::

::: card orange
#### Manual override

- Any controller can be set to manual, for example if a sensor is unreliable.
:::
:::

## Setting it up {#setup toc="Set-up"}

::: steps
- **Enter the patient** Sex and height give the ideal body weight; choose the lung condition (normal lung, ARDS, chronic hypercapnia, brain injury).
- **Set target ranges** End-tidal CO₂ and oxygen saturation ranges appropriate to the condition.
- **Start ventilation** The ventilator adjusts rate, tidal volume, FiO₂ and PEEP.
- **Watch the targets against reality** Check that end-tidal CO₂ reflects arterial CO₂ with a blood gas, and that the pulse oximeter signal is reliable.
- **Use the weaning function** The weaning protocol lowers support, screens readiness and can run spontaneous breathing trials.
:::

## Features that matter {#feat toc="Features"}

- **Passive to active transition:** detects spontaneous breaths and shifts from controlled to supported breathing automatically.
- **Quick Wean:** reduces pressure support, screens for readiness, and can run automated spontaneous breathing trials.
- **Visual decision support:** a cockpit of targets versus actual values, trend graphs and the Dynamic Lung display.
- **Lung protection:** limits on tidal volume, pressure and driving pressure; the clinician still sets the overall approach, for example in ARDS.

## Choosing targets {#targets toc="Targets"}

Targets follow the patient's physiology, not a fixed table. The examples below are typical teaching values that illustrate the logic; set the actual range with the team and local protocol.

| Condition | CO₂ approach | Oxygenation approach |
| --- | --- | --- |
| Normal lungs or post-cardiac surgery | Normal end-tidal CO₂ | Standard saturation range |
| ARDS | Normal or permissive hypercapnia within limits | Lower accepted saturation, with attention to PEEP and driving pressure |
| Chronic hypercapnia (COPD) | Accept a higher baseline CO₂ | Lower saturation target |
| Brain injury | Avoid hypercapnia; normocapnia | Avoid hypoxaemia |

## Compared with other modes {#compare toc="Comparison"}

| Feature | INTELLiVENT-ASV | ASV | Conventional pressure control or support |
| --- | --- | --- | --- |
| Closed loop | Ventilation and oxygenation | Ventilation (minute ventilation) | None |
| Parameters adjusted | Rate, tidal volume, inspiratory time, PEEP, FiO₂ | Rate, tidal volume, inspiratory time | By the clinician |
| Targets set | End-tidal CO₂ and saturation ranges | Percentage of minute ventilation | Pressures, volumes, rate |
| Weaning | Automated option | Manual | Manual |
| Mode changes needed | No | No | Yes, for assist and wean |

## Evidence {#evid}

::: trial
tag neutral: Randomised trial
t: Bialais et al.: IntelliVent-ASV versus conventional ventilation over 48 hours
meta: Minerva Anestesiol 2016 · 80 patients analysed, expected ventilation more than 48 hours
row: **Result:** median ventilation parameters were similar except PEEP and end-tidal CO₂. IntelliVent-ASV needed fewer manual adjustments, delivered more variable PEEP and inspiratory pressure, and gave safe and effective ventilation in terms of tidal volume, rate, saturation and end-tidal CO₂. Peak pressure was more often outside the optimal range with the closed-loop mode.[^2]
take: **Take-home:** workload fell and the mode was safe; this was a short physiological study, not an outcome trial.
:::

::: trial
tag neutral: Systematic review
t: INTELLiVENT-ASV in ICU patients
meta: Botta et al. · Expert Rev Respir Med 2021 · 10 randomised trials
row: **Result:** an effective automated mode for titrating tidal volume, airway pressure and oxygen, as safe as conventional modes. No superiority in duration of ventilation or other patient-centred outcomes had been shown.[^1]
take: **Take-home:** use it for consistency and workload; do not expect shorter ventilation or better survival.
:::

A multicentre randomised trial in post-cardiac-surgery patients (POSITiVE II) is testing whether the mode improves the quality of ventilation.[^3]

## Limitations {#limits}

- Depends on reliable end-tidal CO₂ and pulse oximetry; a poor signal gives a poor controller.
- End-tidal CO₂ can differ from arterial CO₂, especially with high dead space; check blood gases.
- Staff need to understand closed-loop logic and the limits set for each patient type.
- No outcome advantage over conventional modes in the randomised trials so far.
- Availability and licensing vary by region and by ventilator model.

## Corrections to the source note {#corr toc="Corrections"}

> [!warn] **Study dates and descriptions.** The note dates the Bialais trial to 2014; it was published in 2016. The "2021 meta-analysis of 10 RCTs" is a systematic review of 10 randomised trials, not a pooled meta-analysis.

> [!warn] **"Only mode that closes both loops."** Other automated oxygen and ventilation systems exist; INTELLiVENT-ASV is one fully closed-loop option, and the claim is softened.

> [!warn] **Numeric limits.** The note's tidal volume range (4 to 8 mL/kg), driving pressure ceiling, specific target values per condition, the Otis equation form and the list of models and weight limits could not be matched to the manufacturer's documentation here. They are described qualitatively; confirm the exact limits in the device manual.

## Pearls {#pearls}

- You set targets (end-tidal CO₂, saturation), not tidal volume or rate.
- Three functions: CO₂ control, oxygen control (FiO₂ and PEEP), and lung protection.
- The controllers need good signals; confirm end-tidal CO₂ against arterial gases.
- Fewer manual changes and safe ventilation, but no proven outcome benefit.
- The weaning function can run automated spontaneous breathing trials.

## Sources {#sources}

Published trial and review abstracts via PubMed, and the user's source note; retrieved 2026-12-08. Confirm with local protocol and the device manual.
{: .small}

::: refs
1. [Botta M et al. Effectiveness, safety and efficacy of INTELLiVENT-ASV: a systematic review, Expert Rev Respir Med 2021](https://doi.org/10.1080/17476348.2021.1933450)
2. [Bialais E et al. Closed-loop ventilation mode (IntelliVent-ASV) in intensive care unit: a randomized trial, Minerva Anestesiol 2016](https://pubmed.ncbi.nlm.nih.gov/26957117/)
3. [Bernardi MH et al. POSITiVE II study protocol, Trials 2024](https://doi.org/10.1186/s13063-024-08296-2)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::

