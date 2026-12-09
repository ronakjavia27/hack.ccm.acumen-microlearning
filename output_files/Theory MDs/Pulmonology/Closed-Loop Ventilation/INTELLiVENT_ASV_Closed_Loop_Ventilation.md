<!-- generated from INTELLiVENT_ASV_Closed_Loop_Ventilation.html; edit the HTML, not this file -->

# INTELLiVENT-ASV: Closed-Loop Ventilation

How the three controllers work, how to set targets, and what the trials do and do not show

## What it is

**In 30 seconds:** INTELLiVENT-ASV is a **fully closed-loop** mode built on adaptive support ventilation. You choose a patient type and **target ranges for end-tidal CO₂ and oxygen saturation**; the ventilator then adjusts **respiratory rate, tidal volume, PEEP and FiO₂** breath by breath, within safety limits, and moves between controlled and supported breathing as the patient's effort changes. It reduces manual adjustments and delivers safe ventilation, but **trials have not shown better patient outcomes** such as shorter ventilation or lower mortality.[1]

- It is a Hamilton Medical feature; availability depends on the model and on regional regulatory approval.
- One mode can cover the course from intubation to weaning, without switching between pressure control and pressure support.

## The controllers

### Ventilation (CO₂) controller

- Target: end-tidal CO₂.
- Adjusts the minute ventilation target, then picks respiratory rate and tidal volume from the minimal-work-of-breathing principle and the measured respiratory time constant.
- Applies lung-protective limits on tidal volume and pressure.

### Oxygenation controller

- Target: pulse oximetry saturation.
- Adjusts FiO₂ and PEEP together, guided by the saturation response.
- Works to avoid both hypoxaemia and hyperoxaemia.

### Lung protection and mechanics

- Monitors driving pressure and mechanical power.
- Shows compliance and resistance on a graphic (Dynamic Lung) to help the clinician.

### Manual override

- Any controller can be set to manual, for example if a sensor is unreliable.

## Setting it up

**Enter the patient** Sex and height give the ideal body weight; choose the lung condition (normal lung, ARDS, chronic hypercapnia, brain injury).

**Set target ranges** End-tidal CO₂ and oxygen saturation ranges appropriate to the condition.

**Start ventilation** The ventilator adjusts rate, tidal volume, FiO₂ and PEEP.

**Watch the targets against reality** Check that end-tidal CO₂ reflects arterial CO₂ with a blood gas, and that the pulse oximeter signal is reliable.

**Use the weaning function** The weaning protocol lowers support, screens readiness and can run spontaneous breathing trials.

## Features that matter

- **Passive to active transition:** detects spontaneous breaths and shifts from controlled to supported breathing automatically.
- **Quick Wean:** reduces pressure support, screens for readiness, and can run automated spontaneous breathing trials.
- **Visual decision support:** a cockpit of targets versus actual values, trend graphs and the Dynamic Lung display.
- **Lung protection:** limits on tidal volume, pressure and driving pressure; the clinician still sets the overall approach, for example in ARDS.

## Choosing targets

Targets follow the patient's physiology, not a fixed table. The examples below are typical teaching values that illustrate the logic; set the actual range with the team and local protocol.

| Condition | CO₂ approach | Oxygenation approach |
| --- | --- | --- |
| Normal lungs or post-cardiac surgery | Normal end-tidal CO₂ | Standard saturation range |
| ARDS | Normal or permissive hypercapnia within limits | Lower accepted saturation, with attention to PEEP and driving pressure |
| Chronic hypercapnia (COPD) | Accept a higher baseline CO₂ | Lower saturation target |
| Brain injury | Avoid hypercapnia; normocapnia | Avoid hypoxaemia |

## Compared with other modes

| Feature | INTELLiVENT-ASV | ASV | Conventional pressure control or support |
| --- | --- | --- | --- |
| Closed loop | Ventilation and oxygenation | Ventilation (minute ventilation) | None |
| Parameters adjusted | Rate, tidal volume, inspiratory time, PEEP, FiO₂ | Rate, tidal volume, inspiratory time | By the clinician |
| Targets set | End-tidal CO₂ and saturation ranges | Percentage of minute ventilation | Pressures, volumes, rate |
| Weaning | Automated option | Manual | Manual |
| Mode changes needed | No | No | Yes, for assist and wean |

## Evidence

**[Randomised trial]**

**Bialais et al.: IntelliVent-ASV versus conventional ventilation over 48 hours**

Minerva Anestesiol 2016 · 80 patients analysed, expected ventilation more than 48 hours

**Result:** median ventilation parameters were similar except PEEP and end-tidal CO₂. IntelliVent-ASV needed fewer manual adjustments, delivered more variable PEEP and inspiratory pressure, and gave safe and effective ventilation in terms of tidal volume, rate, saturation and end-tidal CO₂. Peak pressure was more often outside the optimal range with the closed-loop mode.[2]

**Take-home:** workload fell and the mode was safe; this was a short physiological study, not an outcome trial.

**[Systematic review]**

**INTELLiVENT-ASV in ICU patients**

Botta et al. · Expert Rev Respir Med 2021 · 10 randomised trials

**Result:** an effective automated mode for titrating tidal volume, airway pressure and oxygen, as safe as conventional modes. No superiority in duration of ventilation or other patient-centred outcomes had been shown.[1]

**Take-home:** use it for consistency and workload; do not expect shorter ventilation or better survival.

A multicentre randomised trial in post-cardiac-surgery patients (POSITiVE II) is testing whether the mode improves the quality of ventilation.[3]

## Limitations

- Depends on reliable end-tidal CO₂ and pulse oximetry; a poor signal gives a poor controller.
- End-tidal CO₂ can differ from arterial CO₂, especially with high dead space; check blood gases.
- Staff need to understand closed-loop logic and the limits set for each patient type.
- No outcome advantage over conventional modes in the randomised trials so far.
- Availability and licensing vary by region and by ventilator model.

## Corrections to the source note

**Study dates and descriptions.** The note dates the Bialais trial to 2014; it was published in 2016. The "2021 meta-analysis of 10 RCTs" is a systematic review of 10 randomised trials, not a pooled meta-analysis.

**"Only mode that closes both loops."** Other automated oxygen and ventilation systems exist; INTELLiVENT-ASV is one fully closed-loop option, and the claim is softened.

**Numeric limits.** The note's tidal volume range (4 to 8 mL/kg), driving pressure ceiling, specific target values per condition, the Otis equation form and the list of models and weight limits could not be matched to the manufacturer's documentation here. They are described qualitatively; confirm the exact limits in the device manual.

## Pearls

- You set targets (end-tidal CO₂, saturation), not tidal volume or rate.
- Three functions: CO₂ control, oxygen control (FiO₂ and PEEP), and lung protection.
- The controllers need good signals; confirm end-tidal CO₂ against arterial gases.
- Fewer manual changes and safe ventilation, but no proven outcome benefit.
- The weaning function can run automated spontaneous breathing trials.

## Sources

Published trial and review abstracts via PubMed, and the user's source note; retrieved 2026-12-08. Confirm with local protocol and the device manual.

1. [Botta M et al. Effectiveness, safety and efficacy of INTELLiVENT-ASV: a systematic review, Expert Rev Respir Med 2021](https://doi.org/10.1080/17476348.2021.1933450)
2. [Bialais E et al. Closed-loop ventilation mode (IntelliVent-ASV) in intensive care unit: a randomized trial, Minerva Anestesiol 2016](https://pubmed.ncbi.nlm.nih.gov/26957117/)
3. [Bernardi MH et al. POSITiVE II study protocol, Trials 2024](https://doi.org/10.1186/s13063-024-08296-2)

## Flashcards — tap to reveal

**Q:** What is INTELLiVENT-ASV?
**A:** A fully closed-loop mode, based on adaptive support ventilation, that adjusts ventilation and oxygenation automatically.

**Q:** What does the clinician set?
**A:** Patient type and target ranges for end-tidal CO₂ and oxygen saturation.

**Q:** What does the ventilator adjust?
**A:** Rate, tidal volume, inspiratory time, PEEP and FiO₂.

**Q:** Which parameter does the CO₂ controller target?
**A:** End-tidal CO₂.

**Q:** What does the oxygenation controller adjust?
**A:** FiO₂ and PEEP, guided by saturation.

**Q:** Principle behind rate and tidal volume selection?
**A:** Minimal work of breathing, using the respiratory time constant.

**Q:** Patient information entered at the start?
**A:** Sex, height (for ideal body weight) and lung condition.

**Q:** Mode change needed between passive and active breathing?
**A:** No; the mode adapts automatically.

**Q:** What is Quick Wean?
**A:** An automated weaning function that reduces support, screens readiness and can run spontaneous breathing trials.

**Q:** Lung-protection parameters monitored?
**A:** Tidal volume, pressures, driving pressure and mechanical power.

**Q:** Dynamic Lung display shows?
**A:** Real-time compliance and resistance.

**Q:** ASV versus INTELLiVENT-ASV?
**A:** ASV closes the loop on ventilation only; INTELLiVENT also controls oxygenation and can run weaning.

**Q:** Target for chronic hypercapnia?
**A:** A higher end-tidal CO₂ and lower saturation range than normal.

**Q:** Target for brain injury?
**A:** Avoid hypercapnia and hypoxaemia.

**Q:** Main practical benefit shown in trials?
**A:** Fewer manual adjustments with safe ventilation.

**Q:** Bialais 2016 conclusion?
**A:** Less manual intervention, more variable PEEP and pressure, safe and effective ventilation.

**Q:** Systematic review 2021 conclusion?
**A:** As safe as conventional modes; no superiority for ventilation duration or other patient outcomes.

**Q:** Why check a blood gas with this mode?
**A:** End-tidal CO₂ may not match arterial CO₂, especially with high dead space.

**Q:** Signal dependence?
**A:** Needs reliable end-tidal CO₂ and pulse oximetry.

**Q:** Can controllers be switched off?
**A:** Yes; each can be set to manual.

**Q:** Is it proven to shorten ventilation?
**A:** No.

**Q:** What does POSITiVE II test?
**A:** Whether the mode improves quality of ventilation after cardiac surgery.
