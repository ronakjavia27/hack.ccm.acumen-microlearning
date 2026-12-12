<!-- generated from NAVA_P01_SmartCare_Advanced_Ventilation.html; edit the HTML, not this file -->

# NAVA, P0.1 and SmartCare

Mechanical ventilation · neural assist · respiratory drive · automated weaning

## Overview

**In 30 seconds:** NAVA delivers pressure in proportion to the electrical activity of the diaphragm (EAdi), so the patient's own neural drive controls timing and depth. P0.1 is the drop in airway pressure in the first 100 ms of an occluded inspiration. It is a bedside estimate of respiratory drive that most ventilators report automatically. SmartCare/PS is a closed-loop system that adjusts pressure support to keep the patient in a comfort zone of respiratory rate, tidal volume and end-tidal CO₂, and then runs an automatic spontaneous breathing trial. NAVA improves synchrony, P0.1 helps to detect too much or too little assist, and SmartCare reduces weaning time in some populations, but none has shown a clear mortality benefit.

| Feature | NAVA | P0.1 | SmartCare/PS |
| --- | --- | --- | --- |
| What it is | Ventilation mode | Bedside measurement | Automated weaning system |
| Signal | EAdi from a catheter in the oesophagus | Airway pressure at 100 ms of an occluded breath | Respiratory rate, tidal volume, end-tidal CO₂ |
| Main use | Synchrony, proportional assist | Estimate drive, detect over- or under-assist | Reduce time spent weaning |
| Needs | Compatible ventilator and EAdi catheter | Spontaneous breathing effort | Compatible ventilator and capnography |
| Main limit | Needs intact neural drive and phrenic pathway | Thresholds are study ranges, not validated targets | Benefit mainly in mixed or medical ICU populations |

## NAVA: neurally adjusted ventilatory assist

A catheter with an electrode array, placed in the oesophagus at the level of the crural diaphragm, records the electrical activity of the diaphragm (EAdi). The ventilator triggers, sizes and cycles each breath from that signal. The pressure applied is proportional to the EAdi at each moment:

**Airway pressure = NAVA level × EAdi + PEEP.** The NAVA level (cmH₂O per µV) is a gain. A higher level means the ventilator does more of the work for the same neural signal; a lower level leaves more work to the patient.

### Why it can help

- Trigger and cycle-off come from the neural signal, so delay and ineffective efforts are reduced.
- Breath size and rate follow drive, so natural variability is kept.
- The EAdi trace is a continuous drive monitor.
- Rationale for less diaphragm disuse and for lower sedation needs; clinical proof of those outcomes is limited.

### Limits and contraindications

- No assist if neural drive is absent: deep sedation, neuromuscular blockade, brain injury with loss of drive, central apnoea.
- No usable signal with phrenic nerve injury or diaphragm paralysis.
- Catheter malposition, electrical interference and oesophageal pathology (for example surgery or varices) are practical problems.
- A backup mode and apnoea settings must be set for loss of signal or drive.

**Indications often discussed:** acute hypoxaemic respiratory failure and ARDS, COPD with asynchrony, weaning, and non-invasive NAVA after extubation. In neonates and children it is used in respiratory distress syndrome, bronchopulmonary dysplasia, central hypoventilation and after congenital diaphragmatic hernia repair.

## NAVA set-up and titration

**1. Place the catheter**Insert the EAdi catheter, confirm position from the on-screen signals and check signal quality.

**2. Choose a starting NAVA level**Often 0.5 to 1.0 cmH₂O/µV, or a level that gives a peak pressure similar to the previous pressure support. Confirm with local protocol.

**3. Read the EAdi**A commonly used working range for the peak is about 5 to 15 µV. This is a practical teaching range, not a trial-proven target.

**4. Adjust the level**Peak EAdi high (above about 15 µV) with distress or large effort: the patient is under-assisted, so raise the level. Peak EAdi very low (below about 5 µV) with large tidal volume or sedation: over-assist, so lower the level.

**5. Monitor**EAdi peak and minimum, tidal volume, respiratory rate, peak pressure and comfort. Set backup ventilation and alarms.

**Weaning with NAVA:** reduce the NAVA level step by step and watch the EAdi. If the EAdi rises as support falls, the patient is taking over the work. Stop reducing when effort becomes too high.

## NAVA: evidence

**[Mixed]**

**NAVA trials**

Randomised trials in adults

**Kacmarek 2020:** 306 patients intubated for 5 days or less who were expected to need ventilation for at least 72 hours and could breathe spontaneously. NAVA gave a median of 22 ventilator-free days at day 28 versus 18 with conventional ventilation (difference 4 days, 95% CI 0 to 8, p = 0.016). Hospital deaths: 25.5% with NAVA and 30.7% with control.[1] **Hadfield 2020:** feasibility trial of NAVA versus pressure support in 77 patients at risk of prolonged ventilation; ventilator-free days were exploratory (median 15.5 versus 0).[2] **Demoule 2016:** NAVA versus pressure support in early weaning did not increase ventilator-free days (median 21 versus 17, p = 0.12) or reduce stay or mortality.[3]

NAVA is physiologically attractive and can improve ventilator-free days against a conventional control, but trials against pressure support do not show a clear clinical advantage. It is a tool for synchrony problems, not a proven routine mode.

## P0.1: airway occlusion pressure

P0.1 is the negative airway pressure generated 100 ms after the start of an inspiratory effort against a briefly occluded airway. The occlusion happens so early that the patient cannot react to it, and flow has not yet changed lung volume, so P0.1 reflects the output of the respiratory centres. Most ICU ventilators measure it automatically during spontaneous breathing, and it is a non-invasive alternative to an oesophageal balloon.[4]

### What it tells you

- High value: strong drive from load, pain, anxiety, acidosis or too little assist.
- Very low value: over-assist, over-sedation, weakness or lost drive.
- Trend it on the same ventilator in the same mode, and read it with tidal volume and respiratory rate.

### Limits

- Needs spontaneous effort; there is no value in controlled ventilation with no trigger.
- Respiratory muscle weakness and dynamic hyperinflation can make the pressure fall smaller than the drive, so a low P0.1 does not always mean low drive.
- Leak (especially non-invasive ventilation) and device-to-device differences reduce accuracy.

**Correction to the source note:** the note calls P0.1 "effort-independent" and "unaffected by compliance and resistance". It measures drive and is useful because it does not need an oesophageal balloon, but it is influenced by muscle function and hyperinflation, and it is not a precise effort measure. The note also gives an exam threshold of above 6 cmH₂O in COPD and a target of 2 to 4 cmH₂O in weaning; these could not be matched to a validated source and are not used below.

## P0.1: reference values and thresholds

| Situation | Value (cmH₂O) | Comment |
| --- | --- | --- |
| Healthy subjects at rest | About 0.5 to 1.5 | Reference range[5] |
| Stable non-intubated COPD | About 2.5 to 5.0 | Higher baseline drive[5] |
| High inspiratory effort during assisted ventilation | Above 3.5 | Sensitivity 92% and specificity 89% in one study; 80% and 77% in a later multicentre analysis[4] |
| Low inspiratory effort | 1.0 or less | Sensitivity 100% and specificity 92% for low effort in the same analysis[4] |
| Over-assistance | 1.6 or less | Modest sensitivity (62%) and specificity (87%) in one study |

An optimal target range for drive and effort during assisted ventilation has not been established. The authors of the 2018 review suggested that values in patients who are successfully liberated from ventilation could serve as a reference.[5] For weaning prediction, results are mixed: in a 130-patient study P0.1 measured during a first pressure-support trial helped little in predicting extubation failure,[6] and the P0.1 to maximal inspiratory pressure ratio has been proposed as a combined index, with a value below 0.3 associated with success.[7]

**Bedside use:** use P0.1 as a trend and a flag. A rising value with distress means too much load or too little assist. A very low value in a sedated, over-assisted patient means room to lower support. It does not replace a spontaneous breathing trial or clinical assessment.

## SmartCare/PS: automated weaning

SmartCare/PS is a knowledge-based closed-loop system on selected Dräger ventilators. Every few minutes it reads respiratory rate, tidal volume and end-tidal CO₂, classifies the patient's ventilatory state, and moves the pressure support up or down to keep them inside a "zone of respiratory comfort".

### Comfort zone (trial definitions)

- Respiratory rate: 15 to 30 breaths/min in the first feasibility work and 12 to 30 in the 2008 trial.
- Tidal volume above 300 mL (above 250 mL if body weight is under 55 kg).
- End-tidal CO₂ below 55 mmHg, or below 65 mmHg in patients with documented CO₂ retention (COPD setting).[8]
- The zone is set by the clinician; read the manufacturer's current settings.

### How it proceeds

1. Stabilise: raise or lower pressure support to bring the patient into the zone.
2. Reduce: lower support step by step while the patient stays in the zone.
3. Test: at minimal support it runs an automatic spontaneous breathing trial and, if the patient passes, signals that separation can be considered.
4. The clinician decides on extubation.

**Correction to the source note:** the note describes four classes ("optimal, suboptimal, critical, apnoea") and "8 ventilation states" with timings and pressure steps. The classification and numbers could not be matched to the manufacturer's documentation or the trials and have been left out. Use the device manual for the diagnoses and alarm logic.

**Suitable:** intubated patients on spontaneous modes, particularly in mixed or medical ICUs. **Not suitable or needs caution:** apnoea or neuromuscular blockade, haemodynamic instability, raised intracranial pressure, severe neurological impairment, and some surgical or post-cardiac-surgery populations, where benefit has not been shown.

## SmartCare: evidence

**[Mixed]**

**Automated versus non-automated weaning**

Cochrane review and meta-analysis

In 16 trials reporting weaning duration, automated closed-loop systems cut the geometric mean weaning duration by 30% (95% CI 13% to 45%), with substantial heterogeneity. Total ventilation duration fell by 10% (95% CI 3% to 16%) and ICU stay by 8% (95% CI 0% to 15%). There was no strong evidence of an effect on mortality, hospital stay, reintubation, self-extubation or non-invasive ventilation after extubation. Weaning time fell in mixed or medical ICU populations (42%, 95% CI 10% to 63%) and with SmartCare/PS (28%, 95% CI 7% to 49%), but not in surgical populations or with other systems.[9]

The gain is faster weaning in selected populations, not survival. Strict protocolised weaning by an experienced team gives similar results.

**Correction to the source note:** the note quotes "21 trials, 1676 patients", a 2.68-day reduction in weaning and a 5.7-day reduction in ICU stay, and a trial attributed to "Burns 2008". Those figures could not be matched to a source. The pooled figures above come from the review itself.

## Pitfalls

| Tool | Pitfall | Response |
| --- | --- | --- |
| NAVA | Poor signal or catheter slipped; no signal reaching the ventilator | Check catheter position and signal; the ventilator switches to backup, so set it appropriately |
| NAVA | Assuming low EAdi is always good | Low EAdi can mean over-assist or sedation; match to tidal volume, rate and comfort |
| P0.1 | Using one threshold to decide extubation | Combine with rapid shallow breathing, gas exchange, secretions, mental state and a spontaneous breathing trial |
| P0.1 | Weak muscles or hyperinflation lower the pressure change | Read with the clinical picture; consider other drive or effort measures |
| SmartCare | Treating it as autopilot | It does not replace a daily screening, a spontaneous breathing trial or ward-round review |
| SmartCare | Using it in unsuitable populations | Check the exclusions: instability, raised intracranial pressure, neuromuscular blockade |

## Pearls

- NAVA: pressure = NAVA level × EAdi + PEEP. The level is a gain; the patient sets timing and depth.
- NAVA needs neural drive and a working phrenic pathway. No drive, no assist.
- Against pressure support, NAVA trials do not show clear gains in ventilator-free days.
- P0.1 estimates respiratory drive without an oesophageal balloon. Above 3.5 cmH₂O suggests high effort; 1.0 or less suggests low effort; healthy range is about 0.5 to 1.5.
- P0.1 is not a stand-alone extubation test.
- SmartCare shortens weaning in mixed or medical ICUs, not in surgical populations, and has no clear effect on mortality or reintubation.

## Sources

Trial and review summaries retrieved 2026-12-08. Thresholds from studies are study ranges, not guideline cut-offs. Titration ranges for NAVA are practical teaching ranges. Confirm with local protocol.

1. [Neurally adjusted ventilatory assist in acute respiratory failure: a randomized controlled trial, Intensive Care Med 2020](https://link.springer.com/content/pdf/10.1007/s00134-020-06181-5.pdf)
2. [Neurally adjusted ventilatory assist versus pressure support ventilation: randomized feasibility trial, Crit Care 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7224141)
3. [Comparison of NAVA and pressure support during the early phase of weaning from mechanical ventilation: randomised controlled study, Crit Care 2016](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4798043/)
4. [Airway occlusion pressure as an estimate of respiratory drive and inspiratory effort during assisted ventilation, Am J Respir Crit Care Med 2020](https://pubmed.ncbi.nlm.nih.gov/32097569/)
5. [Importance of monitoring respiratory drive during mechanical ventilation, Intensive Care Med 2018](https://link.springer.com/doi/10.1007/s00134-018-5045-8)
6. [P0.1 and prediction of extubation failure after a first pressure-support trial (130 patients), Intensive Care Med 2003](https://link.springer.com/article/10.1007/s00134-003-2070-y)
7. [Indices used to predict success for weaning and ventilator discontinuation (table)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7560807/table/tbl2)
8. [SmartCare/PS product information, Dräger](https://www.draeger.com/Content/Documents/Content/smartcare-ps-po-5382-en.pdf)
9. [Automated versus non-automated weaning for reducing the duration of mechanical ventilation for critically ill adults and children: Cochrane systematic review and meta-analysis, Crit Care 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4344786)

## Flashcards — tap to reveal

**Q:** What does NAVA use to control the ventilator?
**A:** The electrical activity of the diaphragm (EAdi) from an oesophageal catheter.

**Q:** NAVA pressure equation?
**A:** Airway pressure = NAVA level × EAdi + PEEP.

**Q:** What does a higher NAVA level do?
**A:** More ventilator work for the same neural signal; less patient work.

**Q:** Commonly used peak EAdi working range?
**A:** About 5 to 15 µV (teaching range).

**Q:** EAdi persistently high with distress?
**A:** Under-assist: raise the NAVA level.

**Q:** EAdi very low with large tidal volume?
**A:** Over-assist or sedation: lower the NAVA level.

**Q:** When does NAVA fail to assist?
**A:** When neural drive is absent or the phrenic nerve or diaphragm is not working.

**Q:** Key trial showing NAVA benefit?
**A:** Kacmarek 2020: ventilator-free days 22 versus 18 at day 28 against conventional ventilation (p = 0.016).

**Q:** NAVA versus pressure support in early weaning (Demoule)?
**A:** No significant gain in ventilator-free days (21 versus 17, p = 0.12).

**Q:** Definition of P0.1?
**A:** Negative airway pressure 100 ms after the start of an inspiratory effort against an occluded airway.

**Q:** What does P0.1 estimate?
**A:** Respiratory drive, without an oesophageal balloon.

**Q:** P0.1 in healthy subjects?
**A:** About 0.5 to 1.5 cmH₂O.

**Q:** P0.1 above which suggests high inspiratory effort?
**A:** Above 3.5 cmH₂O.

**Q:** P0.1 value suggesting low effort?
**A:** 1.0 cmH₂O or less.

**Q:** P0.1 value suggested for over-assistance in one study?
**A:** 1.6 cmH₂O or less (modest sensitivity).

**Q:** Why is P0.1 not "effort-independent"?
**A:** Muscle weakness and hyperinflation change the pressure fall, so it is an estimate of drive, not an exact effort measure.

**Q:** Can P0.1 alone predict extubation failure?
**A:** No; its predictive value is mixed, so combine it with other indices and a trial.

**Q:** P0.1 to maximal inspiratory pressure ratio proposed for success?
**A:** Below 0.3.

**Q:** What does SmartCare/PS adjust?
**A:** Pressure support, to keep the patient in a respiratory comfort zone.

**Q:** Three signals SmartCare monitors?
**A:** Respiratory rate, tidal volume and end-tidal CO₂.

**Q:** End-tidal CO₂ limit in the comfort zone?
**A:** Below 55 mmHg; below 65 mmHg with documented CO₂ retention.

**Q:** Tidal volume limit in the comfort zone?
**A:** Above 300 mL, or above 250 mL if body weight is under 55 kg.

**Q:** Last step of the SmartCare sequence?
**A:** An automatic spontaneous breathing trial at minimal support; the clinician then decides on extubation.

**Q:** Pooled effect of automated weaning on weaning duration?
**A:** 30% shorter (95% CI 13% to 45%), with high heterogeneity.

**Q:** Effect of automated weaning on total ventilation and ICU stay?
**A:** About 10% and 8% shorter, respectively.

**Q:** Where does SmartCare not shorten weaning?
**A:** In surgical populations and with other systems in the review.

**Q:** Does SmartCare reduce mortality or reintubation?
**A:** No clear effect on either.
