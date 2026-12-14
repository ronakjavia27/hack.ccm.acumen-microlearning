<!-- hcm-bundle: abga-in-icu | uid: - | rev: 0 | dialect: 1 -->
---
title: "ABGA in the ICU — interpretation, compensation, anion gap and hypokalemic acidosis"
h1: "🩸 Arterial Blood Gas Analysis in the ICU"
subtitle: "Critical care · normal values, stepwise interpretation, compensation rules, mixed disorders and hypokalemic acidosis"
system: "General"
subtopic: "Acid-Base Interpretation"
chips: ["Normal values", "5-step method", "Compensation formulas", "Anion gap and delta", "Hypokalemic acidosis"]
footer: "Sources: acid–base references, ADA/EASD 2024 hyperglycaemic crises consensus, venous-arterial agreement meta-analysis; retrieved 2026-12-07 · Educational summary, confirm with local protocol."
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** read pH first, find the primary process (PaCO₂ opposite to pH means respiratory; HCO₃⁻ with pH means metabolic), test compensation with the formula for that disorder, calculate the anion gap (corrected for albumin) in any metabolic acidosis, then check oxygenation. A value outside the expected compensation means a second disorder.

Arterial blood gas analysis (ABGA) answers three bedside questions: is the patient **oxygenating** (PaO₂, SaO₂, P/F ratio), is **CO₂ being cleared** (PaCO₂), and what is the **acid–base state** (pH, HCO₃⁻, base excess, anion gap, lactate)?[^1]

::: grid g2
::: card teal
#### Common ICU uses

- Titrate ventilation: mode, FiO₂, PEEP, rate
- Gauge shock severity and response to fluids or vasopressors
- Sepsis, DKA, renal failure, poisoning
- Weaning readiness and post-extubation checks
- Decisions on bicarbonate, dialysis or CRRT
:::

::: card blue
#### What an ABG adds over a VBG

- PaO₂ and P/F ratio
- Reliable PaCO₂ in ventilated or unstable patients
- Calculated A–a gradient when hypoxemia is unexplained
:::
:::

## Normal adult values {#normal toc="Normal values"}

| Parameter | Normal | Meaning |
| --- | --- | --- |
| pH | 7.35–7.45 | <7.35 acidemia; >7.45 alkalemia |
| PaCO₂ | 35–45 mmHg | Respiratory component |
| PaO₂ | 75–100 mmHg on room air | <60 mmHg is hypoxemia |
| HCO₃⁻ | 22–26 mEq/L | Metabolic component |
| SaO₂ | 95–100% | Oxygen saturation |
| Base excess | −2 to +2 mEq/L | Metabolic deviation |
| Lactate | <2 mmol/L | Marker of hypoperfusion or impaired clearance |
| Anion gap | 8–12 mEq/L at albumin 4 g/dL | Reference ranges depend on the laboratory analyser |

Laboratory ranges differ slightly; use your lab's reference intervals.
{: .small}

## Stepwise interpretation {#steps toc="Method"}

::: steps
- **pH**<7.35 acidemia; >7.45 alkalemia. A normal pH does not exclude a mixed disorder.
- **Primary process**Respiratory: PaCO₂ moves opposite to pH. Metabolic: HCO₃⁻ moves in the same direction as pH.
- **Compensation**Apply the expected-compensation formula. A value outside tolerance means a mixed disorder.
- **Anion gap**Calculate in metabolic acidosis; correct for albumin; then the delta ratio.
:::

::: figure abg-method alt="Four-step method for reading a blood gas: pH, primary process, compensation, anion gap"
Figure 1. The four steps in order.
<svg viewBox="0 0 420 290">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="12" width="380" height="52" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="33" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">1  pH</text>
<text x="210" y="51" font-size="11" fill="var(--ink)" text-anchor="middle">acidemia below 7.35, alkalemia above 7.45</text>
<path d="M210,64 L210,82" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="82" width="380" height="52" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="103" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">2  Primary process</text>
<text x="210" y="121" font-size="11" fill="var(--ink)" text-anchor="middle">PaCO₂ opposite to pH = respiratory; HCO₃⁻ same direction = metabolic</text>
<path d="M210,134 L210,152" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="152" width="380" height="52" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="173" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">3  Compensation</text>
<text x="210" y="191" font-size="11" fill="var(--ink)" text-anchor="middle">expected value from the formula; outside tolerance = mixed</text>
<path d="M210,204 L210,222" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="222" width="380" height="52" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="243" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">4  Anion gap</text>
<text x="210" y="261" font-size="11" fill="var(--ink)" text-anchor="middle">correct for albumin, then the delta ratio</text>
</svg>
:::

> [!info] **Step 5, oxygenation:** P/F = PaO₂ / FiO₂ (normal above about 400, below 300 is impaired; ARDS grading uses ≤300, ≤200 and ≤100 with PEEP ≥5 cmH₂O). If hypoxemia is unexplained, calculate the A–a gradient: PAO₂ = FiO₂ × (Patm − 47) − PaCO₂ / 0.8, expected A–a about age/4 + 4 mmHg on room air.

## Compensation formulas {#comp toc="Compensation"}

| Primary disorder | Expected compensation | Formula | Tolerance |
| --- | --- | --- | --- |
| Metabolic acidosis | Hyperventilation | PaCO₂ = 1.5 × HCO₃⁻ + 8 (Winter's) | ±2 mmHg |
| Metabolic alkalosis | Hypoventilation | PaCO₂ = 40 + 0.6 × (HCO₃⁻ − 24) | ±2 mmHg |
| Acute respiratory acidosis | Small HCO₃⁻ rise | ΔHCO₃⁻ = 0.1 × ΔPaCO₂ (1 per 10 mmHg) | ±3 mEq/L |
| Chronic respiratory acidosis (>3–5 days) | Renal retention | ΔHCO₃⁻ = 0.35 × ΔPaCO₂ (3.5 per 10 mmHg) |  |
| Acute respiratory alkalosis | Small HCO₃⁻ fall | ΔHCO₃⁻ = 0.2 × ΔPaCO₂ (2 per 10 mmHg) | ±3 mEq/L |
| Chronic respiratory alkalosis | Renal excretion | ΔHCO₃⁻ = 0.4–0.5 × ΔPaCO₂ (4–5 per 10 mmHg) |  |

Δ = change from normal (PaCO₂ 40 mmHg, HCO₃⁻ 24 mEq/L). Metabolic disorders: lungs compensate in minutes to hours. Respiratory disorders: kidneys take days.[^1]
{: .small}

### Quick table of the six simple disorders

| Disorder | pH | PaCO₂ | HCO₃⁻ |
| --- | --- | --- | --- |
| Metabolic acidosis | ↓ | ↓ | ↓ |
| Metabolic alkalosis | ↑ | ↑ | ↑ |
| Acute respiratory acidosis | ↓ | ↑ | ↑ slight |
| Chronic respiratory acidosis | ↓ or normal | ↑ | ↑ marked |
| Acute respiratory alkalosis | ↑ | ↓ | ↓ slight |
| Chronic respiratory alkalosis | ↑ or normal | ↓ | ↓ marked |
{: noclass}

> [!warn] **Pitfall:** normal pH with abnormal PaCO₂ and HCO₃⁻ is a mixed disorder until proved otherwise, for example septic metabolic acidosis with respiratory alkalosis.

## Anion gap, delta ratio and bicarbonate {#ag toc="Anion gap"}

::: formula
AG = Na⁺ − (Cl⁻ + HCO₃⁻) normal 8–12 mEq/L
:::

::: formula
Corrected AG = AG + 2.5 × (4.0 − albumin g/dL)
:::

::: formula
Delta ratio = (AG − 12) / (24 − HCO₃⁻)
:::

::: grid g2
::: card orange
#### Why correct for albumin

- Hypoalbuminemia lowers the measured gap and hides a high-gap acidosis.
- ICU albumin is often 2–3 g/dL, so always correct.
:::

::: card purple
#### Delta ratio reading

- About 1–2: pure high-AG acidosis.
- Below 1: high-AG acidosis plus a normal-AG acidosis.
- Above 2: high-AG acidosis plus a metabolic alkalosis.

::: div small
Rule of thumb; confirm with the clinical picture.
:::
:::
:::

### Base deficit and bicarbonate dose

::: formula
Base deficit ≈ 0.93 × (24 − HCO₃⁻)
:::

::: formula
NaHCO₃ dose (mEq) = 0.3 × body weight (kg) × base deficit
:::

Use bicarbonate cautiously and treat the cause first. Lactate above 2 mmol/L flags hypoperfusion even when pH is normal.

## ABG versus VBG {#vbg toc="ABG vs VBG"}

A meta-analysis of emergency department studies found venous pH about 0.03 lower than arterial, with narrow agreement; venous PCO₂ was about 4–5 mmHg higher, but the limits of agreement were too wide to replace an arterial value.[^2]

- VBG is acceptable for pH, HCO₃⁻ and base excess in stable patients.
- Keep arterial sampling for PaO₂ and precise PaCO₂ in ventilated or unstable patients.
- A venous PCO₂ is useful to screen for hypercapnia or follow a trend.

## Metabolic acidosis with hypokalemia {#hypok toc="Acidosis + low K"}

Most acidoses raise serum K⁺ because acidemia shifts potassium out of cells. Acidosis with **low** K⁺ points to large total-body potassium loss: gut bicarbonate and potassium loss, or renal potassium wasting with impaired acid excretion.

::: tabs hk
::: tab gi on "GI loss"
#### GI bicarbonate and potassium loss
{: .ptitle}

- Diarrhea, ileostomy, fistula, villous adenoma, VIPoma.
- Normal-gap (hyperchloremic) acidosis; urine K⁺ low (<15 mEq/L) because the kidney conserves potassium.
- Urine anion gap negative (high NH₄⁺ excretion).
- Replace with KCl.
:::

::: tab rta "RTA"
#### Renal tubular acidosis
{: .ptitle}

| Type | Defect | Urine pH | Clues |
| --- | --- | --- | --- |
| 1 (distal) | H⁺ secretion | >5.5 | Nephrocalcinosis, stones, Sjögren, autoimmune; urine K⁺ high |
| 2 (proximal) | HCO₃⁻ reabsorption | Can fall below 5.5 | Fanconi: glycosuria, phosphaturia, aminoaciduria |
| 4 | Aldosterone deficiency or resistance | <5.5 | Hyperkalemia, so outside this differential |

Urine anion gap positive. Treat with alkali; potassium citrate or bicarbonate is preferred over KCl.
:::

::: tab dka "DKA and others"
#### DKA and rare causes
{: .ptitle}

- DKA: serum K⁺ is often normal or high at presentation despite total-body depletion; low K⁺ at presentation signals severe depletion (late presentation, diuretics, vomiting, diarrhea). High anion gap with ketones.
- Toluene intoxication: ketoacidosis plus distal RTA.
- Ureterosigmoidostomy or ureteroileostomy, acetazolamide, D-lactic acidosis in short bowel, hypokalemic periodic paralysis.
:::
:::

### Diagnostic path

::: algo
- **1 · Anion gap**Normal: diarrhea, RTA. High: DKA, lactate, toxins, uremia. => **Next**If normal gap, test urine electrolytes.
- **2 · Urine anion gap**(Na⁺ + K⁺) − Cl⁻ in urine. => **Reading**Negative: GI loss. Positive: renal acidification defect (RTA).
- **3 · Urine K⁺**Spot urine potassium. => **Reading**Below 15 mEq/L: extra-renal loss. Above 20 mEq/L: renal wasting.
:::

### Management priorities

1. **Correct the potassium first.** Severe (K⁺ <2.5 mEq/L) or ECG changes: IV KCl 10–20 mEq/h via a central line with ECG monitoring (peripheral about 10 mEq/h), recheck every 2–4 h. Moderate (2.5–3.3): oral KCl 40–100 mEq/day divided, or IV 10 mEq/h if oral is not possible.
2. **Hold bicarbonate** until K⁺ is at least 3.3 mEq/L unless pH is below about 6.9–7.0: it drives potassium into cells.
3. **Replace magnesium** (Mg²⁺ below 0.75 mmol/L); refractory hypokalemia needs it.
4. **Isotonic crystalloid** to restore perfusion; balanced fluids avoid extra hyperchloremia.
5. **DKA:** start potassium before insulin when K⁺ is low; insulin is held until K⁺ is at least 3.3 mEq/L, and the 2024 consensus report gives the full protocol.[^3]

| Cause | Salt | Notes |
| --- | --- | --- |
| Diarrhea or GI loss | KCl | Replaces K⁺ and Cl⁻ |
| Type 1 RTA | K citrate or K bicarbonate | Alkalinizing salt; thiazide if nephrocalcinosis |
| Type 2 RTA or Fanconi | K citrate plus NaHCO₃ | Large alkali doses (10–15 mEq/kg/day); stop the cause (e.g. tenofovir) |
| DKA | KCl; K phosphate if hypophosphatemic | Avoid K phosphate with renal failure |
| Acetazolamide | K citrate or KCl | Stop the drug |

## Pitfalls {#pitfalls}

> [!warn] **Pitfall:** Never judge metabolic acidosis from pH alone. Check Winter's formula; PaCO₂ above the expected range means a coexisting respiratory acidosis and impending fatigue.

> [!warn] **Pitfall:** A fast KCl infusion peripherally causes phlebitis; a fast central infusion without ECG monitoring risks arrhythmia.

> [!pearl] **Pearl:** Acidosis with hypokalemia is GI loss or RTA until proved otherwise; the urine anion gap separates them.

> [!mnemo] **Mnemonic:** ROME for the primary process: Respiratory Opposite (pH and PaCO₂ move opposite), Metabolic Equal (pH and HCO₃⁻ move together).

## Sources {#sources}

Compensation formulas and tolerances follow standard acid–base references; potassium infusion rates and thresholds are common ICU practice. Confirm with local protocol. Retrieved 2026-12-07.
{: .small}

::: refs
1. [Acid-Base Disorders, MSD Manual Professional Edition](https://www.merckmanuals.com/professional/nephrology/acid-base-regulation-and-disorders/acid-base-disorders)
2. [The role of venous blood gas in the emergency department: a systematic review and meta-analysis, Eur J Emerg Med 2014](https://pubmed.ncbi.nlm.nih.gov/23903783/)
3. [Hyperglycaemic crises in adults with diabetes: a consensus report, Diabetologia 2024](https://link.springer.com/article/10.1007/s00125-024-06183-8)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::

