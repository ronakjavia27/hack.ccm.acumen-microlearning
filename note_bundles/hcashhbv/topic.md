<!-- hcm-bundle: iv-fluids-drnb-ccm | uid: hcashhbv | rev: 0 | dialect: 1 -->
---
title: "IV Fluids — DrNB CCM Rapid Review"
h1: "💧 IV Fluids — Rapid Review"
subtitle: "DrNB / DM Critical Care final exam · composition · osmolarity · indications · contraindications · trials · protocols"
system: "Multisystem"
subtopic: "IV Fluids"
chips: ["Physiology", "Master tables", "18 fluid cards", "35+ trials", "Protocols", "Formulas", "Flashcards"]
footer: "DrNB / DM CCM rapid review · Values are typical; brand formulations vary — verify against product labels and current guidelines before clinical use."
template: "v1"
date_added: "2026-12-07"
---

## Physiology at a glance {#phys toc="Physiology"}

::: grid g2
::: card teal
#### Body fluid compartments (70 kg man)

| Compartment | % body wt | Litres |
| --- | --- | --- |
| Total body water | 60% | 42 L |
| ICF (⅔ TBW) | 40% | 28 L |
| ECF (⅓ TBW) | 20% | 14 L |
| &nbsp;&nbsp;Interstitial (¾ ECF) | 15% | 10.5 L |
| &nbsp;&nbsp;Plasma (¼ ECF) | 5% | 3.5 L |
{: bare style="min-width:0"}

TBW: 0.6 × wt (men), 0.5 (women, elderly men), 0.45 (elderly women). Blood volume ≈ 70 mL/kg adult, 80 mL/kg child, 85–90 mL/kg neonate.
{: .small}
:::

::: card teal
#### Where does 1 L go? (classic teaching, after equilibration)

::: dist
- D5W | 8 | ~80 mL {b}
- 0.45% NaCl | 17 | ~170 mL {b}
- NS / RL / PL | 25 | ~250 mL {b}
- 5% albumin | 80 | ~700–1000 {b bg=purple}
- 20% albumin (100 mL) | 100 | ~400–450 {b bg=purple}
:::

Plasma expansion is **context-sensitive**: retention is higher in hypovolaemia / low capillary pressure and lower when glycocalyx is damaged (sepsis). Real-world crystalloid:colloid ratio ≈ **1.4 : 1** (SAFE), not 3–4 : 1.
{: .small}
:::
:::

::: grid g2 {style="margin-top:12px"}
::: card teal
#### Revised Starling & the glycocalyx

- Endothelial glycocalyx layer (EGL) is the true semipermeable barrier; oncotic gradient is across EGL, not the whole interstitium.
- **"No-absorption rule"** (Levick & Michel; Woodcock 2012): at steady state there is no reabsorption at the venous end. Filtered fluid returns via **lymphatics**.
- Infusing colloid at *low* capillary pressure gives little advantage over crystalloid; at *normal/high* pressure colloid retains better.
- Glycocalyx damaged by: sepsis, hypervolaemia (ANP release), hyperglycaemia, surgery, trauma, ischaemia–reperfusion.
:::

::: card teal
#### Stewart approach — why saline acidifies

- **SID** = (Na + K + Ca + Mg) − (Cl + lactate) ≈ **40–42** in plasma.
- NS SID = **0** → dilutes plasma SID → **hyperchloraemic (non-AG) metabolic acidosis**.
- A fluid with SID ≈ **24 mEq/L** (= plasma HCO₃⁻) causes no change in pH (Morgan). SID >24 → alkalinising; <24 → acidifying.
- Hyperchloraemia → macula densa Cl⁻ sensing → **tubuloglomerular feedback** → afferent vasoconstriction ↓GFR, ↓renal cortical perfusion (Chowdhury 2012 MRI study).
:::
:::

> [!mnemo] **Mnemonic — NICE "5 Rs":** **R**esuscitation · **R**outine maintenance · **R**eplacement · **R**edistribution · **R**eassessment.

## Master composition table {#table toc="Composition"}

Values in mmol/L unless stated. Osm = calculated osmolarity (mOsm/L); "Measured" = in-vivo osmolality (mOsm/kg) — explains why RL is hypotonic. Brand values vary slightly; swipe table sideways on phone →
{: .small}

| Fluid | Na | K | Cl | Ca | Mg | Buffer | Glucose g/L | Osm (calc) | Measured | pH | SID\* |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Plasma | 140 | 4–5 | 100 | 2.2–2.6 | 0.8–1 | HCO₃ 24 | ~1 | 290 | 285–295 | 7.4 | ~42 | {.plasma}
| == Saline-based crystalloids |
| 0.9% NaCl (NS) | 154 | 0 | 154 | 0 | 0 | — | 0 | 308 | ~286 | 5.5 (4.5–7) | 0 |
| 0.45% NaCl (½NS) | 77 | 0 | 77 | 0 | 0 | — | 0 | 154 | ~143 | 5.5 | 0 |
| 0.18% NaCl + 4% dex | 31 | 0 | 31 | 0 | 0 | — | 40 | 284 | — | 4.5 | 0 |
| == Balanced crystalloids |
| Ringer's Lactate (USP) | 130 | 4 | 109 | 1.4 | 0 | Lactate 28 | 0 | 273 | ~254 | 6.5 | ~28 |
| Hartmann's | 131 | 5 | 111 | 2 | 0 | Lactate 29 | 0 | 278 | ~255 | 6.5 | ~29 |
| Plasma-Lyte 148 / A | 140 | 5 | 98 | 0 | 1.5 | Acetate 27 + Gluconate 23 | 0 | 294 | ~271 | 7.4 (A) | ~50 |
| Sterofundin ISO | 145 | 4 | 127 | 2.5 | 1 | Acetate 24 + Malate 5 | 0 | 309 | — | 5.1–5.9 | ~29 |
| == Dextrose-containing |
| 5% Dextrose (D5W) | 0 | 0 | 0 | 0 | 0 | — | 50 | 252–278 | — | 4.0 (3.5–6.5) | — |
| 10% Dextrose | 0 | 0 | 0 | 0 | 0 | — | 100 | 505–555 | — | 4.0 | — |
| DNS (D5 + 0.9% NaCl) | 154 | 0 | 154 | 0 | 0 | — | 50 | ~560 | — | 4.0 | 0 |
| D5 + 0.45% NaCl | 77 | 0 | 77 | 0 | 0 | — | 50 | ~406 | — | 4.0 | 0 |
| == Hypertonic |
| 3% NaCl | 513 | 0 | 513 | 0 | 0 | — | 0 | 1026 | — | 5.0 | 0 |
| 7.5% NaCl | 1283 | 0 | 1283 | 0 | 0 | — | 0 | 2566 | — | 5.0 | 0 |
| 23.4% NaCl | 4004 | 0 | 4004 | 0 | 0 | — | 0 | 8008 | — | 5.0 | 0 |
| 8.4% NaHCO₃ | 1000 | 0 | 0 | 0 | 0 | HCO₃ 1000 | 0 | 2000 | — | 8.0 | 1000 |
| 20% Mannitol | 0 | 0 | 0 | 0 | 0 | — | — | 1098 | — | 4.5–7 | — |
| == Colloids |
| Albumin 4–5% | 130–160 | <2 | ~128 | 0 | 0 | Octanoate (stabiliser) | 0 | ~260–300 | 4%: ~260 | 6.4–7.4 | — |
| Albumin 20–25% | 50–160† | <2 | var. | 0 | 0 | Octanoate | 0 | ~300 | — | 6.4–7.4 | — |
| HES 6% 130/0.4 (Voluven) | 154 | 0 | 154 | 0 | 0 | — | 0 | 308 | — | 4–5.5 | 0 |
| Succinylated gelatin 4% (Gelofusine) | 154 | 0 | 120 | 0 | 0 | — | 0 | 274 | — | 7.4 | 34 |
| Urea-linked gelatin 3.5% (Haemaccel) | 145 | 5.1 | 145 | 6.25 | 0 | — | 0 | ~301 | — | 7.3 | — |
{: thead noclass}

\*SID = effective strong ion difference after metabolisable anions (lactate, acetate, gluconate) are metabolised. †"Salt-poor" albumin — Na content brand-dependent.
{: .small}

### Indian maintenance / replacement fluids (Isolyte series)

Frequently asked in Indian exams. Values in mEq/L, approximate — always check the label of the brand on your shelf.
{: .small}

| Fluid | Na | K | Cl | Other | Dextrose | Use |
| --- | --- | --- | --- | --- | --- | --- |
| Isolyte-P (paediatric) | 25 | 20 | 22 | Mg 3, acetate 23, HPO₄ 3 | 5% | Paediatric maintenance (hypotonic — risk of hyponatraemia) |
| Isolyte-M (maintenance) | 40 | 35 | 40 | Acetate 20, HPO₄ 15 | 5% | Adult maintenance; high K — avoid in renal failure/hyperK |
| Isolyte-G (gastric) | 63 | 17 | 150 | NH₄⁺ 70 | 5% | Gastric loss / vomiting with metabolic alkalosis. **C/I liver failure** (NH₄⁺) |
| Isolyte-E (extracellular) | 140 | 10 | 103 | Ca 5, Mg 3, acetate 47, citrate 8 | 5% | ECF replacement; acetate → alkalinising |
{: thead noclass}

> [!pearl] **Exam pearl:** "Iso-osmolar but physiologically hypotonic" — D5W, DNS, D5½NS and 0.18% NaCl/4% dex all look iso/hypertonic in the bag, but once glucose is metabolised they deliver **free water** → hospital-acquired hyponatraemia (esp. children, post-op, SIADH states).

::: grid g3
::: card blue
#### Free-water content

- D5W: 100%
- 0.18% NaCl/4% dex: ~80%
- ½NS / D5½NS: 50%
- RL: ~10–15% (hypotonic)
- NS, PL: ~0%
:::

::: card blue
#### Calories

- Dextrose monohydrate = **3.4 kcal/g**
- D5 = 170 kcal/L · D10 = 340 · D25 = 850 · D50 = 1700
- Glucose ≥ 50–100 g/day prevents starvation ketosis
:::

::: card blue
#### Peripheral line limit

- Osmolarity > **900 mOsm/L** → central line (ASPEN; some use 800–850)
- D10 ok peripherally; D25/D50 bolus only, flush well
- 3% NaCl acceptable peripherally; 23.4% central only
:::
:::

## Crystalloids — fluid cards {#cryst toc="Crystalloids"}

::: grid g2
::: card blue
#### 0.9% Sodium Chloride ("Normal" saline)

::: kv
- Na 154
- Cl 154
- 308 mOsm/L
- pH 5.5
- SID 0
:::

::: div lbl ind
Indications
:::

- Hypochloraemic metabolic alkalosis (vomiting, NG losses)
- **TBI / raised ICP** — preferred over hypotonic RL/PL (BaSICS TBI subgroup)
- Hypovolaemic hyponatraemia; cerebral salt wasting
- Co-administration with blood products (no Ca)
- Diluent for most drugs

::: div lbl ci
Contraindications / cautions
:::

- Large-volume resuscitation → hyperchloraemic acidosis, AKI signal (SMART)
- Hypernatraemia, hyperchloraemia, CHF
- SIADH: worsens Na if urine (Na+K) > 154

> [!warn] **Not "normal":** Na and Cl both supraphysiological; Cl is 50% above plasma.
{: style="margin:8px 0 0"}
:::

::: card blue
#### Ringer's Lactate / Hartmann's

::: kv
- Na 130
- K 4
- Cl 109
- Ca 1.4
- Lactate 28
- 273 (meas. ~254)
:::

::: div lbl ind
Indications
:::

- Resuscitation in sepsis, trauma, burns (Parkland), surgery
- Acute pancreatitis (preferred, WATERFALL used LR)
- Cholera / diarrhoeal dehydration (WHO Plan C)
- Dengue shock

::: div lbl ci
Contraindications / cautions
:::

- **Hypotonic** → avoid in TBI, cerebral oedema
- Same line as **citrated blood** (Ca → clotting; traditional teaching)
- **Ceftriaxone** in neonates (Ca-ceftriaxone precipitate)
- Severe liver failure (lactate clearance ↓, may falsely ↑ lactate); lactic acidosis with impaired metabolism
- Metabolic alkalosis

> [!pearl] **Myth-buster:** RL is *safe in hyperkalaemia* — K 4 is below plasma; NS worsens K via acidosis-induced shift (O'Malley 2005, renal transplant). Lactate is ~50% D-, 50% L-isomer (racemic); converted to HCO₃⁻ in liver (≈ 1:1).
{: style="margin:8px 0 0"}
:::

::: card blue
#### Plasma-Lyte 148 / Plasma-Lyte A · Sterofundin ISO

::: kv
- Na 140
- K 5
- Cl 98
- Mg 1.5
- Acetate 27
- Gluconate 23
- 294
:::

::: div lbl ind
Indications
:::

- Large-volume resuscitation, sepsis, DKA (faster resolution vs NS)
- Cardiopulmonary bypass prime, perioperative
- Compatible with blood (no Ca) — can run in same line
- Paediatric isotonic maintenance base (PIMS trial, with 5% dex)

::: div lbl ci
Contraindications / cautions
:::

- Hypotonic in vivo (~271) → caution TBI (BaSICS: ↑ mortality in TBI subgroup)
- Metabolic alkalosis; hyperkalaemia (relative); hypermagnesaemia
- Acetate: vasodilation / myocardial depression at very high loads (dialysate data)
- Gluconate: false-positive **galactomannan** reported with older formulations
- Cost; not universally available in India

Sterofundin ISO (B. Braun): Na 145, K 4, Ca 2.5, Mg 1, Cl 127, acetate 24, malate 5 — contains Ca, more isotonic (309).
{: .small}
:::

::: card blue
#### 0.45% NaCl (Half-normal saline)

::: kv
- Na 77
- Cl 77
- 154 mOsm/L
- 50% free water
:::

::: div lbl ind
Indications
:::

- Hypernatraemia with volume depletion (after initial resuscitation)
- DKA after initial resus if corrected Na normal/high
- HHS when Na rising after initial NS

::: div lbl ci
Contraindications / cautions
:::

- Hypotonic — **never for resuscitation**
- Hyponatraemia, raised ICP, post-op / SIADH-prone
- Hypotonic <154 can cause haemolysis if given rapidly in large amounts (in pure form <0.45% avoided)
:::

::: card blue
#### 5% Dextrose (D5W) / 10% Dextrose

::: kv
- 50 g/L
- 170 kcal/L
- ~252–278 mOsm/L
- pH 4
:::

::: div lbl ind
Indications
:::

- Free-water deficit: hypernatraemia
- Hypoglycaemia prevention (insulin infusion, hyperK therapy, DKA when glucose <250 mg/dL)
- Drug diluent (amiodarone, nitroglycerin, amphotericin B — **dextrose only**)
- D10: neonatal / paediatric glucose, hyperK cocktail, liver failure

::: div lbl ci
Contraindications / cautions
:::

- Resuscitation (only ~8% stays intravascular)
- Raised ICP, acute stroke, TBI (free water + hyperglycaemia)
- Hyponatraemia; Wernicke's — give **thiamine before glucose** in alcoholics/malnourished
- Refeeding risk; hyperglycaemia
- Not with blood (haemolysis/clumping)
:::

::: card blue
#### DNS (D5 + 0.9% NaCl) · D5 ½NS · 0.18% NaCl / 4% dextrose

::: kv
- DNS ~560
- D5½NS ~406
- 0.18/4% = 284
:::

::: div lbl ind
Indications
:::

- DNS: maintenance with Na + calories; DKA once glucose <250 mg/dL with ongoing need for Na
- D5½NS: DKA/HHS after initial phase; post-op maintenance (+ KCl)
- 0.18%/4%: adult routine maintenance (NICE) — **not** in children

::: div lbl ci
Contraindications / cautions
:::

- All become hypotonic after glucose use → hyponatraemia
- 0.18%/4%: contraindicated in children <16 y (UK NPSA 2007 alert after deaths from hyponatraemic encephalopathy)
- Hyperglycaemia, raised ICP
:::
:::

> [!info] **Balanced vs saline — exam summary:** Balanced crystalloids are **preferred** (SSC 2021: weak recommendation) given SMART + Hammond meta-analysis (89.5% probability of mortality benefit). **Exception = TBI** → use 0.9% NaCl.

## Colloids — fluid cards {#colloid toc="Colloids"}

::: grid g2
::: card purple
#### Human Albumin 4–5% (iso-oncotic)

::: div sub
66.5 kDa · t½ ~19 days (intravascular t½ ~16 h in health, shorter in sepsis) · ~60% interstitial pool · COP ~20 mmHg
:::

::: div lbl ind
Indications
:::

- Sepsis needing large volumes of crystalloid (SSC 2021, weak)
- Plasmapheresis replacement fluid
- Cardiac surgery priming (practice-dependent)

::: div lbl ci
Contraindications / cautions
:::

- **TBI** — 4% albumin ↑ mortality (SAFE-TBI) → hypotonic (~260) ↑ICP
- Heart failure / volume overload; severe anaemia (dilution)
- Allergy (rare); cost; blood product consent
:::

::: card purple
#### Human Albumin 20–25% (hyperoncotic, "salt-poor")

::: div sub
100 mL 20% ≈ 4–5× plasma expansion (pulls ISF) · 20 g in 100 mL
:::

::: div lbl ind
Indications (cirrhosis = most evidence)
:::

- **SBP**: 1.5 g/kg day 1 + 1 g/kg day 3 (Sort 1999)
- **LVP >5 L**: 6–8 g per litre removed (prevents post-paracentesis circulatory dysfunction)
- **HRS-AKI**: 1 g/kg (max 100 g) × 2 days for volume challenge; then 20–40 g/day with terlipressin
- Long-term in uncomplicated ascites (ANSWER) — not universal practice
- Hypoalbuminaemic ARDS with furosemide (Martin 2005, oxygenation)
- Septic shock (ALBIOS post-hoc), ovarian hyperstimulation, burns rescue

::: div lbl ci
Contraindications / cautions
:::

- Fluid overload, pulmonary oedema (ATTIRE ↑ pulmonary oedema)
- Severe anaemia, CHF; no role in nutrition-driven hypoalbuminaemia
:::

::: card purple
#### Hydroxyethyl starch (HES)

::: div sub
Classified by concentration / MW (kDa) / molar substitution / C2:C6 ratio, e.g. 6% HES 130/0.4 (Voluven, tetrastarch)
:::

::: div lbl
Harms
:::

- **AKI & RRT** (6S, CHEST, VISEP) — osmotic nephrosis
- ↑ mortality in sepsis (6S)
- Coagulopathy: ↓ vWF, factor VIII, platelet function
- Tissue deposition → **pruritus** (skin, reticuloendothelial)
- Anaphylactoid reactions (low)

::: div lbl ci
Contraindications
:::

- Sepsis, critically ill, burns, renal impairment/RRT, coagulopathy, severe liver disease, ICH
- EMA: restricted 2013 → suspension recommended 2018 → **withdrawal 2022**. SSC 2021: **strong recommendation against**

> [!mnemo] **"HES Hurts the 3 K's":** Kidney (RRT), Klotting (coagulopathy), Krazy itch (pruritus).
{: style="margin:8px 0 0"}
:::

::: card purple
#### Gelatins

::: div sub
Bovine collagen derived · MW ~30–35 kDa · volume effect ~70–80%, lasts 2–3 h
:::

- **Succinylated** (Gelofusine 4%): Na 154, Cl 120
- **Urea-linked** (Haemaccel 3.5%): high Ca (6.25) & K 5.1 → **don't mix with citrated blood**

::: div lbl ci
Cautions
:::

- **Highest anaphylaxis** rate of synthetic colloids except dextran (~0.35%)
- Possible AKI and bleeding signal (meta-analyses); prion/bovine concerns
- SSC 2021: weak recommendation **against** gelatin
:::

::: card purple
#### Dextrans (Dextran 40 / Dextran 70)

::: div sub
Bacterial (Leuconostoc) polysaccharide; Dextran 40 = LMW, improves microcirculation
:::

::: div lbl use
Uses
:::

- Microvascular / free-flap surgery (anti-sludging), DVT prophylaxis historically

::: div lbl ci
Problems
:::

- Most anaphylactoid of colloids — Dextran 1 hapten (Promit) pre-dose
- **Interferes with cross-matching** (rouleaux) — draw sample first
- Platelet dysfunction, ↓ vWF/VIII; AKI (Dextran 40 — osmotic nephrosis/tubular obstruction)
- False ↑ blood glucose with some assays
- Max ~1.5 g/kg/day
:::

::: card purple
#### Colloid comparison — anaphylaxis & coagulopathy

| Property | Rank (high → low) |
| --- | --- |
| Anaphylactoid | Dextran > Gelatin > HES > Albumin |
| Coagulopathy | Dextran > HES > Gelatin > Albumin |
| Volume effect duration | HES ≈ Albumin > Dextran 70 > Gelatin |
| AKI signal | HES > Dextran > Gelatin > Albumin |
{: bare style="min-width:0"}

Osmotic nephrosis is caused by: HES, dextran, mannitol, sucrose-containing IVIG, contrast.
{: .small}
:::
:::

## Specialty / concentrated fluids {#special toc="Specialty"}

::: grid g2
::: card orange
#### 3% Hypertonic saline

::: kv
- Na 513
- 1026 mOsm/L
- Peripheral OK
:::

::: div lbl ind
Indications
:::

- **Severe symptomatic hyponatraemia**: 150 mL over 20 min (EU 2014) or 100 mL over 10 min (US 2013) — repeat up to ×3 till Na ↑ 4–6 mmol/L or symptoms resolve
- Raised ICP: 250 mL bolus (or 2–5 mL/kg); continuous 0.5–1 mL/kg/h to Na 145–155
- Moderate symptoms: 1 mL/kg/h (≈ +1 mmol/L/h)

::: div lbl ci
Cautions
:::

- Overcorrection → **ODS**: limit ≤ 10 mmol/L/24 h (≤ 8 if high risk: Na ≤ 105, alcoholism, malnutrition, hypoK, liver disease)
- Volume overload, CHF, hyperchloraemia
- 1 mL/kg 3% raises Na ~1 mmol/L (rule of thumb)
:::

::: card orange
#### 23.4% / 7.5% NaCl

::: kv
- 23.4% = 4 mmol/mL
- 8008 mOsm/L
- Central only
:::

- 23.4%: **30 mL over 10–20 min via central line** for ICP crisis / transtentorial herniation (≈ 120 mmol Na)
- 7.5%: prehospital TBI / haemorrhagic shock studies (ROC 2010 — no benefit, stopped)
- Risks: hypotension with rapid push, phlebitis, ODS if hyponatraemic, rebound ICP
:::

::: card orange
#### Mannitol 20% / 10%

::: kv
- 20% = 1098 mOsm/L
- 100 g/500 mL
- 0.25–1 g/kg
:::

::: div lbl ind
Indications
:::

- Raised ICP (onset 15–30 min; immediate effect = ↓ blood viscosity → reflex vasoconstriction)
- Acute angle-closure glaucoma; historical: rhabdo, TURP

::: div lbl ci
Contraindications
:::

- Anuria / established AKI, CHF, pulmonary oedema, hypovolaemia, hypotension
- Serum osm >320 or **osmolar gap >20** (accumulation → AKI)
- Rebound ICP (crosses disrupted BBB); crystallises in cold — **use in-line filter**

> [!pearl] **HTS vs Mannitol:** Equivalent ICP reduction; HTS preferred in hypovolaemia/hypotension (volume expander), mannitol causes osmotic diuresis → hypovolaemia.
{: style="margin:8px 0 0"}
:::

::: card orange
#### Sodium bicarbonate

| Strength | HCO₃ | Osm |
| --- | --- | --- |
| 8.4% | 1 mmol/mL | 2000 |
| 7.5% (common in India) | 0.9 mmol/mL | ~1786 |
| 4.2% (neonates) | 0.5 mmol/mL | 1000 |
| 1.26% / 1.4% (isotonic) | 150 / 167 mmol/L | 300 / 333 |
{: bare style="min-width:0"}

::: div lbl ind
Indications
:::

- Severe acidaemia (pH ≤ 7.2) with **AKI** (BICAR-ICU)
- TCA / Na-channel blocker toxicity (QRS >100 ms): 1–2 mmol/kg
- Hyperkalaemia with acidosis (adjunct); salicylate toxicity (urinary alkalinisation)
- NAGMA with HCO₃ loss (diarrhoea, RTA)

::: div lbl ci
Cautions
:::

- Hypernatraemia, volume overload, hypokalaemia, ↓ ionised Ca, CO₂ generation (needs ventilation → intracellular acidosis), extravasation necrosis
- Not for lactic acidosis/DKA routinely; HCO₃ deficit = 0.5 × wt × (24 − HCO₃)
:::

::: card orange
#### Potassium chloride

::: kv
- 15% KCl = 2 mmol/mL
- 10 mL amp = 20 mmol
:::

- Peripheral: ≤ **10 mmol/h**, concentration ≤ 40 mmol/L (up to 60 tolerated)
- Central with ECG monitor: 20 mmol/h (up to 40 in life-threatening hypoK)
- Never IV push; always diluted, mix well (layering in bag)
- ~10 mmol KCl raises serum K ≈ 0.1 mmol/L (normal kidneys)
- Correct Mg first if refractory hypokalaemia
:::

::: card orange
#### Calcium salts

| 10 mL of 10% | Elemental Ca | mmol |
| --- | --- | --- |
| Ca gluconate | 93 mg | 2.2 |
| Ca chloride | 273 mg | 6.8 |
{: bare style="min-width:0"}

- CaCl₂ = **3× gluconate**; central line preferred (vesicant)
- Hyperkalaemia: 30 mL Ca gluconate 10% (UK) / 10 mL CaCl₂; repeat if ECG persists
- Massive transfusion: keep iCa > 1.1 mmol/L
- Don't mix with NaHCO₃ (precipitate) or ceftriaxone; caution digoxin toxicity
:::

::: card orange
#### Magnesium sulphate

::: kv
- 50%: 1 g/2 mL
- 1 g = 4 mmol = 8 mEq
:::

- Torsades: 2 g IV over 1–2 min (pulseless) / 10–15 min
- Eclampsia (Zuspan/Pritchard): 4 g IV load ± 10 g IM; maintenance 1 g/h; therapeutic 4–7 mEq/L
- Acute severe asthma: 2 g over 20 min
- Toxicity: loss of patellar reflex (7–10 mEq/L) → resp depression → cardiac arrest; antidote Ca gluconate 10 mL 10%
:::

::: card orange
#### Hypertonic dextrose & phosphate

- **D25** (250 g/L, ~1260–1390 mOsm) and **D50** (500 g/L, ~2525 mOsm): hypoglycaemia — 25 g (50 mL D50 or 100 mL D25)
- Paediatric: D10 2–5 mL/kg (avoid D50 in children)
- Hyperkalaemia: 10 U regular insulin + 25 g dextrose; monitor glucose 4–6 h
- **Phosphate**: K-phos (K 4.4 mmol + PO₄ 3 mmol/mL) or Na glycerophosphate (Glycophos: 1 mmol PO₄ + 2 mmol Na/mL); 0.08–0.16 mmol/kg over 6 h; watch Ca
:::
:::

## Landmark trials {#trials toc="Trials"}

Tag = effect on primary outcome. Numbers are primary outcome intervention vs control.
{: .small}

### A. Balanced crystalloids vs saline

::: grid g2
::: trial
tag neutral: Neutral
t: SPLIT
meta: Young · JAMA 2015 · 2,278 ICU (NZ), mostly post-op
row: Plasma-Lyte 148 vs 0.9% NaCl (median ~2 L)
row: AKI 9.6% vs 9.2% — no difference in AKI, RRT, mortality
take: Low-volume, low-risk population; pilot for PLUS.
:::

::: trial
tag benefit: Benefit
t: SMART
meta: Semler · NEJM 2018 · 15,802 ICU adults (Vanderbilt), cluster-crossover
row: Balanced (LR / PL) vs 0.9% NaCl
row: MAKE30: **14.3% vs 15.4%** (OR 0.90). Sepsis subgroup 30-d mortality 25.2% vs 29.4%
take: First large trial favouring balanced fluids; NNT ~94.
:::

::: trial
tag mixed: Mixed
t: SALT-ED
meta: Self · NEJM 2018 · 13,347 non-critically ill ED patients
row: Balanced vs saline
row: Hospital-free days: no difference (primary). MAKE30 4.7% vs 5.6% (secondary, favours balanced)
take: Companion to SMART in non-ICU patients.
:::

::: trial
tag neutral: Neutral
t: BaSICS
meta: Zampieri · JAMA 2021 · 11,052 ICU (Brazil), 2×2 factorial
row: Plasma-Lyte vs saline; slow (333 mL/h) vs fast (999 mL/h) bolus
row: 90-d mortality 26.4% vs 27.2% (NS). Infusion speed: no difference
take: **TBI subgroup: harm with Plasma-Lyte** → use saline in TBI.
:::

::: trial
tag neutral: Neutral
t: PLUS
meta: Finfer · NEJM 2022 · 5,037 ICU (ANZ)
row: Plasma-Lyte 148 vs 0.9% NaCl
row: 90-d mortality 21.8% vs 22.0%; no difference AKI / RRT
take: Double-blind; saline not shown harmful.
:::

::: trial
tag mixed: Probable benefit
t: Hammond meta-analysis
meta: NEJM Evidence 2022 · 13 RCTs · 35,884 patients
row: Balanced vs saline: RR 0.96 (0.91–1.01)
row: Bayesian: **89.5% probability** balanced fluids reduce mortality
take: Basis for "balanced preferred, saline in TBI".
:::

::: trial
tag benefit: Benefit
t: Self — DKA secondary analysis
meta: JAMA Netw Open 2020 · 172 DKA (SMART + SALT-ED)
row: Balanced vs saline
row: DKA resolution faster: median 13.0 h vs 16.9 h
take: ADA 2024 consensus allows balanced crystalloids in DKA.
:::

::: trial
tag benefit: Benefit
t: PIMS (paediatric maintenance)
meta: McNab · Lancet 2015 · 690 hospitalised children
row: Isotonic (PL148 + 5% dex) vs hypotonic (0.45% NaCl + 5% dex)
row: Hyponatraemia **4% vs 11%**
take: AAP 2018: isotonic maintenance for children 28 d–18 y.
:::
:::

### B. Albumin & colloids vs crystalloid

::: grid g2
::: trial
tag neutral: Neutral
t: SAFE
meta: Finfer · NEJM 2004 · 6,997 ICU (ANZ)
row: 4% albumin vs 0.9% NaCl
row: 28-d mortality 20.9% vs 21.1% (RR 0.99). Fluid ratio albumin:saline ≈ **1 : 1.4**
take: Albumin safe overall; sepsis subgroup trend benefit (RR 0.87); TBI trend harm.
:::

::: trial
tag harm: Harm
t: SAFE-TBI
meta: NEJM 2007 · 460 TBI patients (post hoc of SAFE)
row: 4% albumin vs saline
row: 24-month mortality **33.2% vs 20.4%**; GCS 3–8: 41.8% vs 22.2%
take: Mechanism: hypotonic albumin (~260 mOsm) → ↑ ICP (Cooper 2013).
:::

::: trial
tag neutral: Neutral
t: ALBIOS
meta: Caironi · NEJM 2014 · 1,818 severe sepsis (Italy)
row: 20% albumin to target ≥ 30 g/L + crystalloid vs crystalloid
row: 90-d mortality 41.1% vs 43.6% (NS). ↑ MAP, ↓ net fluid balance
take: Post hoc septic shock: 43.6% vs 49.9% (hypothesis-generating).
:::

::: trial
tag mixed: Mixed
t: CRISTAL
meta: Annane · JAMA 2013 · 2,857 hypovolaemic shock
row: Any colloid vs any crystalloid
row: 28-d mortality 25.4% vs 27.0% (NS); 90-d 30.7% vs 34.2% (secondary, favours colloid)
take: Open-label, mixed colloids incl. HES.
:::

::: trial
tag harm: Harm
t: VISEP
meta: Brunkhorst · NEJM 2008 · 537 severe sepsis
row: 10% HES 200/0.5 vs modified Ringer's (+ intensive insulin arm)
row: AKI 34.9% vs 22.8%; RRT 31.0% vs 18.8%; trend ↑ mortality at high doses
take: Insulin arm stopped early — hypoglycaemia.
:::

::: trial
tag harm: Harm
t: 6S
meta: Perner · NEJM 2012 · 804 severe sepsis (Scandinavia)
row: 6% HES 130/0.42 vs Ringer's acetate
row: 90-d death **51% vs 43%** (RR 1.17); RRT 22% vs 16%
take: Even "modern" tetrastarch kills in sepsis.
:::

::: trial
tag harm: Harm (RRT)
t: CHEST
meta: Myburgh · NEJM 2012 · 7,000 ICU (ANZ)
row: 6% HES 130/0.4 vs 0.9% NaCl
row: 90-d mortality 18.0% vs 17.0% (NS); RRT **7.0% vs 5.8%**; more pruritus
take: Together with 6S → EMA withdrawal of HES.
:::

::: trial
tag harm: Harm
t: FEAST
meta: Maitland · NEJM 2011 · 3,141 African children, febrile illness + impaired perfusion
row: Bolus 20–40 mL/kg albumin or saline vs no bolus
row: 48-h mortality **10.6% / 10.5% vs 7.3%**
take: Boluses harmful in resource-limited settings without ICU (excluded severe hypotension, gastroenteritis, malnutrition).
:::
:::

### C. Fluid volume & resuscitation strategy

::: grid g2
::: trial
tag benefit: Benefit (VFD)
t: FACTT
meta: ARDSNet · NEJM 2006 · 1,000 ALI/ARDS
row: Conservative vs liberal fluid (CVP / PAOP-guided, after shock resolved)
row: 60-d mortality 25.5% vs 28.4% (NS); ventilator-free days **14.6 vs 12.1**; no ↑ RRT
take: "FACTT-lite" protocol widely used for ARDS de-resuscitation.
:::

::: trial
tag neutral: Neutral
t: CLASSIC
meta: Meyhoff · NEJM 2022 · 1,554 septic shock (ICU)
row: Restrictive vs standard IV fluid after initial resuscitation
row: 90-d mortality 42.3% vs 42.1%
take: Restriction safe but not superior; ~1.8 L less fluid.
:::

::: trial
tag neutral: Neutral
t: CLOVERS
meta: NHLBI PETAL · NEJM 2023 · 1,563 sepsis-induced hypotension
row: Restrictive (early vasopressors) vs liberal fluids (after 1–3 L)
row: 90-d death before discharge 14.0% vs 14.9% — stopped for futility
take: Early vasopressor strategy is an acceptable option.
:::

::: trial
tag harm: Harm (restrictive)
t: RELIEF
meta: Myles · NEJM 2018 · 3,000 major abdominal surgery
row: Restrictive (zero-balance) vs modestly liberal
row: Disability-free survival 81.9% vs 82.3%; AKI **8.6% vs 5.0%**, SSI ↑ in restrictive
take: Avoid overly restrictive intra-op regimens; aim modestly liberal (+1–2 L).
:::

::: trial
tag harm: Harm (aggressive)
t: WATERFALL
meta: de-Madaria · NEJM 2022 · 249 acute pancreatitis (stopped early)
row: Aggressive LR (20 mL/kg + 3 mL/kg/h) vs moderate (10 mL/kg if hypovolaemic + 1.5 mL/kg/h)
row: Fluid overload **20.5% vs 6.3%**; no ↓ in severe pancreatitis (22.1% vs 17.3%)
take: Moderate, goal-directed LR in pancreatitis.
:::

::: trial
tag mixed: Trend benefit
t: ANDROMEDA-SHOCK
meta: Hernández · JAMA 2019 · 424 septic shock
row: CRT-targeted vs lactate-targeted resuscitation
row: 28-d mortality 34.9% vs 43.4% (p = 0.06); less organ dysfunction at 72 h, less fluid
take: SSC 2021: CRT as adjunct to guide resuscitation.
:::

::: trial
tag neutral: Neutral
t: ProCESS / ARISE / ProMISe
meta: 2014–15 · PRISM meta-analysis NEJM 2017 (3,723 pts)
row: EGDT (Rivers 2001: CVP 8–12, MAP ≥65, ScvO₂ ≥70%) vs usual care
row: No mortality benefit; EGDT ↑ ICU use & cost
take: End of protocolised CVP/ScvO₂ targets.
:::

::: trial
tag mixed: Mixed
t: PROPPR (trauma)
meta: Holcomb · JAMA 2015 · 680 major trauma
row: Plasma:platelets:RBC 1:1:1 vs 1:1:2
row: 24-h (12.7 vs 17.0%) & 30-d mortality NS; death by exsanguination at 24 h **9.2% vs 14.6%**
take: Damage-control resuscitation: minimise crystalloid in haemorrhage.
:::
:::

### D. Albumin in cirrhosis

::: grid g2
::: trial
tag benefit: Benefit
t: Sort et al.
meta: NEJM 1999 · 126 cirrhosis with SBP
row: Cefotaxime + albumin (1.5 g/kg d1, 1 g/kg d3) vs cefotaxime
row: Renal impairment **10% vs 33%**; in-hospital mortality **10% vs 29%**
take: Highest benefit if bilirubin >4 mg/dL or creatinine >1 mg/dL.
:::

::: trial
tag benefit: Benefit
t: ANSWER
meta: Caraceni · Lancet 2018 · 440 uncomplicated ascites (Italy)
row: Long-term albumin 40 g twice weekly × 2 wk, then 40 g weekly vs SMT
row: 18-month survival ↑ (HR 0.62); fewer complications
take: Open-label; contrasts with MACHT (no benefit, lower dose).
:::

::: trial
tag neutral: Neutral / harm
t: ATTIRE
meta: China · NEJM 2021 · 777 hospitalised decompensated cirrhosis (UK)
row: Daily 20% albumin to target ≥ 35 g/L vs standard care
row: Composite (infection, renal dysfunction, death) 29.7% vs 30.2%; more pulmonary oedema
take: Don't "chase" serum albumin numbers.
:::

::: trial
tag benefit: Benefit (HRS reversal)
t: CONFIRM
meta: Wong · NEJM 2021 · 300 HRS type 1 (HRS-AKI)
row: Terlipressin + albumin vs placebo + albumin
row: Verified HRS reversal **32% vs 17%**; more respiratory failure
take: Avoid terlipressin if SpO₂ <90% or volume overload.
:::
:::

### E. Bicarbonate, hypertonic saline, contrast

::: grid g2
::: trial
tag mixed: Subgroup benefit
t: BICAR-ICU
meta: Jaber · Lancet 2018 · 389 severe metabolic acidaemia (pH ≤ 7.20)
row: 4.2% NaHCO₃ to pH ≥ 7.30 vs none
row: Primary composite NS overall; **AKIN 2–3 subgroup: ↓ 28-d mortality & ↓ RRT**
take: Consider bicarb in severe acidaemia with moderate–severe AKI.
:::

::: trial
tag neutral: Neutral
t: SALSA
meta: Baek · JAMA Intern Med 2021 · 178 symptomatic hyponatraemia
row: Rapid intermittent bolus (RIB) vs slow continuous infusion of 3% NaCl
row: Overcorrection 17.2% vs 24.2% (NS); RIB needed less re-lowering therapy (41.4% vs 57.1%)
take: Bolus approach is safe and effective.
:::

::: trial
tag neutral: Neutral
t: COBI
meta: Roquilly · JAMA 2021 · 370 moderate–severe TBI
row: Continuous 20% saline (target Na 145–155) ≥ 48 h vs standard care
row: 6-month GOS-E: no difference
take: No role for prophylactic continuous hyperosmolar therapy.
:::

::: trial
tag neutral: Neutral
t: PRESERVE
meta: Weisbord · NEJM 2018 · 5,177 high-risk angiography
row: IV bicarbonate vs saline; NAC vs placebo (2×2)
row: No difference in death, dialysis, persistent renal impairment
take: Isotonic saline hydration is enough; NAC/bicarb not needed. (AMACING 2017: no prophylaxis non-inferior in moderate risk.)
:::
:::

> [!warn] **Trial trap:** SAFE used **4%** albumin (hypotonic) — the TBI harm is attributed to **hypotonicity**, not albumin per se. ALBIOS used **20%** albumin.

## Fluid stewardship & responsiveness {#steward toc="Stewardship"}

::: grid g2
::: card teal
#### ROSE model (Malbrain)

| Phase | Timing | Goal |
| --- | --- | --- |
| **R**escue / Resuscitation | Minutes | Save life — boluses, positive balance |
| **O**ptimisation | Hours | Organ rescue — titrate to responsiveness |
| **S**tabilisation | Days | Organ support — zero/neutral balance |
| **E**vacuation (de-resuscitation) | Days–weeks | Organ recovery — negative balance (diuretics / UF) |
{: bare style="min-width:0"}
:::

::: card teal
#### The 4 D's of fluid therapy

- **Drug** — choose the right fluid (balanced vs saline vs albumin)
- **Dose** — volume/rate; fluid challenge 250–500 mL in 10–15 min (4 mL/kg)
- **Duration** — stop when no longer responsive or need resolves
- **De-escalation** — stop/withdraw when not needed

Also: **4 Questions** — When to start? When to stop? When to start removing? When to stop removing?
{: .small}
:::

::: card teal
#### Fluid responsiveness — thresholds

| Test | Positive | Limitation |
| --- | --- | --- |
| Passive leg raise (PLR) | ↑ CO / VTI ≥ **10%** | IAH, pain; needs real-time CO |
| Fluid challenge | ↑ SV/CO ≥ 10–15% | Fluid given irreversibly |
| Mini-fluid challenge (100 mL / 1 min) | ↑ VTI ≥ 10% | Echo precision |
| PPV | > **12–13%** (grey zone 9–13) | Needs VT ≥ 8 mL/kg, sinus, no spont effort, HR/RR > 3.6 |
| SVV | > 10–12% | Same as PPV |
| End-expiratory occlusion (EEO, 15 s) | ↑ CO ≥ **5%** | Needs 15 s hold |
| Tidal volume challenge (6→8 mL/kg) | ΔPPV ≥ **3.5%** | Low-VT ventilation |
| IVC distensibility (ventilated) | > 18% (Barbier) / > 12% (Feissel) | IAH, spontaneous breathing |
| IVC collapsibility (spont.) | > 40–50% | Poor accuracy |
{: bare style="min-width:0"}

CVP is a poor predictor of fluid responsiveness (Marik 2008/2013 meta-analyses). Only ~50% of haemodynamically unstable ICU patients are fluid-responsive.
{: .small}
:::

::: card teal
#### Fluid overload & de-resuscitation

- **FO%** = (fluid in − fluid out, L) / admission weight (kg) × 100 → > **10%** associated with ↑ mortality (esp. AKI, paediatrics)
- **Fluid creep** (Van Regenmortel ICM 2018): drug diluents + line-flush fluids = ~33% of daily ICU fluid — more than resuscitation fluid
- **VExUS** (venous excess US): IVC > 2 cm + hepatic, portal (pulsatility ≥ 30%/50%), intrarenal venous Doppler → grades 0–3; grade 3 predicts AKI
- Organs hurt by oedema: lung (ARDS), gut (IAH/ACS), kidney (renal venous congestion — "encapsulated organ"), heart, brain, wound healing
- Tools: diuretics (± albumin), RRT with net UF, FACTT-lite, PAL (PEEP + Albumin + Lasix) in capillary leak
:::
:::

::: card green {style="margin-top:12px"}
#### Surviving Sepsis Campaign 2021 — fluid recommendations

| Recommendation | Strength / evidence |
| --- | --- |
| ≥ 30 mL/kg IV crystalloid within first 3 h in sepsis-induced hypoperfusion/shock | Weak, low |
| Use dynamic measures over physical exam / static parameters to guide fluids | Weak, very low |
| Capillary refill time as adjunct to other measures of perfusion | Weak, low |
| Guide resuscitation to ↓ lactate in elevated lactate | Weak, low |
| Crystalloids as first-line fluid | Strong, moderate |
| **Balanced crystalloids over saline** | Weak, low |
| Albumin in patients who received large volumes of crystalloid | Weak, moderate |
| **Against starches** | Strong, high |
| Against gelatin | Weak, moderate |
| Restrictive vs liberal fluids in first 24 h | Insufficient evidence |
| Target MAP 65 mmHg; norepinephrine first-line; peripheral NE acceptable to avoid delay | Strong / weak |
{: tw-style="margin:6px 0 0"}
:::

## Clinical scenarios — what to give {#clinical toc="Scenarios"}

::: grid g2
::: card green
#### Diabetic ketoacidosis (ADA 2024)

- Initial: isotonic saline **or balanced crystalloid**, 1–1.5 L in first hour (15–20 mL/kg), then 250–500 mL/h (500–1000 mL/h for first 2–4 h in ADA 2024)
- Switch to 0.45% NaCl if corrected Na normal/high
- Add dextrose (D5 / D10) when glucose < **250 mg/dL**; continue insulin till ketoacidosis resolves
- K: **hold insulin if K < 3.3**; add 20–30 mmol/L K if 3.3–5.0
- Bicarbonate only if pH < 7.0
- Corrected Na = measured Na + 1.6 × \[(glucose − 100)/100\] (2.4 factor per Hillier when glucose >400)
:::

::: card green
#### HHS

- Fluids are the mainstay — deficit ~ 100–220 mL/kg (avg 9 L)
- 0.9% NaCl first; aim osmolality fall 3–8 mOsm/kg/h; glucose fall ≤ 90–100 mg/dL/h
- Na fall ≤ 10 mmol/L/24 h; switch to 0.45% if osmolality not falling despite adequate fluid
- Insulin only after fluids have begun lowering glucose (JBDS) — low dose 0.05 U/kg/h
:::

::: card green
#### Burns

- **Parkland**: RL 4 mL/kg/%TBSA in 24 h — ½ in first 8 h **from time of burn**, ½ in next 16 h
- **Modified Brooke**: 2 mL/kg/%TBSA (ABA now suggests starting 2–4)
- Children: 3 mL/kg/%TBSA + dextrose-containing maintenance
- Indication: > 20% TBSA adults, > 10–15% children (2nd & 3rd degree only)
- Titrate to UO **0.5 mL/kg/h** adult (30–50 mL/h), 1 mL/kg/h child < 30 kg; electrical burns 1–1.5 mL/kg/h
- Avoid **"fluid creep"** (> 6 mL/kg/%TBSA) → ACS, compartment syndrome; albumin rescue if exceeding
:::

::: card green
#### Acute pancreatitis

- Ringer's lactate preferred (anti-inflammatory signal, Wu 2011)
- Moderate goal-directed: 10 mL/kg bolus only if hypovolaemic, then 1.5 mL/kg/h (WATERFALL)
- Reassess at 3, 12, 24, 48 h; avoid aggressive fluids → ACS, ARDS
- Avoid HES
:::

::: card green
#### Traumatic brain injury / raised ICP

- Fluid: **0.9% NaCl** (avoid hypotonic RL, PL, 4% albumin, dextrose)
- Keep Na 135–145 (higher when treating ICP); osm < 320 with mannitol
- Osmotherapy: 3% NaCl 250 mL or 23.4% 30 mL (central), or mannitol 0.25–1 g/kg
- Avoid hypotension: SBP ≥ 100 (50–69 y) / ≥ 110 (15–49, >70) mmHg (BTF 4th ed)
:::

::: card green
#### Haemorrhagic shock / trauma

- Damage-control resuscitation: early blood products 1:1:1, **limit crystalloid** (< 1 L)
- Permissive hypotension: SBP 80–90 / MAP 50–65 until haemostasis (**not in TBI**)
- TXA within 3 h (CRASH-2): 1 g over 10 min + 1 g over 8 h
- Correct lethal triad / diamond: hypothermia, acidosis, coagulopathy, **hypocalcaemia**
:::

::: card green
#### Dengue shock (WHO / NVBDCP — Indian favourite)

- **Compensated shock**: isotonic crystalloid 5–10 mL/kg/h × 1 h → if better: 5–7 mL/kg/h × 1–2 h → 3–5 mL/kg/h × 2–4 h → 2–3 mL/kg/h; continue 24–48 h
- **Hypotensive shock**: 20 mL/kg bolus over 15 min (crystalloid/colloid) → if better 10 mL/kg/h × 1 h then taper
- Not improving: check Hct — ↑Hct → colloid bolus; ↓Hct → suspect bleeding, transfuse
- Use **ideal body weight** in obese; critical (leak) phase lasts 24–48 h — stop fluids early when leak ends (reabsorption phase → overload)
:::

::: card green
#### Cholera / severe dehydration (WHO Plan C)

- Ringer's lactate 100 mL/kg
- Age ≥ 1 y: 30 mL/kg in **30 min**, then 70 mL/kg in **2½ h**
- Infant < 1 y: 30 mL/kg in **1 h**, then 70 mL/kg in **5 h**
- Start ORS (~5 mL/kg/h) as soon as patient can drink
:::

::: card green
#### Cirrhosis

- SBP: albumin 1.5 g/kg d1 + 1 g/kg d3
- LVP > 5 L: 6–8 g albumin per litre removed
- HRS-AKI: stop diuretics/nephrotoxins → albumin 1 g/kg (max 100 g) × 2 d → terlipressin + albumin 20–40 g/day
- Avoid large NS volumes (Na retention, ascites)
- Severe liver failure: watch lactate with RL; hypoglycaemia → dextrose
:::

::: card green
#### Rhabdomyolysis

- Early aggressive isotonic crystalloid; target UO **200–300 mL/h** (~3 mL/kg/h)
- CK > 5000 → high AKI risk; McMahon score ≥ 6
- Bicarbonate / mannitol: no proven benefit (Brown 2004)
- Watch hyperK, hypoCa (don't treat hypoCa unless symptomatic — rebound hyperCa)
:::

::: card green
#### Hyponatraemia

- Severe symptoms: 3% NaCl bolus (see §5); target ↑ 4–6 mmol/L
- Limits: ≤ 10 mmol/L in 24 h (≤ 8 high-risk); re-lower with D5W ± DDAVP if overshoot
- Hypovolaemic: 0.9% NaCl (watch for aquaresis once volume restored → rapid ↑Na)
- SIADH: fluid restriction; NS worsens Na if urine (Na+K) > 154; urea / tolvaptan
:::

::: card green
#### Hypernatraemia

- Hypovolaemic: isotonic first to restore volume, then hypotonic (D5W / 0.45%)
- Free-water deficit = TBW × (Na/140 − 1)
- Chronic (> 48 h): ≤ 10–12 mmol/L/day (cerebral oedema risk, mainly paediatric); acute: can correct faster (~1 mmol/L/h)
- Enteral free water is an option; DI → DDAVP
:::

::: card green
#### Contrast-associated AKI

- Isotonic saline 1 mL/kg/h 6–12 h pre & post (0.5 mL/kg/h if EF < 35% / CHF)
- No benefit of bicarbonate or NAC (PRESERVE)
- LVEDP-guided hydration (POSEIDON 2014) ↓ CA-AKI
:::

::: card green
#### Maintenance fluids

- **Adults (NICE CG174)**: water 25–30 mL/kg/day; Na, K, Cl ~1 mmol/kg/day each; glucose 50–100 g/day
- **Children (Holliday–Segar 4-2-1)**: 4 mL/kg/h first 10 kg + 2 mL/kg/h next 10 kg + 1 mL/kg/h each kg > 20 (= 100/50/20 mL/kg/day)
- Children: isotonic with dextrose (AAP 2018) at ~70–80% of Holliday–Segar if at risk of ADH excess
- Obese: use ideal/adjusted body weight; cap ~2.5 L/day
- Count fluid creep; enteral route as soon as possible
:::

::: card green
#### Perioperative / ERAS

- Avoid prolonged fasting (clear fluids up to 2 h; carb loading)
- Intra-op: zero-balance to modestly liberal (RELIEF); balanced crystalloid; GDFT in high-risk
- Post-op: early oral intake, stop IV by POD 1
- "Third space" is a myth — no need to replace 10 mL/kg/h
:::
:::

## Formula sheet {#formula toc="Formulas"}

::: grid g2
::: card teal
#### Osmolality & sodium

::: formula
Calc osm = 2 Na + Glucose/18 + BUN/2.8 (mg/dL)
:::

::: formula
Osmolar gap = Measured − Calculated (normal < 10)
:::

::: formula
Effective osm (tonicity) = 2 Na + Glucose/18
:::

::: formula
Corrected Na = Na + 1.6 × (Glucose − 100)/100
:::

::: formula
Free water deficit = TBW × (Na/140 − 1)
:::

::: formula
Na deficit = TBW × (Target Na − Current Na)
:::
:::

::: card teal
#### Adrogué–Madias

::: formula
ΔNa per 1 L = (Infusate Na − Serum Na) / (TBW + 1)
:::

::: formula
With K: (Infusate Na + K − Serum Na) / (TBW + 1)
:::

Example: 70 kg man, Na 110, 1 L 3% NaCl → (513 − 110)/(42 + 1) ≈ **+9.4 mmol/L**. So 3% at ~1 mL/kg ≈ +1 mmol/L.
{: .small}

Tends to **underestimate** actual rise (ignores ongoing urine water loss) → monitor Na every 2–4 h.
{: .small}
:::

::: card teal
#### Acid–base

::: formula
HCO₃ deficit = 0.5 × wt × (24 − HCO₃)
:::

::: formula
AG = Na − (Cl + HCO₃) ; Corrected AG = AG + 2.5 × (4 − Alb g/dL)
:::

::: formula
SIDa = Na + K + Ca + Mg − Cl − Lactate
:::

::: formula
Δgap/Δratio = (AG − 12)/(24 − HCO₃)
:::
:::

::: card teal
#### Volumes & rates

::: formula
FO% = (In − Out L) / Admission wt kg × 100
:::

::: formula
Parkland = 4 × kg × %TBSA (½ in 8 h)
:::

::: formula
Drops/min = Volume (mL) × drop factor / time (min)
:::

Drop factor: macro-drip 15–20 gtt/mL (India IV sets usually 15 or 20); micro-drip 60 gtt/mL (gtt/min = mL/h).
{: .small}

::: formula
Albumin for LVP = 6–8 g × litres removed
:::
:::
:::

## High-yield one-liners & myths {#pearls toc="One-liners"}

::: grid g2
::: card teal
#### One-liners

- NS calculated osmolarity is 308 but measured osmolality ~286 (osmotic coefficient 0.93) → effectively isotonic.
- RL is the most **hypotonic** common resuscitation fluid (~254 mOsm/kg).
- Plasma-Lyte has **no calcium** → compatible with blood; Sterofundin & RL contain Ca.
- Lactate in RL → HCO₃⁻ in liver; acetate (PL) → HCO₃⁻ in muscle & other tissues (faster, liver-independent).
- Gluconate is a poor buffer — mostly excreted unchanged.
- Only D5W is truly "free water" — ~ 1/12 stays intravascular.
- Albumin is made only in the liver (~10–15 g/day); it is a negative acute-phase reactant.
- Albumin carries ~75–80% of plasma oncotic pressure.
- Haemaccel has the highest Ca of colloids → clot with citrated blood.
- Dextran interferes with blood grouping — draw cross-match sample first.
- EMA withdrew HES licences in 2022 after repeated non-compliance with restrictions.
- 0.18% NaCl/4% dextrose banned for children <16 y in the UK (NPSA 2007).
- Bicarbonate generates CO₂ — must increase ventilation; paradoxical CSF/intracellular acidosis.
- CaCl₂ 10% has 3× the elemental Ca of Ca gluconate 10%.
- 1 g MgSO₄ = 4 mmol = 8 mEq Mg.
- 15% KCl: 10 mL = 20 mmol K.
- Hyperchloraemia independently associated with AKI and mortality in observational ICU data.
{: .oneliner}
:::

::: card red
#### Myths vs facts

- **Myth:** RL is contraindicated in hyperkalaemia. **Fact:** NS causes more hyperK (acidosis-shift) — O'Malley 2005.
- **Myth:** RL raises lactate significantly. **Fact:** Clinically trivial rise with normal liver function.
- **Myth:** Colloids need ⅓ the volume of crystalloids. **Fact:** ~1 : 1.4 (SAFE), 1 : 1.1–1.5 in trials.
- **Myth:** Albumin is harmful (Cochrane 1998). **Fact:** SAFE showed equivalence, harm only in TBI.
- **Myth:** CVP guides fluid responsiveness. **Fact:** No better than a coin toss (Marik).
- **Myth:** Third-space losses need replacement intra-op. **Fact:** Not supported; drives overload.
- **Myth:** RL can never run with blood. **Fact:** Studies show no clotting with rapid co-infusion; still avoid with citrated products in slow infusions (traditional).
- **Myth:** Fluid is harmless. **Fact:** Fluids are drugs — dose-dependent toxicity (FO% > 10% ↑ mortality).
{: .oneliner}
:::
:::

> [!mnemo] **Mnemonic — what NOT to give in TBI ("HARD-D"):** **H**ypotonic fluids · **A**lbumin 4% · **R**inger's lactate · **D**extrose · **D**elay osmotherapy. Give 0.9% NaCl.

> [!mnemo] **Albumin in cirrhosis "1.5 · 1 · 8 · 1":** SBP 1.5 g/kg d1 → 1 g/kg d3 · LVP 8 g/L (6–8) · HRS 1 g/kg.

## Flashcards — tap to reveal {#flash toc="Flashcards"}

::: flashcards from=items
:::

