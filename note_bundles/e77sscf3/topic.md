<!-- hcm-bundle: dka-management-icu | uid: e77sscf3 | rev: 1 | dialect: 1 -->
---
title: "DKA in the ICU: management, complications, phosphate, HHS and step-down care"
h1: "Diabetic Ketoacidosis in the ICU"
subtitle: "Endocrine emergency · mechanism, triggers, fluids, insulin and potassium, troubleshooting, phosphate, comparison with HHS, monitoring and post-ICU care"
system: "Endocrinology"
subtopic: "Diabetic Emergencies"
chips: ["Ketones ≥3.0 mmol/L", "Insulin 0.1 U/kg/h", "No insulin if K⁺ <3.5", "Dextrose below 250 mg/dL", "Phosphate: selective", "DKA vs HHS"]
footer: "Sources: 2024 ADA/EASD/JBDS/AACE/DTS consensus on hyperglycaemic crises, JBDS-IP DKA and HHS guidance, ISPAD 2022, ICMR workflow and the studies listed (retrieved December 2026) · Educational summary, confirm with local protocol."
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** confirm the three criteria (glucose or diabetes, ketones, acidosis), start isotonic fluid, check potassium **before** insulin, run a fixed-rate insulin infusion at 0.1 U/kg/h, add dextrose as glucose falls so that insulin can continue until ketones clear, overlap with subcutaneous insulin, and find the trigger.

Three things are being treated at once: **volume loss**, **ketoacidosis** from insulin lack and **electrolyte depletion**. Glucose is the easiest number to fix and the wrong end point; the end point is clearance of ketones.[^1]

::: grid g2
::: card teal
#### Treat in this order

- Circulation: isotonic crystalloid
- Potassium: measure, then decide on insulin
- Insulin: switches off ketogenesis
- Precipitant: infection, infarction, omitted insulin, drugs
:::

::: card red
#### What kills

- Hypokalaemia after insulin starts
- Hypoglycaemia during treatment
- A missed precipitant such as sepsis or myocardial infarction
- Cerebral oedema, rare in adults
:::
:::

## Pathogenesis {#patho}

DKA is **severe insulin deficiency with counter-regulatory excess** (glucagon, catecholamines, cortisol, growth hormone). HHS has enough residual insulin to restrain ketogenesis, but not enough to control glucose.[^1]

::: steps
- **Insulin falls, stress hormones rise** Absolute or relative insulin lack plus a high glucagon to insulin ratio.
- **Liver makes glucose** Gluconeogenesis and glycogenolysis rise while muscle and fat take up less glucose.
- **Fat releases fatty acids** Hormone-sensitive lipase is no longer restrained, so free fatty acids flood the liver.
- **Ketogenesis switches on** Low malonyl-CoA releases the brake on carnitine palmitoyltransferase I; fatty acids enter mitochondria and become acetoacetate and β-hydroxybutyrate.
- **Acidosis** Ketoacids consume bicarbonate and raise the anion gap; Kussmaul breathing is the compensation.
- **Osmotic diuresis** Glucose and ketones in urine drag water, sodium, potassium, magnesium and phosphate with them.
- **Vicious circle** Hypovolaemia lowers GFR, which traps glucose and ketones and raises stress hormones further.
:::

### Why serum values mislead

| Measured value | At presentation | True state | Why |
| --- | --- | --- | --- |
| Potassium | Normal or high | Deficit 3–6 mmol/kg | Insulin lack and hyperosmolality keep K⁺ outside cells |
| Phosphate | Normal or high | Deficit up to 1.0 mmol/kg | Cellular exit plus urinary loss; falls with insulin |
| Sodium | Often low | Water loss exceeds sodium loss | Glucose pulls water out of cells and dilutes sodium |
| Creatinine | Raised | Partly prerenal, partly artefact | Acetoacetate interferes with the Jaffe assay |

::: figure pathogenesis alt="Pathogenesis of diabetic ketoacidosis"
Figure 1. Pathogenesis.
<svg viewBox="0 0 420 464" role="img" aria-label="Pathogenesis of diabetic ketoacidosis" preserveAspectRatio="xMidYMid meet">
<defs>
<marker id="pathogenesis-a0" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/>
</marker>
</defs>
<rect width="420" height="464" fill="var(--card)"/>
<rect x="60" y="10" width="300" height="58" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210.0" y="35.0" font-size="13" fill="var(--red)" text-anchor="middle" font-weight="700">Insulin deficiency</text>
<text x="210.0" y="51.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">+ glucagon, catecholamines, cortisol</text>
<path d="M130,68 L105,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<path d="M290,68 L315,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<rect x="14" y="98" width="188" height="58" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="108.0" y="115.0" font-size="13" fill="var(--orange)" text-anchor="middle" font-weight="700">Liver and muscle</text>
<text x="108.0" y="131.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">more glucose made,</text>
<text x="108.0" y="147.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">less glucose used</text>
<rect x="218" y="98" width="188" height="58" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="312.0" y="115.0" font-size="13" fill="var(--purple)" text-anchor="middle" font-weight="700">Adipose tissue</text>
<text x="312.0" y="131.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">lipolysis, free</text>
<text x="312.0" y="147.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">fatty acids released</text>
<path d="M108,156 L108,180" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<path d="M312,156 L312,180" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<rect x="14" y="182" width="188" height="54" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="108.0" y="205.0" font-size="13" fill="var(--orange)" text-anchor="middle" font-weight="700">Hyperglycaemia</text>
<text x="108.0" y="221.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">hyperosmolality</text>
<rect x="218" y="182" width="188" height="54" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="312.0" y="205.0" font-size="13" fill="var(--purple)" text-anchor="middle" font-weight="700">Liver ketogenesis</text>
<text x="312.0" y="221.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">CPT-I brake released</text>
<path d="M108,236 L108,262" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<path d="M312,236 L312,262" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<rect x="14" y="264" width="188" height="58" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="108.0" y="281.0" font-size="13" fill="var(--blue)" text-anchor="middle" font-weight="700">Osmotic diuresis</text>
<text x="108.0" y="297.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">loses water, Na, K,</text>
<text x="108.0" y="313.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">Mg, phosphate</text>
<rect x="218" y="264" width="188" height="58" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="312.0" y="281.0" font-size="13" fill="var(--purple)" text-anchor="middle" font-weight="700">Ketoacids</text>
<text x="312.0" y="297.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">β-hydroxybutyrate</text>
<text x="312.0" y="313.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">and acetoacetate</text>
<path d="M108,322 L108,348" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<path d="M312,322 L312,348" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#pathogenesis-a0)"/>
<rect x="14" y="350" width="188" height="58" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="108.0" y="367.0" font-size="13" fill="var(--blue)" text-anchor="middle" font-weight="700">Hypovolaemia</text>
<text x="108.0" y="383.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">GFR falls, glucose</text>
<text x="108.0" y="399.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">is trapped</text>
<rect x="218" y="350" width="188" height="58" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="312.0" y="367.0" font-size="13" fill="var(--red)" text-anchor="middle" font-weight="700">High anion gap acidosis</text>
<text x="312.0" y="383.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">Kussmaul breathing,</text>
<text x="312.0" y="399.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">vomiting</text>
<path d="M108,408 L108,430 L210,430 L210,80" fill="none" stroke="var(--orange)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#pathogenesis-a0)"/>
<text x="210" y="452" font-size="12" fill="var(--orange)" text-anchor="middle" font-weight="700">Vicious circle: volume loss raises stress hormones</text>
</svg>
:::

## Aetiology and precipitants {#etiology toc="Triggers"}

Infection is the commonest precipitant, followed by omitted or inadequate insulin and new-onset diabetes.[^1] In a 110-patient series from Mysuru, infection accounted for 52% and poor treatment adherence for 21%.[^10]

| Group | Examples | Bedside check |
| --- | --- | --- |
| Infection | Pneumonia, urinary tract, foot, abdomen; mucormycosis | Cultures, chest film, feet, sinuses and palate |
| Insulin failure | Omitted doses, cost, pump or pen failure, spoiled insulin | Ask directly; inspect pump site and vials |
| Infarction and vascular | Myocardial infarction, stroke, mesenteric ischaemia | ECG, troponin, neurological examination |
| Inflammation and surgery | Pancreatitis, trauma, surgery, burns | Lipase with compatible pain or imaging |
| Drugs | SGLT2 inhibitors, glucocorticoids, antipsychotics, checkpoint inhibitors | Full drug history, including fixed-dose combinations |
| Substances | Alcohol, cocaine | History and toxicology |
| First presentation | Type 1 diabetes, ketosis-prone type 2 diabetes | HbA1c, C-peptide, islet autoantibodies |
| Pregnancy | Can occur at lower glucose values | β-hCG in every woman of child-bearing age |

> [!mnemo] **The I's of DKA:** Insulin lack, Infection, Infarction, Inflammation, Intoxication, Iatrogenic (drugs), Initial presentation.

### Euglycaemic DKA

Ketoacidosis with glucose below 200 mg/dL (11.1 mmol/L). Think of it with **SGLT2 inhibitors**, pregnancy, starvation, alcohol, liver disease and recent insulin use before arrival.[^1]

- Check blood ketones and a blood gas in any unwell patient on an SGLT2 inhibitor, whatever the glucose.
- Start dextrose 5–10% together with isotonic fluid from the beginning, so that enough insulin can be given to clear ketones.
- Stop the SGLT2 inhibitor. Its glycosuria and ketone risk can persist for days.

## Diagnosis and severity {#dx toc="Diagnosis"}

All three of D, K and A are needed.[^1]

| Criterion | Threshold |
| --- | --- |
| D · Diabetes or hyperglycaemia | Glucose ≥200 mg/dL (11.1 mmol/L), or known diabetes at any glucose |
| K · Ketosis | β-hydroxybutyrate ≥3.0 mmol/L, or urine ketones 2+ or more |
| A · Acidosis | pH <7.3, or bicarbonate <18 mmol/L, or both |

| Feature | Mild | Moderate | Severe |
| --- | --- | --- | --- |
| pH | >7.25 to <7.30 | 7.0–7.25 | <7.0 |
| Bicarbonate (mmol/L) | 15–18 | 10 to <15 | <10 |
| β-hydroxybutyrate (mmol/L) | 3.0–6.0 | 3.0–6.0 | >6.0 |
| Mental state | Alert | Alert or drowsy | Stupor or coma |
| Usual level of care | Ward or observation unit | Step-down unit | ICU |

ICU is also indicated for HHS, altered mental status, or a critical illness as the trigger such as sepsis, myocardial infarction or gastrointestinal bleeding.[^1]

::: formula
Anion gap = Na⁺ − (Cl⁻ + HCO₃⁻)
:::

::: formula
Corrected Na⁺ = measured Na⁺ + 1.6 × (glucose mg/dL − 100) / 100
:::

::: formula
Effective osmolality = 2 × measured Na⁺ + glucose mg/dL / 18
:::

### Diagnostic traps

- **Urine ketone strips** detect acetoacetate, not β-hydroxybutyrate. They can understate DKA early and look worse during recovery.
- **Leucocytosis** is common from stress; it does not prove infection unless above 15 × 10⁹/L, and temperature can be normal despite sepsis.[^11]
- **Amylase and lipase** rise without pancreatitis; image if pain persists after correction.
- **Abdominal pain** that does not settle as acidosis improves has another cause.
- **pH near normal** does not exclude DKA when vomiting adds a metabolic alkalosis; the anion gap exposes it.
- **Drowsiness with low osmolality** (below 320 mOsm/kg) needs another explanation.[^11]

## Management {#management}

### Flowchart: the first 24 hours

::: steps
- **0–60 minutes: resuscitate and confirm** Airway and circulation, two IV lines, cardiac monitor. Glucose, blood ketones, venous gas, electrolytes, creatinine, phosphate, magnesium, ECG, cultures. Start isotonic crystalloid.
- **Check potassium before insulin** Below 3.5 mmol/L, replace potassium first. Otherwise start insulin.
- **Start fixed-rate insulin** 0.1 U/kg/h; 50 units of regular insulin in 50 mL of 0.9% saline gives 1 U/mL. Continue the usual long-acting basal analogue.
- **1–6 hours: hit the clearance targets** Ketones fall by at least 0.5 mmol/L per hour; bicarbonate rises by about 3 mmol/L per hour. Potassium in fluids.
- **Glucose below 250 mg/dL** Add 5–10% dextrose, reduce insulin to 0.05 U/kg/h and hold glucose near 150–200 mg/dL.
- **6–24 hours: resolve** Ketones below 0.6 mmol/L with venous pH at least 7.3 or bicarbonate at least 18 mmol/L.
- **Transition** Give subcutaneous insulin 1–2 hours before stopping the infusion, then treat the trigger and plan discharge.
:::

### Fluids

- Without cardiac or renal compromise: **500–1000 mL/h for the first 2–4 hours**, then titrate to perfusion, urine output and sodium.[^1]
- Older adults, heart failure or dialysis: **250 mL boluses** with reassessment after each.
- Replace the deficit (about 100 mL/kg) over 24–48 hours.
- **Balanced crystalloid or 0.9% saline** are both acceptable. In a secondary analysis of two cluster trials (172 patients), DKA resolved faster with balanced fluid (13.0 vs 16.9 hours).[^4] A meta-analysis of 11 trials (753 patients) found no difference in resolution time, with lower chloride on balanced fluid.[^5]

### Insulin

- **Fixed-rate IV regular insulin 0.1 U/kg/h.** If venous access or the infusion is delayed, give a 0.1 U/kg bolus.[^1]
- **Do not stop insulin because glucose is normal.** Add glucose instead; stopping the infusion restarts ketogenesis.
- **Basal analogue:** continue the home dose, or give 0.15–0.3 U/kg during the infusion; this smooths transition and limits rebound.
- **Subcutaneous rapid-acting insulin every 1–2 hours** is an option only for uncomplicated mild or moderate DKA.

### Potassium: decides whether insulin can start

::: algo
- **K⁺ <3.5 mmol/L** => **Hold insulin.** Give potassium 10–20 mmol/h with ECG monitoring until K⁺ is above 3.5.
- **K⁺ 3.5–5.0 mmol/L** => **Run insulin.** Add 20–30 mmol potassium to each litre of fluid; target 4–5 mmol/L.
- **K⁺ >5.0 mmol/L** => **Run insulin, give no potassium.** Recheck in 2 hours.
:::

> [!warn] **Exam and protocol point:** the 2024 consensus holds insulin below 3.5 mmol/L. Older ADA guidance and the ICMR workflow use 3.3 mmol/L.[^11]

### Bicarbonate

- Not for routine use. Consider only if **pH is below 7.0**: 100 mmol of 8.4% sodium bicarbonate in 400 mL sterile water every 2 hours until pH is above 7.0.[^1]
- Harms: hypokalaemia, sodium load, slower ketone clearance and paradoxical CSF acidosis.
- Life-threatening hyperkalaemia is managed on its own indication.

### Adjuncts

- Pharmacological thromboprophylaxis unless contraindicated.
- Antibiotics only when infection is likely, after cultures.
- Nasogastric tube for gastric dilatation or a drowsy, vomiting patient with an airway plan.
- Resume feeding as soon as nausea settles; it does not need to wait for the infusion to stop.

::: figure management-flowchart alt="DKA management flowchart"
Figure 2. Management flowchart.
<svg viewBox="0 0 420 606" role="img" aria-label="DKA management flowchart" preserveAspectRatio="xMidYMid meet">
<defs>
<marker id="management-flowchart-a1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/>
</marker>
</defs>
<rect width="420" height="606" fill="var(--card)"/>
<rect x="85" y="8" width="250" height="52" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="30.0" font-size="13" fill="var(--blue)" text-anchor="middle" font-weight="700">Confirm DKA</text>
<text x="210.0" y="46.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">glucose/diabetes + ketones + acidosis</text>
<path d="M210,60 L210,76" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<rect x="85" y="78" width="250" height="52" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="100.0" font-size="13" fill="var(--blue)" text-anchor="middle" font-weight="700">Isotonic crystalloid</text>
<text x="210.0" y="116.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">500–1000 mL/h for 2–4 h</text>
<path d="M210,130 L210,146" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<rect x="130" y="148" width="160" height="32" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="168.0" font-size="13" fill="var(--teal)" text-anchor="middle" font-weight="700">Check K⁺</text>
<path d="M165,180 L72,206" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<path d="M210,180 L210,206" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<path d="M255,180 L348,206" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<rect x="8" y="208" width="128" height="66" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="72.0" y="229.0" font-size="13" fill="var(--red)" text-anchor="middle" font-weight="700">K⁺ &lt;3.5</text>
<text x="72.0" y="245.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">Hold insulin</text>
<text x="72.0" y="261.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">K⁺ 10–20 mmol/h</text>
<rect x="146" y="208" width="128" height="66" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="229.0" font-size="13" fill="var(--teal)" text-anchor="middle" font-weight="700">K⁺ 3.5–5.0</text>
<text x="210.0" y="245.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">Insulin +</text>
<text x="210.0" y="261.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">20–30 mmol/L</text>
<rect x="284" y="208" width="128" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="348.0" y="229.0" font-size="13" fill="var(--orange)" text-anchor="middle" font-weight="700">K⁺ &gt;5.0</text>
<text x="348.0" y="245.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">Insulin, no K⁺</text>
<text x="348.0" y="261.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">recheck 2 h</text>
<path d="M72,274 L72,292 L130,296" fill="none" stroke="var(--red)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#management-flowchart-a1)"/>
<text x="8" y="306" font-size="11" fill="var(--red)" text-anchor="start" font-weight="700">once &gt;3.5</text>
<path d="M210,274 L210,296" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<path d="M348,274 L348,286 L290,296" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<rect x="85" y="298" width="250" height="50" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210.0" y="319.0" font-size="13" fill="var(--purple)" text-anchor="middle" font-weight="700">Fixed-rate insulin</text>
<text x="210.0" y="335.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">0.1 U/kg/h; keep basal analogue</text>
<path d="M210,348 L210,366" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<rect x="85" y="368" width="250" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="389.0" font-size="13" fill="var(--orange)" text-anchor="middle" font-weight="700">Glucose &lt;250 mg/dL</text>
<text x="210.0" y="405.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">add dextrose 5–10%</text>
<text x="210.0" y="421.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">insulin 0.05 U/kg/h</text>
<path d="M210,434 L210,454" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<rect x="85" y="456" width="250" height="66" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="477.0" font-size="13" fill="var(--teal)" text-anchor="middle" font-weight="700">Resolved?</text>
<text x="210.0" y="493.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">ketones &lt;0.6 and</text>
<text x="210.0" y="509.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">pH ≥7.3 or HCO₃⁻ ≥18</text>
<path d="M85,489 L40,489 L40,401 L83,401" fill="none" stroke="var(--red)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#management-flowchart-a1)"/>
<text x="42" y="505" font-size="11" fill="var(--red)" text-anchor="middle" font-weight="700">No: check line,</text>
<text x="42" y="519" font-size="11" fill="var(--red)" text-anchor="middle" font-weight="700">dose, trigger</text>
<path d="M210,522 L210,544" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#management-flowchart-a1)"/>
<text x="222" y="537" font-size="12" fill="var(--green)" text-anchor="start" font-weight="700">Yes</text>
<rect x="85" y="546" width="250" height="50" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210.0" y="567.0" font-size="13" fill="var(--green)" text-anchor="middle" font-weight="700">SC insulin, overlap 1–2 h</text>
<text x="210.0" y="583.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">then stop the infusion</text>
</svg>
:::

## Complications {#complications}

| Complication | Why it happens | Recognise | Prevent and treat |
| --- | --- | --- | --- |
| Hypoglycaemia (16–28%) | Insulin continued without enough glucose | Glucose <70 mg/dL, sweating, drowsiness | Early dextrose, hourly glucose |
| Hypokalaemia (about half) | Insulin shift, diuresis, bicarbonate | Weakness, ileus, U waves, arrhythmia | K⁺ protocol, magnesium |
| Hyperkalaemia | Acidosis, AKI, over-replacement | Peaked T, wide QRS | Calcium, stop potassium, confirm insulin is running |
| Hypophosphataemia | Insulin shift and losses | Weakness, failed weaning | Selective replacement |
| Hyperchloraemic acidosis | Saline load, ketoanion loss in urine | Bicarbonate low, ketones cleared | Observe; balanced fluid |
| Acute kidney injury (about half) | Hypovolaemia, sepsis | Oliguria, rising creatinine | Perfusion, avoid nephrotoxins |
| Cerebral oedema (<0.1% of adults) | Osmotic and perfusion injury | Headache, falling GCS, bradycardia | Mannitol or 3% saline, airway |
| Osmotic demyelination | Rapid osmolality or sodium shift | Delayed quadriparesis, dysarthria | Controlled correction |
| Venous and arterial thrombosis | Dehydration, inflammation | Limb swelling, stroke, sudden hypoxaemia | Prophylactic LMWH |
| Pulmonary oedema or ARDS | Excess fluid, capillary leak | Rising oxygen need | Lung ultrasound, restrict fluid |
| Aspiration | Gastroparesis, low GCS | Cough, hypoxaemia | Head up, gastric decompression |
| Rhabdomyolysis | Hyperosmolality, low phosphate or K⁺ | Myalgia, raised CK | Fluids, correct electrolytes |
| Rhino-orbital mucormycosis | Acidosis frees iron, neutrophil dysfunction | Facial pain, black eschar, proptosis | Urgent ENT, imaging, amphotericin, debridement |

Hypoglycaemia below 40 mg/dL occurred in about 2% and was linked with about four times the odds of inpatient death.[^1] Cerebral oedema in adults is rare, with reported mortality near 30%.[^1]

## Troubleshooting {#troubleshoot}

### Ketones not falling

::: algo
- **1 · Is insulin reaching the patient?** Fall below 0.5 mmol/L per hour => Check pump, line, anti-reflux valve, infusion concentration, weight used and syringe age.
- **2 · Is the dose enough?** Delivery confirmed => Raise the rate by 1 U/h each hour until the target is met.
- **3 · Is there ongoing stress?** Still poor => Look for undrained sepsis, infarction, steroids, catecholamines and under-resuscitation.
:::

### Acidosis persists but ketones are cleared

::: algo
- **High chloride, normal anion gap** => Hyperchloraemic acidosis. Do not prolong insulin for it; switch to balanced fluid.
- **Raised anion gap, low ketones** => Look for lactate, uraemia, toxic alcohols, salicylate, metformin.
- **High PaCO₂** => Respiratory failure: check potassium, phosphate, magnesium, consciousness and lungs.
:::

### Bedside problems

::: algo
- **Glucose <70 mg/dL** => Give 15–20 g glucose IV (150–200 mL of 10%), raise dextrose delivery, keep insulin at 0.05 U/kg/h, recheck in 15 minutes.
- **Glucose <250 mg/dL but ketones high** => Increase dextrose (10%), keep insulin going; do not cut below 0.05 U/kg/h.
- **K⁺ falls below 3.5 on insulin** => Pause insulin briefly, replace potassium through a central line if fast rates are needed, correct magnesium, restart early.
- **Hypotension despite fluid** => Echo and lung ultrasound; treat sepsis, infarction, adrenal crisis; start noradrenaline.
- **Oliguria after adequate volume** => Exclude obstruction and retention, assess AKI, reduce fluid and potassium, consider RRT.
- **Falling GCS or new headache** => Check glucose first, then sodium and osmolality. Give mannitol 0.5–1 g/kg or 3% saline 2.5–5 mL/kg without waiting for CT, then image.[^9]
- **Dialysis-dependent patient** => Little or no fluid, insulin is the main therapy, potassium only if low, dialysis for hyperkalaemia or overload.
:::

The mannitol and saline doses are from paediatric guidance and are the usual reference for adults too.[^9]

### If intubation cannot be avoided

A DKA patient holds pH up with a very high minute ventilation. A short apnoea or an ordinary ventilator setting can cause sudden severe acidaemia and arrest.

- Intubate only for airway loss, exhaustion, refractory hypoxaemia or shock; low bicarbonate alone is not an indication.
- Most experienced operator, minimal apnoea, empty the stomach, consider awake or spontaneous-breathing techniques.
- Match the pre-intubation minute ventilation: high respiratory rate, tidal volume 6–8 mL/kg predicted body weight, watch for auto-PEEP.
- Target PaCO₂ near the Winter value and take a gas within 15–30 minutes.

::: formula
Expected PaCO₂ = 1.5 × HCO₃⁻ + 8 (± 2)
:::

## Hypophosphataemia: missed hero or villain? {#phosphate toc="Phosphate"}

Serum phosphate is often normal or high on arrival while the body store is depleted. Insulin and glucose then drive phosphate into cells and the level falls, typically reaching its lowest on **ICU day 2**.[^7]

### How often

::: dist
- Normal (above 0.80 mmol/L) | 52 | 51.8%
- Mild (0.50–0.79 mmol/L) | 26 | 26.1%
- Moderate (0.30–0.49 mmol/L) | 15 | 14.7%
- Severe (below 0.30 mmol/L) | 7 | 7.4%
:::

Figures from 842 DKA admissions to 12 Queensland ICUs. Worse base excess predicted lower phosphate; mortality and hospital stay did not differ significantly between severity groups.[^7]

::: grid g2
::: card red
#### Case for villain: it can hurt

- Less ATP: diaphragm and limb weakness, hypercapnia, failed weaning
- Myocardial depression and arrhythmia
- Rhabdomyolysis, haemolysis, white cell and platelet dysfunction
- Confusion, seizures
- Less 2,3-DPG: oxygen is released poorly to tissues
- Even mild depletion has been linked to myocardial injury and altered consciousness in a case report[^8]
:::

::: card orange
#### Case against chasing it

- Randomised trial of 30 patients: 8.5 mmol/h of phosphate did not speed biochemical or mental recovery[^6]
- Ionised calcium fell further with phosphate[^6]
- Excess causes hypocalcaemia, hypomagnesaemia, hyperphosphataemia and kidney injury
- Most falls recover with feeding
:::
:::

> [!pearl] **Verdict:** neither. Phosphate is a silent risk to **measure in everyone and treat selectively**. Routine replacement is not indicated.[^1]

### When and how to replace

::: algo
- **Phosphate <1.0 mmol/L (3.1 mg/dL) with weakness** Also respiratory failure, failed weaning, cardiac dysfunction, rhabdomyolysis or haemolysis => **Replace:** 20–30 mmol potassium phosphate in the replacement fluids.[^1]
- **Phosphate <0.3 mmol/L (0.9 mg/dL)** Severe, even without symptoms => **Replace IV** as usual ICU practice; confirm with local protocol.
- **Mild fall, no symptoms, gut working** => **Feed and recheck** Add enteral phosphate if it keeps falling.
- **AKI, hypercalcaemia or hyperphosphataemia** => **Avoid or reduce** and recheck first.
:::

> [!warn] **Pitfall:** potassium phosphate carries potassium. Count it, reduce potassium chloride to match, read the ampoule for mmol of both, and recheck phosphate, calcium and magnesium after each dose.

Watch malnourished and alcohol-dependent patients: DKA treatment plus feeding can produce refeeding syndrome with a much deeper phosphate fall.

::: figure phosphate-hero-or-villain alt="Phosphate in diabetic ketoacidosis"
Figure 4. Phosphate: hero or villain.
<svg viewBox="0 0 420 410" role="img" aria-label="Phosphate in diabetic ketoacidosis" preserveAspectRatio="xMidYMid meet">
<defs>
<marker id="phosphate-hero-or-villain-a3" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/>
</marker>
</defs>
<rect width="420" height="410" fill="var(--card)"/>
<rect x="14" y="10" width="188" height="70" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="108.0" y="25.0" font-size="13" fill="var(--orange)" text-anchor="middle" font-weight="700">Before treatment</text>
<text x="108.0" y="41.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">phosphate leaves cells</text>
<text x="108.0" y="57.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">and is lost in urine</text>
<text x="108.0" y="73.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">serum looks normal</text>
<rect x="218" y="10" width="188" height="70" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="312.0" y="25.0" font-size="13" fill="var(--purple)" text-anchor="middle" font-weight="700">Insulin + glucose</text>
<text x="312.0" y="41.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">phosphate moves back</text>
<text x="312.0" y="57.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">into cells to make ATP</text>
<text x="312.0" y="73.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">serum falls</text>
<path d="M202,45 L216,45" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#phosphate-hero-or-villain-a3)"/>
<path d="M312,80 L312,100 L210,100 L210,118" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#phosphate-hero-or-villain-a3)"/>
<rect x="110" y="120" width="200" height="48" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210.0" y="140.0" font-size="13" fill="var(--red)" text-anchor="middle" font-weight="700">Body store depleted</text>
<text x="210.0" y="156.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">up to 1.0 mmol/kg</text>
<path d="M165,168 L108,192" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#phosphate-hero-or-villain-a3)"/>
<path d="M255,168 L312,192" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#phosphate-hero-or-villain-a3)"/>
<rect x="14" y="194" width="188" height="142" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="108.0" y="221.0" font-size="13" fill="var(--red)" text-anchor="middle" font-weight="700">Villain: replace</text>
<text x="108.0" y="237.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">below 1.0 mmol/L with</text>
<text x="108.0" y="253.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">weak diaphragm or limbs</text>
<text x="108.0" y="269.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">failed weaning</text>
<text x="108.0" y="285.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">cardiac dysfunction</text>
<text x="108.0" y="301.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">rhabdomyolysis</text>
<text x="108.0" y="317.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">haemolysis</text>
<rect x="218" y="194" width="188" height="142" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="312.0" y="229.0" font-size="13" fill="var(--green)" text-anchor="middle" font-weight="700">Bystander: watch</text>
<text x="312.0" y="245.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">mild, no symptoms</text>
<text x="312.0" y="261.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">recheck every 4 h</text>
<text x="312.0" y="277.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">feed early</text>
<text x="312.0" y="293.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">routine IV phosphate</text>
<text x="312.0" y="309.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">can lower Ca and Mg</text>
<rect x="60" y="348" width="300" height="52" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="370.0" font-size="13" fill="var(--teal)" text-anchor="middle" font-weight="700">Verdict</text>
<text x="210.0" y="386.0" font-size="12" fill="var(--ink)" text-anchor="middle" font-weight="400">measure in all, treat selectively</text>
</svg>
:::

## DKA compared with HHS {#hhs toc="DKA vs HHS"}

| Feature | DKA | HHS |
| --- | --- | --- |
| Insulin | Severe deficiency | Relative deficiency |
| Typical patient | Younger, type 1 or ketosis-prone type 2 | Older, type 2, frail |
| Onset | Hours to days | Days to weeks |
| Glucose | ≥200 mg/dL or known diabetes | ≥600 mg/dL (33.3 mmol/L) |
| Osmolality | Variable | Effective >300, or total >320 mOsm/kg |
| β-hydroxybutyrate | ≥3.0 mmol/L | <3.0 mmol/L |
| pH and bicarbonate | pH <7.3 or HCO₃⁻ <18 | pH ≥7.3 and HCO₃⁻ ≥15 |
| Water deficit | About 100 mL/kg | About 100–220 mL/kg |
| Kussmaul breathing | Common | Absent unless mixed |
| Neurology | Proportional to acidosis | Coma, focal signs, seizures more frequent |
| Thrombosis | Raised risk | Higher risk |
| Mortality | Lower | Higher |

All four HHS criteria are needed: hyperglycaemia, hyperosmolality, no significant ketonaemia and no significant acidosis.[^1] Mixed DKA and HHS is common and is treated as DKA.

### What changes in HHS

::: algo
- **Fluid first** 0.9% saline or balanced crystalloid => Replace about half the deficit in the first 12 hours.[^3]
- **Insulin lower** No significant ketones => 0.05 U/kg/h. The consensus starts it with treatment; JBDS waits until glucose stops falling with fluid alone.[^3]
- **Mixed picture** β-hydroxybutyrate ≥3.0, or acidosis => 0.1 U/kg/h.
- **Glucose below 250 mg/dL** => Add 5–10% dextrose; hold 200–250 mg/dL until osmolality recovers.
- **Osmolality not falling** Despite positive balance => Consider 0.45% saline.
:::

> [!warn] **Correction limits in HHS:** osmolality falls 3–8 mOsm/kg per hour, sodium no more than 10 mmol/L in 24 hours, glucose no faster than 90–120 mg/dL per hour.[^1] A rise in measured sodium as glucose falls is expected and is not by itself a reason for hypotonic fluid.

**HHS has resolved** when osmolality is below 300 mOsm/kg, urine output is above 0.5 mL/kg/h, glucose is below 250 mg/dL and cognition has returned towards baseline.[^1]

## Monitoring {#monitoring}

| Parameter | Frequency | Target or trigger |
| --- | --- | --- |
| Capillary glucose | Every 1 hour | 150–200 mg/dL after dextrose starts |
| Blood ketones | Every 1–2 hours | Fall ≥0.5 mmol/L per hour |
| Venous gas and K⁺ | 1 h, 2 h, then every 2–4 h | HCO₃⁻ rise about 3 mmol/L per hour |
| K⁺ after insulin starts | At 2 h, then every 4 h | 4–5 mmol/L |
| Electrolytes, phosphate, creatinine | Every 4 h until resolution | Corrected Na and osmolality trend |
| Magnesium, calcium | Baseline, then with replacement | Keep normal |
| Osmolality (HHS) | Every 1 hour early, then every 4 h | Fall 3–8 mOsm/kg per hour |
| GCS and pupils | Every 1 hour early | Any fall is urgent |
| Urine output and balance | Every 1 hour | ≥0.5 mL/kg/h |
| Cardiac monitor | Continuous | T waves, U waves, ischaemia |
| Lungs and volume | Each review, ultrasound | New B-lines: slow fluids |
| Feet and pressure areas | Daily | Heel protection in HHS and coma |

Venous blood is adequate for pH and bicarbonate; arterial sampling is for oxygenation problems.[^1]

### Resolution is not the anion gap

Define resolution by ketones below 0.6 mmol/L with venous pH at least 7.3 or bicarbonate at least 18 mmol/L. The anion gap and urine ketones are not the criteria in the 2024 consensus.[^1] DKA still unresolved at 24 hours needs senior review of insulin delivery and the precipitant.

::: figure what-moves-when alt="Schematic trends of glucose, ketones, potassium and phosphate"
Figure 3. What moves when.
<svg viewBox="0 0 420 504" role="img" aria-label="Schematic trends of glucose, ketones, potassium and phosphate" preserveAspectRatio="xMidYMid meet">
<defs>
<marker id="what-moves-when-a2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/>
</marker>
</defs>
<rect width="420" height="504" fill="var(--card)"/>
<text x="210" y="18" font-size="13" fill="var(--ink)" text-anchor="middle" font-weight="700">Typical direction of change on treatment</text>
<text x="210" y="34" font-size="11" fill="var(--muted)" text-anchor="middle" font-weight="400">Schematic, not patient data</text>
<text x="12" y="60" font-size="13" fill="var(--orange)" text-anchor="start" font-weight="700">Glucose</text>
<text x="408" y="60" font-size="11" fill="var(--muted)" text-anchor="end" font-weight="400">falls first</text>
<rect x="12" y="68" width="396" height="78" rx="6" fill="var(--bg)" stroke="var(--line)"/>
<path d="M12,112 H408" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="404" y="108" font-size="10" fill="var(--muted)" text-anchor="end" font-weight="400">250 mg/dL: add dextrose</text>
<polyline points="12,74 28,86 62,110 111,118 210,120 408,116" fill="none" stroke="var(--orange)" stroke-width="3" stroke-linejoin="round"/>
<text x="12" y="170" font-size="13" fill="var(--purple)" text-anchor="start" font-weight="700">Ketones</text>
<text x="408" y="170" font-size="11" fill="var(--muted)" text-anchor="end" font-weight="400">clear later</text>
<rect x="12" y="178" width="396" height="78" rx="6" fill="var(--bg)" stroke="var(--line)"/>
<path d="M12,244 H408" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="404" y="240" font-size="10" fill="var(--muted)" text-anchor="end" font-weight="400">0.6 mmol/L</text>
<polyline points="12,186 37,196 78,216 128,236 177,247 408,250" fill="none" stroke="var(--purple)" stroke-width="3" stroke-linejoin="round"/>
<text x="12" y="280" font-size="13" fill="var(--teal)" text-anchor="start" font-weight="700">Potassium</text>
<text x="408" y="280" font-size="11" fill="var(--muted)" text-anchor="end" font-weight="400">early dip: replace</text>
<rect x="12" y="288" width="396" height="78" rx="6" fill="var(--bg)" stroke="var(--line)"/>
<path d="M12,340 H408" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="404" y="336" font-size="10" fill="var(--muted)" text-anchor="end" font-weight="400">3.5 mmol/L</text>
<polyline points="12,308 37,330 78,346 128,340 210,330 408,324" fill="none" stroke="var(--teal)" stroke-width="3" stroke-linejoin="round"/>
<text x="12" y="390" font-size="13" fill="var(--red)" text-anchor="start" font-weight="700">Phosphate</text>
<text x="408" y="390" font-size="11" fill="var(--muted)" text-anchor="end" font-weight="400">nadir about day 2</text>
<rect x="12" y="398" width="396" height="78" rx="6" fill="var(--bg)" stroke="var(--line)"/>
<path d="M12,450 H408" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="18" y="462" font-size="10" fill="var(--muted)" text-anchor="start" font-weight="400">1.0 mmol/L</text>
<polyline points="12,416 62,434 128,452 260,464 309,456 408,440" fill="none" stroke="var(--red)" stroke-width="3" stroke-linejoin="round"/>
<text x="12.0" y="494" font-size="11" fill="var(--muted)" text-anchor="start" font-weight="400">0 h</text>
<text x="111.0" y="494" font-size="11" fill="var(--muted)" text-anchor="middle" font-weight="400">12 h</text>
<text x="210.0" y="494" font-size="11" fill="var(--muted)" text-anchor="middle" font-weight="400">24 h</text>
<text x="309.0" y="494" font-size="11" fill="var(--muted)" text-anchor="middle" font-weight="400">36 h</text>
<text x="408.0" y="494" font-size="11" fill="var(--muted)" text-anchor="end" font-weight="400">48 h</text>
</svg>
:::

## After the acute phase {#posticu toc="Post-ICU care"}

### Transition to subcutaneous insulin

::: steps
- **Confirm readiness** Ketoacidosis resolved, haemodynamically stable, able to eat, trigger controlled. If not eating, continue IV insulin with glucose.
- **Choose the dose** Previously well controlled: resume the home regimen. Insulin-naive: 0.5–0.6 U/kg/day. Frail or kidney failure: about 0.3 U/kg/day.
- **Split it** About half as basal (once or twice daily) and half as rapid-acting with meals, plus correction doses.
- **Overlap** Give the subcutaneous dose 1–2 hours before stopping the infusion.
- **Watch for rebound** Glucose before meals, at bedtime and overnight; ketones if glucose is above 250 mg/dL; potassium and phosphate next day.
:::

Worked example: 70 kg, insulin-naive, at 0.5 U/kg/day gives 35 units a day: about 17 units basal and 6 units with each of three meals.

### Before step-down and discharge

- Name the precipitant in the summary and state what prevents the next one.
- New or unclear diabetes type: C-peptide and islet autoantibodies (GAD65, IA-2, ZnT8). Some ketosis-prone type 2 patients can later reduce insulin under specialist follow-up.
- **SGLT2 inhibitor:** not routinely restarted after DKA.[^1] For planned surgery these drugs are stopped 3 days before (ertugliflozin 4 days).
- Review steroids, antipsychotics and other triggers with the prescriber.
- Dietitian, diabetes educator, inspection of injection technique and sites.
- Screen for depression (PHQ-9), diabetes distress and cost or access barriers.

### Sick-day rules to teach

- Never stop basal insulin, even when not eating.
- When unwell, check glucose and blood ketones every 2–4 hours and keep drinking.
- Ketones 0.6–1.5 mmol/L: extra rapid-acting insulin as planned and recheck in 2 hours. 1.5–3.0: call the diabetes team. Above 3.0, persistent vomiting or drowsiness: go to hospital.

### Follow-up

- Review within 2–4 weeks; offer continuous glucose monitoring; ensure insulin, strips and ketone testing supplies before discharge.[^1]
- Readmission is common (up to 22%), and most recurrent DKA is due to insufficient insulin use.[^1]
- After a long ICU stay, screen for weakness, cognitive and psychological effects.
- Tell the patient to return for facial pain, nasal crusting, eye swelling or black discharge.

## Sources {#sources}

::: refs
1. [Umpierrez GE et al. Hyperglycemic crises in adults with diabetes: a consensus report. Diabetes Care 2024;47:1257-75](https://doi.org/10.2337/dci24-0032)
2. [JBDS-IP. Management of diabetic ketoacidosis in adults, care pathway, March 2023](https://abcd.care/sites/abcd.care/files/site_uploads/JBDS_Guidelines_Current/JBDS_02_Single_page_pathway_March_2023.pdf)
3. [Mustafa OG et al. Management of hyperosmolar hyperglycaemic state in adults: JBDS guideline. Diabet Med 2023;40:e15005](https://doi.org/10.1111/dme.15005)
4. [Self WH et al. Balanced crystalloids vs saline in adults with diabetic ketoacidosis. JAMA Netw Open 2020](https://doi.org/10.1001/jamanetworkopen.2020.24596)
5. [Liu Y et al. Balanced crystalloids versus normal saline in diabetic ketoacidosis: meta-analysis. Front Endocrinol 2024](https://doi.org/10.3389/fendo.2024.1367916)
6. [Fisher JN, Kitabchi AE. Randomized study of phosphate therapy in diabetic ketoacidosis. J Clin Endocrinol Metab 1983](https://doi.org/10.1210/jcem-57-1-177)
7. [Sieben NA et al. Hypophosphatemia in diabetic ketoacidosis during intensive care admission. Med Sci 2026](https://doi.org/10.3390/medsci14020249)
8. [Yoshida T, Takemoto M. Cardiac and neurological impairment with mild hypophosphatemia in DKA: case report. J Diabetes Investig 2021](https://doi.org/10.1111/jdi.13357)
9. [Glaser N et al. ISPAD 2022 guideline: diabetic ketoacidosis and hyperglycaemic hyperosmolar state. Pediatr Diabetes 2022](https://doi.org/10.1111/pedi.13406)
10. [Mahesh MG et al. Clinical patterns and precipitating events of diabetic ketoacidosis (Mysuru)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5449836)
11. [ICMR Standard Treatment Workflow: diabetic ketoacidosis](https://www.icmr.gov.in/icmrobject/uploads/STWs/1726567244_diabetic_ketoacidosis.pdf)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
