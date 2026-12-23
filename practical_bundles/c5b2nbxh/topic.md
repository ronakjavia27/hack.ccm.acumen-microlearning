<!-- hcm-bundle: pr-haemo-scvo2 | uid: c5b2nbxh | rev: 1 | dialect: 1 -->
---
title: "ScvO₂ (central venous oximetry) catheter"
h1: "ScvO₂ (central venous oximetry) catheter"
subtitle: "CVC with fibreoptic channel measuring SVC haemoglobin saturation continuously by reflection spectrophotometry · surrogate of SvO₂ → global O₂ delivery vs consumption."
system: "Tissue Oxygenation & Ultrasound"
subtopic: "ScvO₂ (central venous oximetry) catheter"
chips: ["C1", "Tissue Oxygenation & Ultrasound"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1301
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

ScvO₂ ~70 to 75% · SvO₂ 65 to 75% · Pv–aCO₂ <6 mmHg · CO₂ gap / O₂ content difference >1.4 suggests anaerobic metabolism · recalibrate every 24 h
:::

::: card gl2
#### Must-quote

ScvO₂ is a balance of oxygen supply and demand. A normal value does not exclude hypoperfusion.
:::

::: card gl3
#### Classic trap

Quoting Rivers as current practice: ProCESS, ARISE, ProMISe and PRISM showed no benefit from the protocol.[^1]
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Reflection spectrophotometry**: light at two or three wavelengths (red and infrared) sent down a fibre; oxy- and deoxy-Hb absorb/reflect differently; returning light via second fibre → % saturation, updated every few seconds.
- **Fick rearranged**: SvO₂ = SaO₂ − VO₂ / (CO × Hb × 1.34 × 10) → falls if **CO, Hb or SaO₂ fall** or **VO₂ rises**.
- **ScvO₂ vs SvO₂**: normally ScvO₂ is 2–3% *lower* (brain extracts more; SVC blood excludes coronary sinus and IVC). In **shock** ScvO₂ is higher than SvO₂ by ~5–8% (splanchnic/renal vasoconstriction lowers IVC saturation). They trend together but are not interchangeable.

**In the critically ill the usual order is ScvO₂ above SvO₂.** Continuous monitoring found central higher by 7 ± 4 points, and the two moved together in 90% of SvO₂ changes over 5%.[^2] Paired samples from 53 ICU patients differed by 5.2 ± 5.1 points, and those authors judged the values not equivalent.[^3]

## 2 · Components {#components toc="2 Components"}

| Part | Function |
| --- | --- |
| Multi-lumen CVC with integrated fibreoptic bundle (e.g., PreSep 8.5 Fr) | Carries light to the blood and back, and keeps infusion lumens |
| **Or** a fibreoptic probe passed through a CVC lumen (e.g., CeVOX with PiCCO) | Adds oximetry to a line that is already in |
| **Optical module** (light source + photodetector) | Emits set wavelengths and reads what returns |
| Monitor with **signal quality indicator (SQI)** | Shows the trend; SQI says whether to believe it |
| Intermittent alternative: blood gas from the distal CVC lumen (co-oximetry) | The reference method; needs only a CVC |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Septic/cardiogenic shock — adequacy of DO₂ with lactate, CRT, **Pv–aCO₂ gap**
- High-risk surgery/cardiac surgery post-op monitoring
- Guide to transfusion/inotropes when DO₂ is limiting
:::

::: card
#### Contraindications

- As for CVC (site infection, thrombosis, SVC syndrome)
- Interpretation unreliable: **tip in RA** (coronary sinus blood ↓), femoral placement (IVC sample), left-to-right shunts, cyanide/CO poisoning, carboxy/methaemoglobinaemia
:::
:::

**Why measure**: the saturation falls when tissues have to extract more, so it can warn that supply is not meeting demand while blood pressure still looks acceptable.

**Why it misleads**: an RA or femoral tip samples a different blood mix; a shunt adds oxygenated blood; with cyanide the tissues cannot take oxygen up.

One review advises a tip close to or within the RA to reduce measurement error.[^4] For line safety the usual position stays the lower SVC/cavo-atrial junction.

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Value | Normal / target | Interpretation |
| --- | --- | --- |
| ScvO₂ | ~70–75% (>70%) | <70% → DO₂ insufficient (low CO, anaemia, hypoxaemia) or high VO₂ (fever, shivering, pain, agitation) |
| SvO₂ | 65–75% | True mixed venous (PAC) |
| High ScvO₂ (>80%) | — | Impaired extraction: sepsis/microcirculatory shunting, high-output state, cyanide, hypothermia/sedation, L→R shunt, catheter artefact — **normal ScvO₂ does not exclude hypoperfusion** |
| **Pv–aCO₂ gap** | <6 mmHg | >6 → inadequate flow even if ScvO₂ normal |
| Pv–aCO₂ / Ca–vO₂ ratio | <1.0–1.4 | High → anaerobic metabolism |
| O₂ extraction ratio | 22–30% | >30–40% → supply-dependent risk |
{: noclass}

- **Calibration**: in-vitro (reference cup) before insertion; **in-vivo** with co-oximetry blood gas after insertion and **every 24 h**; update Hb when it changes significantly; recalibrate if values disagree with blood gas by >4–5%.
- Tip in SVC (not RA) — check CXR.

**What the numbers have been shown to mean**

- **Both extremes are bad**: in 619 ED patients with sepsis, mortality was 21% when the maximum ScvO₂ was 71 to 89%, 40% when it stayed below 70% and 34% when it reached 90 to 100%.[^5]
- **CO₂ gap with a "good" ScvO₂**: in 50 resuscitated septic patients above 70%, a gap over 6 mmHg went with lower cardiac index (2.7 vs 4.3) and slower lactate clearance.[^6]
- **Microcirculation**: a mixed venous gap tracked sublingual perfusion rather than global haemodynamics in 75 patients.[^7]
- **Ratio >1.4** predicted raised lactate in a retrospective PA-catheter series (positive predictive value 86%, negative 80%).[^8]
- **Sensor accuracy**: against co-oximetry the mean difference was 0.15% and was not significantly affected by Hb, haematocrit, pH, temperature or infusions.[^2] A low Hb still lowers the true saturation.

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Alarm / problem | Cause | Fix |
| --- | --- | --- |
| Low SQI / "light intensity" | Tip against vessel wall, kink, clot/fibrin over optics, blood flow low | Aspirate first (do not push a clot in), then flush lumen, reposition; check catheter not wedged |
| Value differs from blood gas | Drift, Hb changed | In-vivo recalibration, update Hb |
| Sudden fall | Real (↓CO, bleeding, desaturation, ↑VO₂) vs artefact | Check patient first: SpO₂, BP, Hb, temperature, pain |
| Spuriously high | Tip in RA near TV, infusion running through the same lumen | Check position; draw sample with infusions paused |
{: noclass}

::: grid fork
::: card
[LOW OR FALLING]{.lab}

::: card fs q
Real? Patient, SQI, tip position, blood gas from the distal lumen
:::

::: card fs
Supply: SaO₂ → Hb → cardiac output
:::

::: card fs
Demand: fever, shivering, pain, agitation, work of breathing
:::

::: card fs go
Treat the cause found; recheck with lactate and CRT
:::
:::

::: card
[NORMAL OR HIGH, LACTATE STILL RAISED]{.lab}

::: card fs q
Do not call it resuscitated
:::

::: card fs
Check Pv–aCO₂ gap and capillary refill time
:::

::: card fs st
Look for poor extraction, regional ischaemia and other causes of lactate
:::
:::
:::

## 6 · Complications {#complications toc="6 Complications"}

| Phase · risk | Prevent → manage |
| --- | --- |
| == Insertion |
| All CVC complications, mechanical (arterial puncture, pneumothorax, arrhythmia) | Real-time ultrasound, check the tip → see the CVC page |
| == In use |
| Infection and thrombosis; larger catheter diameter → thrombosis risk | Bundle, smallest suitable catheter, daily review → cultures, ultrasound, remove |
| Over-treatment (transfusion/inotropes) chasing a number | Read the value with lactate, CRT and the patient |
| Optical module heat/pressure injury (rare) | Keep the module off the skin → inspect |
| == Removal |
| Air embolism, bleeding | Head-down, occlusive dressing, firm pressure |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Global marker; normal/high values don't exclude regional hypoperfusion; needs calibration; affected by Hb changes and catheter position.

**ProCESS (2014), ARISE (2014), ProMISe (2015)** and their pooled analysis: EGDT gave no mortality benefit over usual care.

| Evidence | Finding → take-home |
| --- | --- |
| **Rivers (NEJM 2001)**, 263 patients, one ED | EGDT targeting ScvO₂ ≥70% ↓ mortality (30.5% vs 46.5%)[^9] |
| **ProCESS (2014)**, 1341 patients, 31 EDs | 60-day mortality: EGDT 21.0%, protocol without central monitoring 18.2%, usual care 18.9%[^10] |
| **ARISE (2014)**, 1600 patients | 90-day mortality 18.6% vs 18.8%[^11] |
| **ProMISe (2015)**, 1260 patients | 90-day mortality 29.5% vs 29.2%[^12] |
| **PRISM** meta-analysis (2017), 3723 patients | EGDT no mortality benefit vs usual care, also in the sickest; higher cost[^1] |
| **Gattinoni (NEJM 1995)**, 762 patients | SvO₂-targeted therapy no benefit[^13] |
| **ANDROMEDA-SHOCK (2019)**, 424 patients | CRT vs lactate: 28-day mortality 34.9% vs 43.4% (P = 0.06), not significant[^14] |
| **ANDROMEDA-SHOCK-2 (2025)**, 1467 analysed | CRT protocol vs **usual care**: win ratio 1.16, mainly shorter organ support[^15] |
{: .fit}

**ANDROMEDA-SHOCK (2019) & -2 (2025)**: CRT-based strategies at least as good as lactate-based; only the 2019 trial compared them head to head.

**Guidelines**

- **ESICM 2025**: with a CVC in place, measure serial (central) venous oxygen saturation and the veno-arterial CO₂ difference (ungraded good practice statement).[^16]
- **SSC 2026**: lactate (serial) and CRT (adjunct) to guide resuscitation;[^17] ScvO₂ only as supporting marker of hypoperfusion (e.g., when deciding on inotropes).

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Why is ScvO₂ not the same as SvO₂?
SvO₂ is sampled in the pulmonary artery, after SVC, IVC and coronary sinus blood have mixed. ScvO₂ sees mainly the upper body. In ICU cohorts it ran about 5 to 7 points higher:[^3][^2] follow its trend, and do not put it into Fick calculations as if it were SvO₂.
:::

::: ask ScvO₂ is 55% in septic shock. What do you do?
First confirm it: tip position, signal quality and a distal blood gas. Then go through arterial saturation, haemoglobin, cardiac output and oxygen demand, and correct what is abnormal. Do not transfuse or start dobutamine just to reach 70%: the protocol built on that target did not beat usual care.[^1]
:::

::: ask ScvO₂ is 85% and lactate 6 mmol/L. Is the patient safe?
No. A high value can mean tissues are not extracting oxygen, or an artefact. In sepsis a maximum of 90% or more carried higher mortality than the middle range.[^5] Check the CO₂ gap, capillary refill and the source of the lactate.
:::

::: ask What does the venous to arterial CO₂ gap add?
CO₂ accumulates when venous blood flow is too low to clear it, so a gap over 6 mmHg suggests inadequate flow even if ScvO₂ looks normal.[^6] Dividing it by the arteriovenous O₂ content difference helps to pick out anaerobic metabolism.[^8]
:::

::: ask Why did ProCESS not reproduce Rivers?
Its authors point to a Rivers cohort that was slightly older, with more heart and liver disease and higher lactate, a much lower starting ScvO₂ there (mean 49% against 71%, measured after a fluid bolus in ProCESS, so not strictly comparable) and better general care since.[^10]
:::

::: ask Does continuous ScvO₂ monitoring itself save lives?
Not shown. A 2005 review found no study proving that venous oximetry monitoring lowers mortality;[^18] the benefit then claimed for early goal-directed therapy was not confirmed.[^1]
:::

## References {#refs toc="Refs"}

::: refs
PRISM Investigators. Early, goal-directed therapy for septic shock: a patient-level meta-analysis. N Engl J Med 2017;376:2223-34. PMID 28320242. [doi:10.1056/NEJMoa1701380](https://doi.org/10.1056/NEJMoa1701380)
Reinhart K et al. Continuous central venous and pulmonary artery oxygen saturation monitoring in the critically ill. Intensive Care Med 2004;30:1572-8. PMID 15197435. [doi:10.1007/s00134-004-2337-y](https://doi.org/10.1007/s00134-004-2337-y)
Chawla LS et al. Lack of equivalence between central and mixed venous oxygen saturation. Chest 2004;126:1891-6. PMID 15596689. [doi:10.1378/chest.126.6.1891](https://doi.org/10.1378/chest.126.6.1891)
Walley KR. Use of central venous oxygen saturation to guide therapy. Am J Respir Crit Care Med 2011;184:514-20. PMID 21177882. [doi:10.1164/rccm.201010-1584CI](https://doi.org/10.1164/rccm.201010-1584CI)
Pope JV et al. Central venous oxygen saturation as a predictor of mortality in sepsis. Ann Emerg Med 2010;55:40-6. PMID 19854541. [doi:10.1016/j.annemergmed.2009.08.014](https://doi.org/10.1016/j.annemergmed.2009.08.014)
Vallée F et al. Central venous-to-arterial carbon dioxide difference in septic shock. Intensive Care Med 2008;34:2218-25. PMID 18607565. [doi:10.1007/s00134-008-1199-0](https://doi.org/10.1007/s00134-008-1199-0)
Ospina-Tascón GA et al. Venous-to-arterial carbon dioxide differences and the microcirculation in septic shock. Intensive Care Med 2016;42:211-21. PMID 26578172. [doi:10.1007/s00134-015-4133-2](https://doi.org/10.1007/s00134-015-4133-2)
Mekontso-Dessap A et al. Venoarterial PCO2 difference with arteriovenous O2 content difference to detect anaerobic metabolism. Intensive Care Med 2002;28:272-7. PMID 11904655. [doi:10.1007/s00134-002-1215-8](https://doi.org/10.1007/s00134-002-1215-8)
Rivers E et al. Early goal-directed therapy in severe sepsis and septic shock. N Engl J Med 2001;345:1368-77. PMID 11794169. [doi:10.1056/NEJMoa010307](https://doi.org/10.1056/NEJMoa010307)
ProCESS Investigators. A randomized trial of protocol-based care for early septic shock. N Engl J Med 2014;370:1683-93. PMID 24635773. [doi:10.1056/NEJMoa1401602](https://doi.org/10.1056/NEJMoa1401602)
ARISE Investigators. Goal-directed resuscitation for patients with early septic shock. N Engl J Med 2014;371:1496-506. PMID 25272316. [doi:10.1056/NEJMoa1404380](https://doi.org/10.1056/NEJMoa1404380)
Mouncey PR et al. Trial of early, goal-directed resuscitation for septic shock. N Engl J Med 2015;372:1301-11. PMID 25776532. [doi:10.1056/NEJMoa1500896](https://doi.org/10.1056/NEJMoa1500896)
Gattinoni L et al. A trial of goal-oriented hemodynamic therapy in critically ill patients. N Engl J Med 1995;333:1025-32. PMID 7675044. [doi:10.1056/NEJM199510193331601](https://doi.org/10.1056/NEJM199510193331601)
Hernández G et al. ANDROMEDA-SHOCK. JAMA 2019;321:654-64. PMID 30772908. [doi:10.1001/jama.2019.0071](https://doi.org/10.1001/jama.2019.0071)
ANDROMEDA-SHOCK-2 Investigators. Personalised resuscitation targeting capillary refill time in early septic shock. JAMA 2025;334:1988-99. PMID 41159835. [doi:10.1001/jama.2025.20402](https://doi.org/10.1001/jama.2025.20402)
Monnet X et al. ESICM guidelines on circulatory shock and hemodynamic monitoring 2025. Intensive Care Med 2025;51:1971-2012. PMID 41236566. [doi:10.1007/s00134-025-08137-z](https://doi.org/10.1007/s00134-025-08137-z)
Prescott HC et al. Surviving Sepsis Campaign adult guidelines 2026. Crit Care Med 2026;54:725-812. PMID 41869847. [doi:10.1097/CCM.0000000000007075](https://doi.org/10.1097/CCM.0000000000007075)
Reinhart K, Bloos F. The value of venous oximetry. Curr Opin Crit Care 2005;11:259-63. PMID 15928476. [doi:10.1097/01.ccx.0000158092.64795.cf](https://doi.org/10.1097/01.ccx.0000158092.64795.cf)
:::
