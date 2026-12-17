<!-- hcm-bundle: pr-ecmo-crrt | uid: k7g3nq2z | rev: 0 | dialect: 1 -->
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

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | Typical adult setting |
| --- | --- |
| Blood flow (Qb) | 150–250 mL/min (citrate 100–150) |
| Effluent dose | Prescribe 25–30 mL/kg/h to deliver 20–25 |
| Pre/post ratio | Pre-dilution ≥ ⅓ of replacement in CVVH to keep FF <20–25% |
| Net UF | 0–2 mL/kg/h individualised (high NUF rates >1.75 mL/kg/h associated with harm in observational data) |
| Fluids | Bicarbonate-buffered (32–35 mmol/L), K⁺ 2–4, phosphate-containing (e.g., Phoxilium) to prevent hypophosphataemia |
| Anticoagulation | **Regional citrate first-line** if no contraindication (KDIGO 2B) · UFH (aPTT 45–60 s) · none (pre-dilution, high Qb) |
| Monitoring | Electrolytes 6–12 h (K, Mg, PO₄, iCa), ABG, filter pressures, fluid balance hourly, drug doses (antibiotics) |
{: noclass}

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

## 6 · Complications {#complications toc="6 Complications"}

- Hypotension (start-up, net UF) · **electrolytes**: hypokalaemia, **hypophosphataemia**, hypomagnesaemia · hypothermia · bleeding (heparin), HIT · citrate toxicity/alkalosis · air embolism · catheter infection/thrombosis · **drug under-dosing** (antibiotics), nutrient loss (amino acids, trace elements) · fluid balance errors · membrane reactions (AN69 + ACE inhibitor → bradykinin).

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Immobility, cost, nursing workload, frequent interruptions reduce delivered dose; continuous anticoagulation.
- **ATN** (NEJM 2008) and **RENAL** (NEJM 2009; 25 vs 40 mL/kg/h): higher intensity no benefit.
- **Hemodiafe** (Vinsonneau, Lancet 2006) and meta-analyses: CRRT vs IHD — no mortality difference; CRRT may favour renal recovery (observational).
- **STARRT-AKI** (NEJM 2020; n=2927), AKIKI, IDEAL-ICU: early start no benefit; AKIKI2: very late start harmful; ELAIN (JAMA 2016) single-centre surgical benefit not replicated.
