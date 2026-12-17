<!-- hcm-bundle: pr-mon-abg | uid: sdt6vxra | rev: 0 | dialect: 1 -->
---
title: "Blood gas analyser (with co-oximetry, electrolytes, metabolites)"
h1: "Blood gas analyser (with co-oximetry, electrolytes, metabolites)"
subtitle: "Electrochemical sensors measure pH, PCO₂, PO₂ and electrolytes in whole blood at 37 °C; spectrophotometry measures haemoglobin species; the rest is calculated."
system: "Point-of-Care Lab & Metabolic Monitoring"
subtopic: "Blood gas analyser (with co-oximetry, electrolytes, metabolites)"
chips: ["A3", "Point-of-Care Lab & Metabolic Monitoring"]
footer: "Values are typical adult figures; device models, reagents and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 803
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

pH 7.35–7.45 · PaCO₂ 35–45 · HCO₃⁻ 22–26 · BE ±2 · lactate <2 · AG 8–12 · analyse <15–30 min
:::

::: card gl2
#### Must-quote

Clark (PO₂) · Severinghaus (PCO₂) · glass pH electrode · Henderson–Hasselbalch
:::

::: card gl3
#### Classic trap

Air bubble → PO₂ drifts towards ~150, PCO₂ falls. Excess liquid heparin → PCO₂ and HCO₃⁻ fall
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

| Parameter | Sensor | Principle |
| --- | --- | --- |
| **pH** | Glass electrode + reference (Ag/AgCl or calomel) | H⁺-sensitive glass generates potential (Nernst equation: ~61.5 mV per pH unit at 37 °C) — potentiometric |
| **PCO₂** | **Severinghaus** electrode | CO₂ diffuses through a membrane into bicarbonate solution → changes pH measured by glass electrode (log relationship) |
| **PO₂** | **Clark** polarographic electrode | Platinum cathode at −0.6 V reduces O₂; current ∝ PO₂ (amperometric) |
| Na⁺, K⁺, Ca²⁺, Cl⁻ | Ion-selective electrodes (direct ISE) | Selective membranes (e.g., valinomycin for K⁺) |
| Glucose, lactate | Enzymatic amperometric | Oxidase → H₂O₂ measured |
| Hb species | **Co-oximetry** | Multi-wavelength spectrophotometry: HbO₂, HHb, COHb, MetHb → measured SaO₂, total Hb |
| Calculated | Software | HCO₃⁻ (Henderson–Hasselbalch), base excess, calculated SaO₂, anion gap, P/F, A–a gradient |
{: noclass}

## 2 · Components {#components toc="2 Components"}

- Analyser with measuring cartridge/electrode module at 37 °C, calibration gases/solutions (2-point calibration), QC material, printer/LIS link.
- **Sample syringe**: pre-filled **dry balanced (electrolyte-balanced) lithium heparin**, cap to exclude air; arterial line sampling with dead-space discard (≥2–3× dead space).

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Oxygenation/ventilation assessment, acid–base disorders, shock (lactate), electrolyte emergencies (K⁺, Ca²⁺, Na⁺)
- CO/cyanide/methaemoglobin poisoning (co-oximetry)
- Ventilator titration, ECMO (pre/post-oxygenator gases), DKA monitoring
- ScvO₂, Pv–aCO₂ gap (venous + arterial pair)
:::

::: card
#### Contraindications (arterial puncture)

- Abnormal modified Allen test/poor collateral (radial), AV fistula limb, local infection
- Coagulopathy (relative, use compressible site)
- Venous gas acceptable for pH, HCO₃⁻, lactate, electrolytes (not PO₂)
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | Normal | Parameter | Normal |
| --- | --- | --- | --- |
| pH | 7.35–7.45 | Lactate | <2 mmol/L |
| PaCO₂ | 35–45 mmHg | COHb | <2% (smokers <10%) |
| PaO₂ | 80–100 mmHg (falls with age) | MetHb | <1.5% |
| HCO₃⁻ | 22–26 mmol/L | iCa²⁺ | 1.1–1.3 mmol/L |
| Base excess | −2 to +2 | Anion gap (Na − Cl − HCO₃) | 8–12 (correct +2.5 per 10 g/L albumin fall) |
{: noclass}

#### Acid–base in 5 steps

::: grid flow
::: card fs
\1. pH: acidaemia (<7.35) or alkalaemia (>7.45)?
:::

::: card fs
\2. Primary process: PaCO₂ (respiratory) or HCO₃⁻ (metabolic) moving in the direction of the pH change?
:::

::: card fs
\3. Compensation: metabolic acidosis → **Winter's** expected PaCO₂ = 1.5 × HCO₃⁻ + 8 (±2) · metabolic alkalosis → PaCO₂ ≈ 0.7 × HCO₃⁻ + 21
:::

::: card fs
\4. Anion gap (albumin-corrected): high → MUDPILES / lactate / ketones / toxic alcohols (osmolar gap)
:::

::: card fs go
\5. Delta ratio (ΔAG/ΔHCO₃⁻): <1 → coexisting normal-AG acidosis · 1–2 → pure HAGMA · >2 → coexisting metabolic alkalosis
:::
:::

Measured at 37 °C. In hypothermia: **alpha-stat** (uncorrected values, preserves autoregulation — adults) vs **pH-stat** (temperature-corrected, adds CO₂ — paediatric cardiac surgery).
{: .small}

## 5 · Troubleshooting — pre-analytical errors {#troubleshooting-pre-analytical-errors toc="5 Troubleshooting"}

| Error | Effect | Prevent |
| --- | --- | --- |
| **Air bubble** | PO₂ → ~150 mmHg (falsely ↑ if low, ↓ if very high), PCO₂ ↓, pH ↑ | Expel air immediately, cap |
| **Delay** at room temp | Cell metabolism: PO₂ ↓, PCO₂ ↑, pH ↓, lactate ↑, glucose ↓ (leukocyte larceny with very high WBC) | Analyse <15–30 min (ice only for glass syringes) |
| **Excess liquid heparin**/saline dilution | PCO₂ ↓, HCO₃⁻ ↓, iCa ↓ (heparin binds Ca), electrolytes diluted | Pre-heparinised dry syringes; discard dead space |
| Haemolysis | K⁺ ↑ | Gentle sampling, no shaking |
| Venous sample | Low PO₂, SaO₂ mismatch with SpO₂ | Pulsatile flash, check line |
| Calculated vs measured SaO₂ | Calculated SaO₂ falsely normal in CO poisoning/MetHb | Use co-oximetry |
{: noclass}

**Direct vs indirect ISE**: blood gas (direct, whole blood) Na⁺ is unaffected by lipids/protein; lab (indirect, diluted) shows **pseudohyponatraemia** in hyperlipidaemia/hyperproteinaemia, and differences in hypoalbuminaemia.
{: .small}

## 6 · Complications (sampling) {#complications-sampling toc="6 Complications (samplin"}

- Arterial puncture: haematoma, arterial spasm/thrombosis, ischaemia, pseudoaneurysm, nerve injury · iatrogenic anaemia (repeated sampling) · infection/contamination of arterial lines · needlestick injury.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Snapshot; calculated values (HCO₃⁻, BE, SaO₂) carry assumptions; point-of-care glucose/lactate can differ from lab; regular QC needed.
- Venous vs arterial agreement: pH (~0.03 lower), HCO₃⁻ similar, lactate similar; PCO₂ variable — venous gas acceptable for screening in many settings (meta-analyses, Byrne 2014).
- Lactate-guided resuscitation (Jansen, AJRCCM 2010) and CRT vs lactate (ANDROMEDA-SHOCK 2019) — SSC 2026 suggests serial lactate.
