<!-- hcm-bundle: pr-mon-ic | uid: 85fmwr55 | rev: 0 | dialect: 1 -->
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

ESPEN 2023 (≤70% early, 80–100% after day 3) · TICACOS 2011 · TARGET Protein 2025
:::

::: card gl3
#### Classic trap

Air leaks, high FiO₂, CRRT and ECMO all make readings wrong
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Gas exchange reflects substrate oxidation: VO₂ = V̇i × FiO₂ − V̇e × FeO₂; VCO₂ = V̇e × FeCO₂ (Haldane transformation corrects for inspired/expired volume differences).
- **Weir equation**: REE (kcal/day) = \[3.941 × VO₂ + 1.106 × VCO₂ (mL/min)\] × 1.44 (− 2.17 × urinary urea nitrogen, usually omitted).
- **RQ = VCO₂/VO₂**: fat 0.7, protein 0.8, carbohydrate 1.0, >1.0 lipogenesis (overfeeding); outside 0.67–1.3 → measurement error.
- Without IC: **VCO₂-based EE** = VCO₂ (mL/min) × 8.19 (from ventilator) — better than predictive equations; equations err by ±20–30%.

## 2 · Components {#components toc="2 Components"}

- Fast **paramagnetic O₂** and **infrared CO₂** analysers · flow sensor (pneumotachograph/turbine) · mixing chamber or breath-by-breath sampling · connection to ventilator circuit (between Y-piece and ETT, or exhaust) · **canopy hood** for spontaneously breathing patients · calibration gases (e.g., 16% O₂/5% CO₂) and flow syringe.
- Examples: Q-NRG+ (COSMED), GE E-sCOVX module.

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

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Warm-up and calibration · patient at rest, 30–60 min after interventions/feeding changes, no physiotherapy · ventilator settings stable.
- **Steady state**: ≥5 min with VO₂ and VCO₂ coefficient of variation <10% → take mean as REE.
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
Protein: progress to ~1.3 g/kg/day · avoid high early protein in AKI/unstable patients (EFFORT, PRECISe, TARGET)
:::

::: card fs
Count non-nutritional calories (propofol ~1.1 kcal/mL, dextrose, citrate)
:::
:::

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Fix |
| --- | --- |
| RQ <0.67 or >1.3 | Measurement error: leak, calibration, unstable patient → repeat |
| No steady state | Agitation, shivering, cough, ventilator changes → sedate/settle, extend measurement |
| High CV of readings | Water vapour in sample line, leak, wrong connection |
| Very high RQ (>1) | Overfeeding (carbohydrate) or hyperventilation |
| Very low RQ | Starvation/ketosis, hypoventilation, CO₂ removal (CRRT/ECMO) |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

- Minimal: circuit disconnection (derecruitment) when connecting, added dead space/resistance, sampling-line contamination · harm mainly from acting on invalid values (overfeeding → hyperglycaemia, CO₂ load, refeeding).

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Cost, availability, training; many ICU patients have invalid conditions; measures EE, not the optimal intake.
- **TICACOS** (Singer, ICM 2011): IC-guided feeding — trend to lower hospital mortality, but more ventilation days and infections. **EAT-ICU** (Allingstrup, ICM 2017): no benefit of early goal-directed (IC-based) nutrition.
- Meta-analyses (e.g., Pertzov, Clin Nutr 2022): IC-guided energy associated with lower short-term mortality (low certainty).
- **ESPEN 2023** (Singer, Clin Nutr): IC recommended when available; avoid early full feeding.
- Protein: **EFFORT Protein** (Heyland, Lancet 2023), **PRECISe** (Bels, Lancet 2024), **TARGET Protein** (Summers, JAMA 2025) — no benefit of high protein; **NUTRIREA-3** (Reignier, Lancet Respir Med 2023): low calorie/protein early → faster readiness for discharge.
