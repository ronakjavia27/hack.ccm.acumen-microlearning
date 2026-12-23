<!-- hcm-bundle: pr-mon-ic | uid: 85fmwr55 | rev: 2 | dialect: 1 -->
---
title: "Indirect calorimetry (IC)"
h1: "Indirect calorimetry (IC)"
subtitle: "Measures O₂ consumption and CO₂ production from inspired and expired gas → resting energy expenditure (Weir equation) and respiratory quotient. The reference method for ICU energy targets."
system: "Point-of-Care Lab & Metabolic Monitoring"
subtopic: "Indirect calorimetry (IC)"
chips: ["A4", "Point-of-Care Lab & Metabolic Monitoring"]
footer: "Values are typical adult figures; device models, reagents and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 804
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

REE = (3.941 VO₂ + 1.106 VCO₂) × 1.44 · RQ 0.7–1.0 · steady state CV <10% · FiO₂ <0.6–0.7
:::

::: card gl2
#### Must-quote

ESPEN 2023 (≤70% early, 80–100% after day 3)[^1] · TICACOS 2011[^2] · TARGET Protein 2025[^3]
:::

::: card gl3
#### Classic trap

Air leaks, high FiO₂, CRRT and ECMO all make readings wrong (for CRRT one small study disagrees: see section 3)
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Gas exchange reflects substrate oxidation: VO₂ = V̇i × FiO₂ − V̇e × FeO₂; VCO₂ = V̇e × FeCO₂ (Haldane transformation corrects for inspired/expired volume differences).
- **Weir equation**: REE (kcal/day) = \[3.941 × VO₂ + 1.106 × VCO₂ (mL/min)\] × 1.44 (− 2.17 × urinary urea nitrogen, usually omitted).
- **RQ = VCO₂/VO₂**: fat 0.7, protein 0.8, carbohydrate 1.0, >1.0 lipogenesis (overfeeding); outside 0.67–1.3 → measurement error.
- Without IC: **VCO₂-based EE** = VCO₂ (mL/min) × 8.19 (from ventilator) — better than predictive equations;[^4] equations err by ±20–30%.

::: grid flow
::: card fs hd
Oxidising food uses O₂ and makes CO₂
:::

::: card fs
Measure flow and the O₂ and CO₂ in inspired and expired gas
:::

::: card fs
VO₂ and VCO₂ (mL/min)
:::

::: card fs go
Weir equation → energy expenditure; VCO₂/VO₂ → RQ
:::
:::

**Why RQ is weak for feeding decisions**: in 263 patients, a **non-protein** RQ above 1.0 picked up overfeeding with only 38.5% sensitivity. Use it mainly to check that a study is physiologically believable.[^5]

## 2 · Components {#components toc="2 Components"}

- Fast **paramagnetic O₂** and **infrared CO₂** analysers · flow sensor (pneumotachograph/turbine) · mixing chamber or breath-by-breath sampling · connection to ventilator circuit (between Y-piece and ETT, or exhaust) · **canopy hood** for spontaneously breathing patients · calibration gases (e.g., 16% O₂/5% CO₂) and flow syringe.
- Examples: Q-NRG+ (COSMED), GE E-sCOVX module.

| Part | What it does |
| --- | --- |
| O₂ analyser | Measures the small fall in O₂ between inspired and expired gas |
| CO₂ analyser | Measures the rise in CO₂ |
| Flow sensor | Turns gas fractions into volumes per minute |
| Mixing chamber or breath-by-breath sampling | Gives a representative expired sample |
| Canopy hood | Collects all expired gas from a spontaneously breathing patient[^6] |
| Calibration gas and syringe | Set the gas analysers and the flow sensor |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Mechanically ventilated patients >3–4 days, prolonged ICU stay
- Obesity, underweight, burns, trauma, TBI, sepsis — where equations fail
- Suspected over-/underfeeding (RQ), weaning failure due to CO₂ load
- Long-stay/chronic critical illness
:::

::: card
#### Contraindications / invalid measurement

- **FiO₂ >0.6–0.7** (O₂ difference too small)
- **Air leaks**: bronchopleural fistula, bubbling chest drain, ETT cuff leak, NIV mask leak
- **ECMO** (gas exchange at membrane unless both measured), **CRRT** (CO₂/bicarbonate removal)
- Unstable haemodynamics, recent ventilator change, iNO, agitation/shivering
:::
:::

| Why it fails | Reason |
| --- | --- |
| High FiO₂ | The inspired−expired O₂ difference is small against analyser error; one review puts the limit at 0.8[^6] |
| Leak | Gas escapes before it is measured |
| High PEEP (>10 cmH₂O), other gases | Listed limits in the same review[^6] |
| ECMO | Much of the gas exchange happens in the membrane: measure both and add[^7] |
| CRRT | CO₂ and bicarbonate leave in the filter. In 10 patients on citrate haemofiltration this changed REE by only 2–3%, too little to correct[^8] |
{: noclass}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Warm-up and calibration · patient at rest, 30–60 min after interventions/feeding changes, no physiotherapy · ventilator settings stable.
- **Steady state**: ≥5 min with VO₂ and VCO₂ coefficient of variation <10% → take mean as REE. A validation study defined it instead as 5 consecutive minutes in which VO₂ and VCO₂ **change** by <10%.[^9]
- Normal REE ~20–25 kcal/kg/day; VO₂ ~250 mL/min (3–4 mL/kg/min); VCO₂ ~200 mL/min.
- **Repeat** 2–3 times per week (or after major change).

#### Energy targets in ICU (ESPEN 2023)

::: grid flow
::: card fs q
Indirect calorimetry available and valid?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs go
Days 1–3: ≤70% of measured EE · After day 3: 80–100% · repeat IC
:::
:::

::: card
[NO]{.lab}

::: card fs
VCO₂ × 8.19 from ventilator, or 20–25 kcal/kg/day; hypocaloric early (≤70%)
:::
:::
:::

::: card fs
Protein: progress to ~1.3 g/kg/day · avoid high early protein in AKI/unstable patients[^10] · no benefit of high protein in trials (EFFORT, PRECISe, TARGET)[^11][^3]
:::

::: card fs
Count non-nutritional calories (propofol ~1.1 kcal/mL, dextrose, citrate)
:::
:::

- **If that change-based steady state is not reached**: with low variability (VO₂ CV ≤9%) a 30-minute recording is enough; with higher variability record 60 minutes or longer.[^9] Do not add an "activity factor" to the steady-state value.[^9]
- **Why repeat**: energy use changes with fever, sedation and recovery; every 2–3 days if changing quickly.[^6]
- **If only the ventilator's VCO₂ is available**: it needs an assumed or calculated RQ. One validation, using the RQ of the feed, read about 141 kcal/day (7.7%) above calorimetry and was still more precise than the equations.[^4]

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Cause to think of | Fix |
| --- | --- | --- |
| RQ <0.67 or >1.3 | Measurement error: leak, calibration, unstable patient | Correct the cause and repeat |
| No steady state | Agitation, shivering, cough, fever, changing sedative or vasoactive doses,[^6] ventilator changes | Sedate/settle, extend measurement |
| High CV of readings | Water vapour in sample line, leak, wrong connection | Check the line, water trap and connections |
| Very high RQ (>1) | Overfeeding (carbohydrate) or hyperventilation | Check intake and PaCO₂; do not adjust feeds on RQ alone[^5] |
| Very low RQ | Starvation/ketosis, hypoventilation, CO₂ removal (CRRT/ECMO) | Interpret with feeding history and circuit settings |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

- Minimal risk from the measurement itself.

| Phase · problem | Prevent → manage |
| --- | --- |
| == Connecting |
| Circuit disconnection (derecruitment) | Check whether PEEP can be lost → clamp or pause as local policy, reconnect promptly |
| Added dead space/resistance | Use the adapter meant for the size of patient → remove if not tolerated |
| == Measuring |
| Sampling-line contamination | Clean or single-use parts as the maker states |
| == Acting on the result |
| Acting on invalid values: overfeeding → hyperglycaemia, CO₂ load | Check validity first → recheck intake and repeat |
| Refeeding syndrome in the malnourished | Raise energy slowly, watch phosphate, K⁺, Mg²⁺ |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Cost, availability, training; many ICU patients have invalid conditions; measures EE, not the optimal intake.
- **TICACOS** (Singer, ICM 2011): IC-guided feeding — trend to lower hospital mortality, but more ventilation days and infections. **EAT-ICU** (Allingstrup, ICM 2017): no benefit of early goal-directed (IC-based) nutrition.
- Meta-analyses (e.g., Pertzov, Eur J Clin Nutr 2022): IC-guided energy associated with lower short-term mortality (low certainty).[^12][^13]
- **ESPEN 2023** (Singer, Clin Nutr): IC recommended when available; avoid early full feeding.[^1]
- Protein: **EFFORT Protein** (Heyland, Lancet 2023), **PRECISe** (Bels, Lancet 2024), **TARGET Protein** (Summers, JAMA 2025) — no benefit of high protein; **NUTRIREA-3** (Reignier, Lancet Respir Med 2023): low calorie/protein early → faster readiness for discharge.[^14]

| Trial | Design | Outcome and take-home |
| --- | --- | --- |
| TICACOS 2011[^2] | 130 ventilated, IC vs weight-based target | Hospital mortality 32.3% vs 47.7% (p = 0.058); ventilation 16.1 vs 10.5 days, ICU stay 17.2 vs 11.7 days |
| EAT-ICU 2017[^15] | 203 ventilated, early IC-guided vs standard | No difference in physical quality of life at 6 months or mortality |
| Duan 2021[^13] | 8 trials, 991 patients | Short-term mortality RR 0.77 with IC guidance |
| Pertzov 2022[^12] | 4 trials, 1052 patients | 28-day mortality RR 0.79; no 90-day difference |
| EFFORT 2023[^10] | 1301, protein ≥2.2 vs ≤1.2 g/kg/day | No benefit; possible harm with AKI or high organ-failure scores |
| PRECISe 2024[^11] | 935, protein 2.0 vs 1.3 g/kg/day | Worse quality of life and more gut intolerance with high protein |
| TARGET Protein 2025[^3] | 3397, higher vs usual protein formula | No gain in days alive out of hospital |
| NUTRIREA-3 2023[^14] | 3044 ventilated with shock, low vs standard early intake | Same mortality; ready to leave ICU sooner, fewer gut complications |
{: noclass}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask What does indirect calorimetry measure and how is energy derived?
Oxygen consumption and CO₂ production from gas concentrations and flow; the Weir equation converts them to kcal/day. It is indirect because heat itself is not measured.
:::

::: ask What do RQ values mean?
About 0.7 fat, 0.8 protein, 1.0 carbohydrate, above 1.0 lipogenesis. Outside about 0.67–1.3 suspect the measurement. Do not fine-tune feeds on RQ.[^5]
:::

::: ask When is the result invalid?
Leaks, very high FiO₂, unstable patient or ventilator, and ECMO unless the membrane is measured too.[^6][^7]
:::

::: ask How long do you measure?
To a steady state: usually quoted as ≥5 min with a coefficient of variation below 10%; one validation used 5 minutes in which VO₂ and VCO₂ change by less than 10%. If not reached, record 30 minutes when variability is low and 60 or more when it is high.[^9]
:::

::: ask Measured energy expenditure is 2000 kcal on day 2. What do you prescribe?
Not the full amount: up to about 70% in days 1–3, including propofol, glucose and citrate calories, rising to 80–100% after day 3.[^1]
:::

::: ask Has calorimetry-guided feeding been shown to save lives?
Possibly in the short term, at low certainty: two meta-analyses show lower short-term mortality, while single trials were small or neutral.[^13][^12][^2][^15]
:::

## References {#refs toc="Refs"}

::: refs
Singer P et al. ESPEN practical and partially revised guideline: clinical nutrition in the ICU. Clin Nutr 2023;42:1671-89. PMID 37517372. [doi:10.1016/j.clnu.2023.07.011](https://doi.org/10.1016/j.clnu.2023.07.011)
Singer P et al. The tight calorie control study (TICACOS). Intensive Care Med 2011;37:601-9. PMID 21340655. [doi:10.1007/s00134-011-2146-z](https://doi.org/10.1007/s00134-011-2146-z)
Summers MJ et al. TARGET Protein. JAMA 2025;334:319-28. PMID 40495743. [doi:10.1001/jama.2025.9110](https://doi.org/10.1001/jama.2025.9110)
Stapel SN et al. Ventilator-derived CO2 production to assess energy expenditure. Crit Care 2015;19:370. PMID 26494245. [doi:10.1186/s13054-015-1087-2](https://doi.org/10.1186/s13054-015-1087-2)
McClave SA et al. Clinical use of the respiratory quotient from indirect calorimetry. JPEN 2003;27:21-6. PMID 12549594. [doi:10.1177/014860710302700121](https://doi.org/10.1177/014860710302700121)
Delsoglio M et al. Indirect calorimetry in clinical practice. J Clin Med 2019;8:1387. PMID 31491883. [doi:10.3390/jcm8091387](https://doi.org/10.3390/jcm8091387)
De Waele E et al. Measuring resting energy expenditure during ECMO. Acta Anaesthesiol Scand 2015;59:1296-302. PMID 26046372. [doi:10.1111/aas.12564](https://doi.org/10.1111/aas.12564)
Jonckheer J et al. MECCIAS: CVVH and indirect calorimetry. Clin Nutr 2020;39:3797-803. PMID 32371095. [doi:10.1016/j.clnu.2020.04.017](https://doi.org/10.1016/j.clnu.2020.04.017)
McClave SA et al. Achievement of steady state optimizes results of indirect calorimetry. JPEN 2003;27:16-20. PMID 12549593. [doi:10.1177/014860710302700116](https://doi.org/10.1177/014860710302700116)
Heyland DK et al. EFFORT Protein. Lancet 2023;401:568-76. PMID 36708732. [doi:10.1016/S0140-6736(22)02469-2](https://doi.org/10.1016/S0140-6736%2822%2902469-2)
Bels JLM et al. PRECISe. Lancet 2024;404:659-69. PMID 39153816. [doi:10.1016/S0140-6736(24)01304-7](https://doi.org/10.1016/S0140-6736%2824%2901304-7)
Pertzov B et al. Indirect calorimetry guided isocaloric nutrition and mortality: meta-analysis. Eur J Clin Nutr 2022;76:5-15. PMID 34131296. [doi:10.1038/s41430-021-00919-0](https://doi.org/10.1038/s41430-021-00919-0)
Duan JY et al. Energy delivery guided by indirect calorimetry: meta-analysis. Crit Care 2021;25:88. PMID 33639997. [doi:10.1186/s13054-021-03508-6](https://doi.org/10.1186/s13054-021-03508-6)
Reignier J et al. NUTRIREA-3. Lancet Respir Med 2023;11:602-12. PMID 36958363. [doi:10.1016/S2213-2600(23)00092-9](https://doi.org/10.1016/S2213-2600%2823%2900092-9)
Allingstrup MJ et al. EAT-ICU. Intensive Care Med 2017;43:1637-47. PMID 28936712. [doi:10.1007/s00134-017-4880-3](https://doi.org/10.1007/s00134-017-4880-3)
:::
