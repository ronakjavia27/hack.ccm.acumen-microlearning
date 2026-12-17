<!-- hcm-bundle: pr-ecmo-rca | uid: 5782vmb5 | rev: 0 | dialect: 1 -->
---
title: "Regional citrate anticoagulation (RCA) — circuit setup"
h1: "Regional citrate anticoagulation (RCA) — circuit setup"
subtitle: "Citrate chelates ionised calcium in the circuit (no Ca²⁺ = no coagulation); citrate is partly removed in effluent and the rest metabolised to bicarbonate; calcium is replaced systemically."
system: "Renal Replacement & Blood Purification"
subtopic: "Regional citrate anticoagulation (RCA) — circuit setup"
chips: ["C8", "Renal Replacement & Blood Purification"]
footer: "Settings and ranges are typical adult values; device models, software and local protocols differ — check the machine in hand and your unit's protocol. For revision only."
kind: "practical"
order: 1608
---

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Calcium (factor IV) is needed at several steps of coagulation; circuit **iCa <0.35 mmol/L** → effective anticoagulation **only inside the circuit** (regional).
- Citrate–calcium complexes are small → ~30–60% removed by diffusion/convection in effluent (more with higher dialysate/effluent flow).
- Returned citrate is metabolised in **liver, muscle, kidney (Krebs cycle)**: **1 citrate → 3 HCO₃⁻** → buffer source; Ca²⁺ released and topped up by the calcium infusion.
- **Metabolic "levers"**: more citrate delivered (↑ Qb at fixed citrate dose) → more bicarbonate (alkalosis); more citrate removed (↑ dialysate/effluent) → less bicarbonate (acidosis).

::: grid flow
::: card fs hd
Citrate circuit (example: Prismaflex CVVHDF / multiFiltrate Ci-Ca CVVHD)
:::

::: card fs
**Access line** → **citrate infused immediately pre-filter** (Prismaflex: **PBP** with Prismocitrate 18/0 or Regiocit · Ci-Ca: 4% trisodium citrate 136 mmol/L via integrated pump) [Citrate pump coupled to blood pump — both stop together]{.side}
:::

::: card fs
**Filter** with **calcium-free** dialysate/replacement (e.g., Prismocal B22 / Ci-Ca dialysate K2/K4) [Post-filter sample → target iCa 0.25–0.35 mmol/L]{.side}
:::

::: card fs
**Calcium infusion** (CaCl₂ or Ca gluconate) into return line or separate CVC [Systemic sample (arterial) → target iCa 1.0–1.2 mmol/L (Ci-Ca 1.12–1.20)]{.side}
:::

::: card fs go
Return to patient → citrate metabolised → HCO₃⁻
:::
:::

## 2 · Components {#components toc="2 Components"}

- CRRT machine with citrate/calcium software (Prismaflex/PrisMax Citrate-Calcium module; multiFiltrate **Ci-Ca**) or separate infusion pumps (protocol-locked).
- **Citrate solution**: dilute (Prismocitrate 18/0, Regiocit — 18 mmol/L citrate in replacement-type fluid) or concentrated (4% trisodium citrate, ACD-A).
- **Calcium-free** dialysate/replacement; **calcium** infusion; ± magnesium supplementation; blood gas analyser for iCa (post-filter + systemic).

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- **First-line anticoagulation for CRRT** in patients without contraindication (KDIGO 2012, 2B) — including those not at bleeding risk
- High bleeding risk, recent surgery, HIT
- Also SLED, TPE (centrifugal ACD-A), dialysis catheter locks (4%)
:::

::: card
#### Contraindications (relative)

- **Severe liver failure** (↓ citrate metabolism)
- **Severe lactic acidosis/shock with poor perfusion** (lactate >~4–8 mmol/L and rising)
- Inborn errors of citrate metabolism; inability to monitor iCa
- Use with caution (reduced dose, closer monitoring) in moderate liver dysfunction
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | Typical target |
| --- | --- |
| Citrate dose | **3–4 mmol per litre blood** (Ci-Ca default 4 mmol/L) |
| Blood flow | 100–150 mL/min (Ci-Ca 100 mL/min with dialysate ~2 L/h) |
| Post-filter iCa | **0.25–0.35 mmol/L** |
| Systemic iCa | **1.0–1.2 mmol/L** |
| Calcium dose | Ci-Ca: ~1.7 mmol per litre effluent (auto-coupled); adjust by systemic iCa |
| **Total Ca / iCa ratio** | **<2.5** (≥2.5 = citrate accumulation) |
| Monitoring | Post-filter + systemic iCa 1 h after start/changes, then 6–8-hourly; ABG, Na⁺, Mg²⁺, PO₄, total Ca daily |
{: noclass}

## 5 · Troubleshooting — adjustment algorithm {#troubleshooting-adjustment-algorithm toc="5 Troubleshooting"}

| Finding | Meaning | Adjust |
| --- | --- | --- |
| Post-filter iCa >0.35 | Under-anticoagulated circuit | ↑ citrate dose (e.g., +0.2–0.5 mmol/L) |
| Post-filter iCa <0.25 | Excess citrate | ↓ citrate dose |
| Systemic iCa <1.0 | Insufficient calcium replacement (or accumulation) | ↑ Ca infusion; check ratio |
| Systemic iCa >1.2–1.3 | Excess calcium | ↓ Ca infusion |
| **Metabolic alkalosis** | Citrate load > need (more HCO₃⁻) | ↑ dialysate/effluent flow (more citrate removed) or ↓ Qb; lower-bicarbonate fluid |
| Metabolic acidosis, ratio normal | Too little buffer | ↑ Qb (more citrate delivered) or ↓ dialysate; ↑ bicarbonate in fluid |
| **Citrate accumulation**: ↑ total Ca, ↓ iCa, ratio ≥2.5, ↑ anion gap acidosis, rising Ca requirement | Impaired metabolism (liver failure, shock) | **↓ or stop citrate**, ↑ effluent, switch anticoagulation |
| Hypernatraemia | Trisodium citrate sodium load | Lower-Na dialysate |
| Filter clotting despite citrate | Access problems, low Qb pauses, high FF | Check catheter, iCa post-filter, FF |
{: noclass}

::: grid flow
::: card fs hd
Rising Ca requirement or worsening acidosis on citrate?
:::

::: card fs q
Total Ca / iCa ratio ≥2.5?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs st
Citrate accumulation → reduce/stop citrate, ↑ clearance, treat shock/liver failure, heparin or no-anticoagulant CRRT
:::
:::

::: card
[NO]{.lab}

::: card fs go
Buffer imbalance → adjust Qb/dialysate ratio and calcium dose
:::
:::
:::
:::

## 6 · Complications {#complications toc="6 Complications"}

- **Hypocalcaemia** (arrhythmia, hypotension) if calcium infusion fails · **hypercalcaemia** if calcium continues while circuit stopped (use coupled pumps) · **metabolic alkalosis** · citrate accumulation (acidosis) · **hypernatraemia** · **hypomagnesaemia** (chelated) · **hypophosphataemia** · protocol/pump errors (separate pumps).

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Protocol-dependent, needs frequent iCa measurement and trained staff; caution in liver failure/shock.
- **RICH** (Zarbock, JAMA 2020; n=638): citrate vs systemic heparin — **filter life 47 vs 26 h**; 90-day mortality 51.2% vs 53.6% (NS); **bleeding 5.1% vs 16.9%**; more new infections (68.0% vs 55.4%) and hypophosphataemia with citrate.
- Meta-analyses: citrate ↑ circuit life, ↓ bleeding, similar mortality. **KDIGO 2012**: citrate preferred for CRRT (2B).
- In liver dysfunction, observational studies show citrate is often feasible with careful monitoring (reduced dose).

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - "Where do you sample post-filter iCa and why?" → after the filter, before calcium is added: shows circuit anticoagulation.
> - "Patient alkalotic on citrate — increase or decrease blood flow?" → **decrease Qb** (less citrate delivered) or increase dialysate (more removed).
> - "What is the earliest sign of accumulation?" → rising calcium requirement with ↑ total/ionised Ca ratio.
