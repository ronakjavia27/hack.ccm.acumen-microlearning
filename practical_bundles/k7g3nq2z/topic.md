<!-- hcm-bundle: pr-ecmo-crrt | uid: k7g3nq2z | rev: 1 | dialect: 1 -->
---
title: "CRRT machine (Prismaflex/PrisMax, multiFiltrate/multiFiltratePRO)"
h1: "CRRT machine (Prismaflex/PrisMax, multiFiltrate/multiFiltratePRO)"
subtitle: "Integrated pumps, scales and pressure sensors run continuous low-flow extracorporeal therapy (SCUF, CVVH, CVVHD, CVVHDF) — also TPE and haemoperfusion add-ons."
system: "Renal Replacement & Blood Purification"
subtopic: "CRRT machine (Prismaflex-PrisMax, multiFiltrate-multiFiltratePRO)"
chips: ["C1", "Renal Replacement & Blood Purification"]
footer: "Settings and ranges are typical adult values; device models, software and local protocols differ — check the machine in hand and your unit's protocol. For revision only."
kind: "practical"
order: 1601
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Prescribe 25–30 to deliver 20–25 mL/kg/h · Qb 150–250 mL/min · FF <20–25% · access pressure −50 to −150
:::

::: card gl2
#### Must-quote

Continuous for the unstable or raised ICP; a higher dose does not help (ATN, RENAL)
:::

::: card gl3
#### Classic trap

Prescribed dose is not delivered dose: downtime is lost treatment
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Slow, continuous solute and fluid removal over 24 h → **haemodynamic stability**, steady fluid balance, no osmotic shifts (stable ICP).
- Machine controls **blood pump** (Qb), **dialysate** (Qd), **replacement** (pre- and/or post-filter), **effluent** and **net ultrafiltration** volumetrically using **gravimetric scales** (weighing bags).
- **Pre-dilution** replacement lowers filtration fraction and haemoconcentration (longer filter life) but reduces clearance by ~15–20%; **post-dilution** more efficient but clots filters if FF high.

::: grid flow
::: card fs hd
CRRT circuit — follow the blood
:::

::: card fs
**Access line** (red) from catheter [Access pressure: −50 to −150 mmHg (more negative = catheter/flow problem) · pre-blood-pump (PBP) infusion: citrate here on Prismaflex]{.side}
:::

::: card fs
**Blood pump** (roller) Qb 150–250 mL/min (100–150 with citrate) [Heparin syringe pump inlet · pre-filter replacement entry]{.side}
:::

::: card fs
**Pre-filter pressure** (+100 to +250) → **Filter/haemofilter**[Dialysate enters countercurrent · effluent leaves → effluent pressure · blood-leak detector on effluent]{.side}
:::

::: card fs
**Post-filter replacement** → venous air-trap/de-aeration chamber [Return pressure +50 to +150 · calcium infusion (citrate) to return line or separate CVC]{.side}
:::

::: card fs go
**Air detector + return clamp** → return line (blue) to catheter
:::
:::

**TMP** = \[(P[pre-filter]{sub} + P[return]{sub})/2\] − P[effluent]{sub} · **Pressure drop** (P[pre-filter]{sub} − P[return]{sub}) rises with clotting · **Filtration fraction** = Q[UF]{sub}/Q[plasma]{sub} — keep **<20–25%**.
{: .small}

**Why it is gentle**: the same clearance is spread over 24 h, so osmolality and volume change slowly and refill from the tissues can keep pace.

**Why pre-dilution saves the filter**: blood is diluted before the fibres, so haematocrit inside them rises less. The price is that part of the effluent is just replacement fluid, so clearance per litre falls.

## 2 · Components {#components toc="2 Components"}

::: grid g2
::: card
#### Prismaflex / PrisMax (Baxter)

Integrated pre-connected set (filter + lines) · 5 peristaltic pumps (blood, PBP, dialysate, replacement, effluent) · **4 scales** · syringe pump · pressure pods · air detector, blood-leak detector, return clamp · TherMax/heater · touchscreen. Sets: M60/M100/M150 (AN69), ST (AN69ST), **oXiris**, HF (polyarylethersulfone), TPE 1000/2000 sets.
:::

::: card
#### multiFiltrate / PRO (Fresenius)

Modular cassette kits · blood, dialysate, substitution pumps · 4 scales · **integrated Ci-Ca module** (citrate pump pre-filter + calcium pump post-filter, coupled to blood pump) · heater · air/blood-leak detection. Filters: **Ultraflux AV600S/AV1000S** (polysulfone), EMiC2 (high cut-off).
:::
:::

| Modality | Mechanism | Fluids | Use |
| --- | --- | --- | --- |
| SCUF | UF only | None | Isolated fluid overload (cardiorenal) |
| CVVH | Convection | Replacement | Middle-molecule clearance |
| CVVHD | Diffusion | Dialysate | Small solutes; longer filter life; Ci-Ca default |
| CVVHDF | Both | Both | Most common combined |
{: noclass}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### CRRT preferred (KDIGO 2012)

- Haemodynamic instability / vasopressor-dependent shock
- **Raised ICP** / acute brain injury, **fulminant liver failure** (avoid osmotic shifts)
- Severe fluid overload needing continuous removal; hypercatabolism; ECMO patients
- Hypernatraemia/hyponatraemia needing controlled correction
:::

::: card
#### Contraindications / less suitable

- Need for rapid clearance (life-threatening hyperkalaemia, dialysable poisons) → IHD first
- No vascular access; DNR/futility; patient wishes
- Relative: inability to anticoagulate with heparin and contraindication to citrate (severe liver failure, lactic acidosis) — use no-anticoagulation strategies
:::
:::

**Why it matters in brain injury**: fast urea removal leaves brain cells relatively hyperosmolar, water moves in and ICP rises.

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | Typical adult setting |
| --- | --- |
| Blood flow (Qb) | 150–250 mL/min (citrate 100–150) |
| Effluent dose | Prescribe 25–30 mL/kg/h to deliver 20–25 |
| Pre/post ratio | Pre-dilution ≥ ⅓ of replacement in CVVH to keep FF <20–25% |
| Net UF | 0–2 mL/kg/h individualised (high NUF rates >1.75 mL/kg/h associated with harm in observational data[^1]) |
| Fluids | Bicarbonate-buffered (32–35 mmol/L), K⁺ 2–4, phosphate-containing (e.g., Phoxilium) to prevent hypophosphataemia |
| Anticoagulation | **Regional citrate first-line** if no contraindication (KDIGO 2B) · UFH (aPTT 45–60 s) · none (pre-dilution, high Qb) |
| Monitoring | Electrolytes 6–12 h (K, Mg, PO₄, iCa), ABG, filter pressures, fluid balance hourly, drug doses (antibiotics) |
{: noclass}

**Dose arithmetic** (70 kg, 25 mL/kg/h): 1,750 mL/h of effluent, made up of dialysate + replacement + pre-blood-pump fluid + net UF. Audit what was delivered each day, not what was ordered.

## 5 · Troubleshooting & alarms {#troubleshooting-alarms toc="5 Troubleshooting"}

| Alarm | Cause | Action |
| --- | --- | --- |
| **Access pressure extremely negative** | Catheter kink/against wall, clot, hypovolaemia, patient position, Qb too high | Reposition patient/catheter, flush, ↓ Qb; reversing lines only temporarily (↑ recirculation) |
| **Return pressure high** | Kink, clot in air-trap/catheter, venous catheter lumen issue | Check line, flush lumen, change set if clotted |
| **TMP high / filter clotting** | High FF, low Qb, inadequate anticoagulation, interruptions | ↑ pre-dilution, ↑ Qb, check citrate/heparin, change filter |
| ↑ Pressure drop | Filter clotting | Prepare to change set |
| **Blood leak detected** | Membrane rupture (or false: bilirubin, air) | Stop, check effluent, change set |
| Air in blood line | Loose connection, empty bag, access negative | Clamp, find source, de-air |
| Incorrect weight change / bag alarms | Bag swinging, touched scale, kinked fluid line | Stabilise bag, check line clamps — repeated scale errors = fluid balance errors |
| Hypothermia | Extracorporeal heat loss | Warmer on, patient warming |
{: noclass}

::: grid flow
::: card fs hd
Filter keeps clotting early
:::

::: card fs q
Access alarms or line pauses?
:::

::: card fs
Yes → fix catheter position, length or side first
:::

::: card fs
No → check anticoagulation target (post-filter iCa or aPTT)
:::

::: card fs go
Still clotting → lower filtration fraction: more pre-dilution, more blood flow, or move to diffusion
:::
:::

## 6 · Complications {#complications toc="6 Complications"}

- Hypotension (start-up, net UF) · **electrolytes**: hypokalaemia, **hypophosphataemia**, hypomagnesaemia · hypothermia · bleeding (heparin), HIT · citrate toxicity/alkalosis · air embolism · catheter infection/thrombosis · **drug under-dosing** (antibiotics), nutrient loss (amino acids, trace elements) · fluid balance errors · membrane reactions (AN69 + ACE inhibitor → bradykinin).

| Phase · complication | Prevent → manage |
| --- | --- |
| == Start == |
| Hypotension | Prime correctly, start net UF at zero if unstable → vasopressor, fluid |
| Membrane reaction | Ask about ACE inhibitors → stop, change membrane |
| == In use == |
| Hypophosphataemia (more with higher dose: 65% vs 54% in RENAL[^2]) | Daily phosphate, phosphate-containing fluid → replace |
| Low K⁺, Mg²⁺ | Check 6–12-hourly → adjust fluids, replace |
| Hypothermia (can hide fever) | Warmer on → watch white count and perfusion |
| Bleeding or HIT | Prefer citrate; watch platelets → stop heparin |
| Antibiotic under-dosing | Dose for the delivered effluent; drug levels |
| == Stop == |
| Blood lost in a clotted circuit | Return blood early when pressures climb |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Immobility, cost, nursing workload, frequent interruptions reduce delivered dose; continuous anticoagulation.
- **ATN** (NEJM 2008) and **RENAL** (NEJM 2009; 25 vs 40 mL/kg/h): higher intensity no benefit.[^3][^2]
- **Hemodiafe** (Vinsonneau, Lancet 2006) and meta-analyses: CRRT vs IHD — no mortality difference; CRRT may favour renal recovery (observational).
- **STARRT-AKI** (NEJM 2020; n=2927), AKIKI, IDEAL-ICU: early start no benefit; AKIKI2: very late start harmful; ELAIN (JAMA 2016) single-centre surgical benefit not replicated.

| Trial | What it showed |
| --- | --- |
| ATN, 2008, 1124 patients[^3] | Intensive vs less intensive RRT: 60-day mortality 53.6% vs 51.5% |
| RENAL, 2009, 1508[^2] | CVVHDF 40 vs 25 mL/kg/h: 90-day mortality 44.7% in both |
| AKIKI, 2016, 620[^4] | Early vs delayed: 48.5% vs 49.7% died by day 60; 49% of the delayed group never needed RRT |
| IDEAL-ICU, 2018, 488 (septic shock)[^5] | 90-day mortality 58% early vs 54% delayed |
| STARRT-AKI, 2020, 2927[^6] | 43.9% vs 43.7%; dependence 10.4% vs 6.0% with accelerated start |
| ELAIN, 2016, 231, single centre[^7] | Early start: 90-day mortality 39.3% vs 54.7% |
| AKIKI 2, 2021, 278[^8] | More-delayed start: RRT-free days no different; adjusted HR for death 1.65 (potential harm) |
| Hemodiafe, 2006[^9] | CVVHDF vs IHD: 60-day survival 33% vs 32% |
{: .fit}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Calculate the effluent rate for an 80 kg patient.
At 25 mL/kg/h it is 2,000 mL/h, shared between dialysate, replacement, pre-blood-pump fluid and net UF. Prescribe a little above the 20–25 target to cover downtime.[^10]
:::

::: ask What is filtration fraction and why care?
Ultrafiltration rate divided by plasma flow through the filter. Above about 20–25% the blood in the fibres is haemoconcentrated and clots. Raise blood flow, add pre-dilution or shift to diffusion.
:::

::: ask The access pressure is very negative. What do you do?
The machine cannot draw blood: check kinks and position, flush the access lumen, correct hypovolaemia, reduce blood flow. Reversing lines is a temporary fix that increases recirculation.
:::

::: ask What does a rising transmembrane pressure with rising pressure drop mean?
The fibres are clotting. Return the blood while you still can and set up a new circuit, then look for the cause.
:::

::: ask CRRT or intermittent haemodialysis: which saves more lives?
Neither has been shown to. Hemodiafe found similar survival with a careful IHD protocol; CRRT is chosen for tolerance, ICP and fluid control.[^9][^10]
:::

::: ask Why do drug doses matter on CRRT?
Small, unbound, water-soluble drugs are removed steadily. Under-dosing antibiotics is a real risk, so load fully, dose for the delivered effluent and measure levels where possible.
:::

::: ask Does a more negative fluid balance achieved fast help?
Not necessarily. In a RENAL secondary analysis, net ultrafiltration above 1.75 mL/kg/h was associated with higher later mortality; it is an association, not proof.[^1]
:::

## References {#refs toc="Refs"}

::: refs
Murugan R, Kerti SJ, Chang CH, et al. Association of net ultrafiltration rate with mortality among critically ill adults with acute kidney injury receiving continuous venovenous hemodiafiltration. JAMA Netw Open 2019;2:e195418. PMID 31173127. [doi:10.1001/jamanetworkopen.2019.5418](https://doi.org/10.1001/jamanetworkopen.2019.5418)
RENAL Replacement Therapy Study Investigators. Intensity of continuous renal-replacement therapy in critically ill patients. N Engl J Med 2009;361:1627-38. PMID 19846848. [doi:10.1056/NEJMoa0902413](https://doi.org/10.1056/NEJMoa0902413)
VA/NIH Acute Renal Failure Trial Network. Intensity of renal support in critically ill patients with acute kidney injury. N Engl J Med 2008;359:7-20. PMID 18492867. [doi:10.1056/NEJMoa0802639](https://doi.org/10.1056/NEJMoa0802639)
Gaudry S, Hajage D, Schortgen F, et al. Initiation strategies for renal-replacement therapy in the intensive care unit. N Engl J Med 2016;375:122-33. PMID 27181456. [doi:10.1056/NEJMoa1603017](https://doi.org/10.1056/NEJMoa1603017)
Barbar SD, Clere-Jehl R, Bourredjem A, et al. Timing of renal-replacement therapy in patients with acute kidney injury and sepsis. N Engl J Med 2018;379:1431-42. PMID 30304656. [doi:10.1056/NEJMoa1803213](https://doi.org/10.1056/NEJMoa1803213)
STARRT-AKI Investigators. Timing of initiation of renal-replacement therapy in acute kidney injury. N Engl J Med 2020;383:240-51. PMID 32668114. [doi:10.1056/NEJMoa2000741](https://doi.org/10.1056/NEJMoa2000741)
Zarbock A, Kellum JA, Schmidt C, et al. Effect of early vs delayed initiation of renal replacement therapy on mortality in critically ill patients with acute kidney injury (ELAIN). JAMA 2016;315:2190-9. PMID 27209269. [doi:10.1001/jama.2016.5828](https://doi.org/10.1001/jama.2016.5828)
Gaudry S, Hajage D, Martin-Lefevre L, et al. Comparison of two delayed strategies for renal replacement therapy initiation for severe acute kidney injury (AKIKI 2). Lancet 2021;397:1293-300. PMID 33812488. [doi:10.1016/S0140-6736(21)00350-0](https://doi.org/10.1016/S0140-6736(21)00350-0)
Vinsonneau C, Camus C, Combes A, et al. Continuous venovenous haemodiafiltration versus intermittent haemodialysis for acute renal failure in patients with multiple-organ dysfunction syndrome. Lancet 2006;368:379-85. PMID 16876666. [doi:10.1016/S0140-6736(06)69111-3](https://doi.org/10.1016/S0140-6736(06)69111-3)
KDIGO Acute Kidney Injury Work Group. Section 5: Dialysis interventions for treatment of AKI. Kidney Int Suppl 2012;2:89-115. PMID 25018921. [doi:10.1038/kisup.2011.35](https://doi.org/10.1038/kisup.2011.35)
:::
