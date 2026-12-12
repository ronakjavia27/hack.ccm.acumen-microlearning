<!-- hcm-bundle: aki-classification-rifle-akin-kdigo | uid: dgksxmwx | rev: 0 | dialect: 1 -->
---
title: "AKI Classification Systems — RIFLE, AKIN and KDIGO"
h1: "📊 AKI Classification Systems: RIFLE, AKIN and KDIGO"
subtitle: "Critical care nephrology · criteria, staging, sensitivity, pitfalls and a practical ICU algorithm"
system: "Nephrology"
subtopic: "AKI Staging"
chips: ["Evolution 2004–2012", "Side-by-side criteria", "Why KDIGO", "Pitfalls", "Algorithm"]
footer: "Sources: RIFLE (ADQI 2004), AKIN (2007), KDIGO AKI guideline 2012, repository note; retrieved 2026-12-07 · Educational summary, confirm with local protocol."
date_added: "2026-12-09"
---

## Overview and history {#overview toc="Overview"}

> [!pearl] **In 30 seconds:** RIFLE (2004) gave the first AKI definition; AKIN (2007) added a 48 h window and dropped GFR criteria; KDIGO (2012) merged both, is the most sensitive, and is the ICU standard. Stage by the worst of creatinine or urine output.

| System | Year | Body | Key innovation |
| --- | --- | --- | --- |
| RIFLE | 2004 | Acute Dialysis Quality Initiative (ADQI) | First standardised definition; 5 grades |
| AKIN | 2007 | Acute Kidney Injury Network | Modified RIFLE; 48 h window for a small rise; dropped GFR criteria |
| KDIGO | 2012 | Kidney Disease: Improving Global Outcomes | Merged RIFLE and AKIN; most sensitive; guideline standard[^1] |

> [!mnemo] **Mnemonic:** RIFLE = Risk, Injury, Failure, Loss, End-stage kidney disease.

## Diagnostic criteria and staging {#criteria toc="Criteria"}

| Item | RIFLE | AKIN | KDIGO |
| --- | --- | --- | --- |
| Creatinine | ≥1.5× baseline, or GFR fall >25% | Rise ≥0.3 mg/dL (26.5 µmol/L) or ≥1.5× baseline | Rise ≥0.3 mg/dL within 48 h, or ≥1.5× baseline within 7 days |
| Urine output | <0.5 mL/kg/h for 6 h | <0.5 mL/kg/h for 6 h | <0.5 mL/kg/h for 6 h |
| Time window | 1–7 days, sustained >24 h | 48 h | 48 h (0.3 mg/dL) or 7 days (1.5×) |
| Baseline | Known or presumed within 7 days | Known or presumed | Known or presumed within 7 days |
| GFR criteria | Yes | No | No |

### Staging side by side

| Severity | RIFLE / AKIN / KDIGO | Creatinine | Urine output |
| --- | --- | --- | --- |
| Mild | Risk / Stage 1 / Stage 1 | 1.5–1.9× baseline, or rise ≥0.3 mg/dL | <0.5 mL/kg/h for 6–12 h |
| Moderate | Injury / Stage 2 / Stage 2 | 2.0–2.9× baseline | <0.5 mL/kg/h for ≥12 h |
| Severe | Failure / Stage 3 / Stage 3 | ≥3× baseline, or ≥4.0 mg/dL, or RRT started | <0.3 mL/kg/h for ≥24 h, or anuria for 12 h |
| Outcome | Loss: persistent AKI >4 weeks | No equivalent | No equivalent |
| Outcome | ESKD: >3 months | No equivalent | No equivalent |

- KDIGO stage 3 in patients under 18 years also includes eGFR below 35 mL/min/1.73 m².
- RIFLE has two outcome classes, Loss and ESKD, that AKIN and KDIGO do not.

## Key differences {#diff toc="Differences"}

| Feature | RIFLE | AKIN | KDIGO |
| --- | --- | --- | --- |
| Sensitivity | Lowest | Intermediate | Highest |
| Outcome classes | Loss, ESKD | None | None |
| Stages | Risk, Injury, Failure | 1, 2, 3 | 1, 2, 3 |
| ICU mortality prediction | Good | Good | Best (slightly) |
| ICU role | Historical | Historical | Current standard |
{: noclass}

> [!mnemo] **Mnemonic:** KDIGO = AKIN + RIFLE + better time windows.

## Why KDIGO is preferred in the ICU {#icu toc="ICU use"}

::: grid g2
::: card teal
#### Evidence for KDIGO

- Identifies about 5–10% more AKI than AKIN and about 15–20% more than RIFLE.
- Patients picked up by KDIGO but missed by RIFLE or AKIN had about 4-fold higher odds of in-hospital death.
- Urine output criteria detect AKI about 11 h earlier than creatinine alone.
- Endorsed by KDIGO and major critical care societies as the ICU standard.
:::

::: card blue
#### Clinical applications

- Screening: daily creatinine and hourly urine output in ICU patients.
- Staging: severity, RRT planning and prognosis.
- Research: standard trial endpoint.
- Quality: AKI incidence and stage mix for benchmarking.
:::
:::

## Pitfalls {#pit}

| Pitfall | Explanation | Solution |
| --- | --- | --- |
| Unknown baseline creatinine | Many ICU patients lack a recent value | Back-calculate with the MDRD equation assuming eGFR 75 mL/min/1.73 m²; document the assumption |
| Fluid overload | Dilutes creatinine and masks AKI | Use urine output and clinical context; cystatin C if available |
| Oliguria missed | Urine not measured hourly; catheter problems | Hourly charting; bladder scan if anuric |
| Delayed creatinine rise | Lags actual GFR fall by 24–48 h | Use urine output; consider NGAL or TIMP-2·IGFBP7 |
| Non-renal creatinine rise | Rhabdomyolysis, trimethoprim, cimetidine, ketoacidosis | Check CK and drug history |
| AKI on CKD | Misclassified | Apply KDIGO to the acute change from baseline |
| Children | Adult criteria fit poorly | Use pRIFLE or KDIGO paediatric modifications |

| System | Specific limitation |
| --- | --- |
| RIFLE | Less sensitive, misses early AKI; GFR criteria impractical in the ICU |
| AKIN | 48 h window misses slowly rising creatinine; no outcome classes |
| KDIGO | Still creatinine-dependent; urine output underused; no validated routine biomarker |

> [!warn] **Pitfall:** a positive fluid balance above about 10% of body weight can mask AKI severity.

## Practical ICU algorithm {#algo toc="Algorithm"}

::: steps
- **Identify risk**Sepsis, shock, nephrotoxins, surgery.
- **Baseline**Known or estimated creatinine.
- **Monitor**Creatinine daily, urine output hourly.
- **Apply KDIGO**Rise ≥0.3 mg/dL in 48 h, ≥1.5× in 7 days, or urine <0.5 mL/kg/h for 6 h means stage 1 AKI.
:::

::: algo
- **Stage**By the worst criterion, creatinine or urine output (not the average). => **Act**Look for reversible causes and start the KDIGO bundle: hemodynamics, nephrotoxin avoidance, renal drug dosing.
- **Stage 3 with complications**Hyperkalemia, acidosis, volume overload, uremia => **RRT**Decide by life-threatening complications, not by stage alone.
:::

## Prognostic value {#prog toc="Prognosis"}

- All three systems predict ICU and hospital mortality (AUROC about 0.72–0.76).
- KDIGO discriminates slightly better, notably in cirrhosis, type 1 cardiorenal syndrome and sepsis-associated AKI.
- Stage 3 carries about 3–5 times the mortality of stage 1.

> [!pearl] **Pearl:** urine output is the early warning system; do not wait for creatinine to rise.

## Sources {#sources}

Criteria from the RIFLE (ADQI 2004), AKIN (2007) and KDIGO (2012) publications; sensitivity and prognostic figures from the repository note's cited comparisons. Confirm with local protocol. Retrieved 2026-12-07.
{: .small}

::: refs
1. [KDIGO Clinical Practice Guideline for Acute Kidney Injury, Kidney Int Suppl 2012](https://kdigo.org/guidelines/acute-kidney-injury/)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::

