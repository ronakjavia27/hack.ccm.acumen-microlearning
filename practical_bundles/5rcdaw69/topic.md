<!-- hcm-bundle: pr-ecmo-ecmo | uid: 5rcdaw69 | rev: 0 | dialect: 1 -->
---
title: "ECMO circuit — VV and VA (pump, oxygenator, cannulae, sweep gas)"
h1: "ECMO circuit — VV and VA (pump, oxygenator, cannulae, sweep gas)"
subtitle: "Blood drained from a large vein → centrifugal pump → membrane oxygenator → returned to a vein (VV: lung support) or artery (VA: heart + lung support)."
system: "ECMO & Mechanical Circulatory Support"
subtopic: "ECMO circuit — VV and VA (pump, oxygenator, cannulae, sweep gas)"
chips: ["A1", "ECMO & Mechanical Circulatory Support"]
footer: "Settings and ranges are typical adult values; device models, software and local protocols differ — check the machine in hand and your unit's protocol. For revision only."
kind: "practical"
order: 1401
---

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Oxygenation** depends on **blood flow** (and FdO₂, Hb, recirculation). **CO₂ removal** depends on **sweep gas flow** (CO₂ diffuses down a large gradient — very efficient).
- **Centrifugal pump**: magnetically driven rotor creates a pressure gradient → **preload-dependent and afterload-sensitive** (flow falls with hypovolaemia, kinks, high SVR); non-occlusive, so retrograde flow can occur at low RPM.
- **Oxygenator**: hollow-fibre **polymethylpentene (PMP)** membrane — gas inside fibres, blood outside; diffusion across a non-porous skin (no plasma leak); integrated **heat exchanger**.
- **VV**: in series with native lungs — patient's own heart must provide CO; arterial SaO₂ is a mix of ECMO blood and native venous return. **VA**: in parallel with heart and lungs — provides CO and gas exchange but **raises LV afterload** (retrograde aortic flow in peripheral VA).

::: grid flow
::: card fs hd
ECMO circuit — follow the blood
:::

::: card fs
**Drainage cannula** (femoral/IJ, multistage) [P1 drainage (pre-pump) pressure: negative, usually −20 to −80 mmHg; avoid < −100]{.side}
:::

::: card fs
**Centrifugal pump** (2000–4000 RPM) [Flow probe (ultrasonic) on return line]{.side}
:::

::: card fs
**P2 pre-oxygenator** pressure (positive) [ΔP = P2 − P3 across membrane: low and stable; rising ΔP = oxygenator clot]{.side}
:::

::: card fs
**Oxygenator + heat exchanger**[Sweep gas from blender (FdO₂ 0.21–1.0, 0–10+ L/min) → exhaust]{.side}
:::

::: card fs
**P3 post-oxygenator** · post-oxygenator blood gas (PaO₂ >300 mmHg on FdO₂ 1.0 = healthy membrane)
:::

::: card fs go
**Return cannula** → VV: IJ/SVC or femoral · VA: femoral artery (± distal perfusion cannula) or central aorta
:::
:::

## 2 · Components {#components toc="2 Components"}

| Part | Details |
| --- | --- |
| Drive console | Pump motor, RPM control, flow display, pressure monitors, battery, hand crank (back-up) |
| Centrifugal pump head | Magnetically levitated/coupled rotor; low haemolysis vs roller pumps |
| Oxygenator | PMP hollow fibre (~1.8–2.5 m²), heat exchanger, gas inlet/outlet, de-airing port; lifespan days–weeks |
| Gas blender + flowmeter | Sets **FdO₂** and **sweep flow**; CO₂ may be added |
| Heater–cooler | Water circuit to heat exchanger (temperature control, TTM) |
| Tubing | Heparin/biocompatible-coated PVC, 3/8" typical adult, pressure ports, access ports (bridge in some circuits) |
| Monitoring | Flow probe, P1/P2/P3, bubble detector, SvO₂/Hb sensor, temperature |
| Emergency kit | Clamps (tubing ×4), spare oxygenator/pump head, primed circuit, hand crank |
{: noclass}

| Configuration | Drainage | Return | Notes |
| --- | --- | --- | --- |
| VV femoro-jugular | Femoral 23–25 Fr multistage, tip IVC/RA junction | R IJ 17–21 Fr, tip SVC | Commonest; keep tips apart to limit recirculation |
| VV dual-lumen | R IJ single bicaval cannula (e.g., 27–31 Fr); return jet aimed at tricuspid valve (TEE/fluoro guided) {colspan="2"} | Mobilisation, less recirculation if well placed |
| VA peripheral | Femoral vein 21–25 Fr, tip RA | Femoral artery 15–19 Fr + **distal perfusion cannula 6–8 Fr** (SFA) | Fast (ECPR); LV afterload ↑; differential hypoxia |
| VA central | RA | Ascending aorta | Post-cardiotomy; antegrade flow |
| Hybrids | VAV (add IJ return for differential hypoxia) · ECPELLA (VA + Impella LV unloading) · RA–PA (ProtekDuo + oxygenator) {colspan="2"} | Tailored |
{: noclass}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### VV indications (ELSO 2021 / EOLIA criteria)

- Severe ARDS despite optimal care (low Vt, high PEEP, **prone**, NMB): P/F **<50 for >3 h**, or **<80 for >6 h**, or **pH <7.25 with PaCO₂ ≥60 for >6 h** (RR 35, Pplat ≤32)
- Bridge to lung transplant; severe air leak; status asthmaticus; inhalation injury

#### VA indications

- Refractory cardiogenic shock (SCAI D–E) as bridge to recovery/decision/VAD/transplant: myocarditis, post-cardiotomy, drug toxicity, PE with shock/arrest, hypothermia
- **ECPR**: refractory arrest in selected patients (witnessed, bystander CPR, shockable rhythm, low-flow <60 min, age limits, reversible cause)
:::

::: card
#### Contraindications (mostly relative)

- No exit strategy (not a candidate for recovery, VAD or transplant)
- Contraindication to anticoagulation / active major bleeding
- Severe irreversible brain injury; advanced malignancy; severe frailty/advanced age
- Prolonged high-pressure ventilation (>7–10 days, VV — relative)
- VA: **severe aortic regurgitation**, **aortic dissection**, severe PAD (peripheral), unwitnessed arrest/long no-flow
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | VV | VA |
| --- | --- | --- |
| Blood flow | 60–80 mL/kg/min (≈4–6 L/min) | 50–60 mL/kg/min (CI ≈2.2–2.5); lowest flow that perfuses |
| FdO₂ | 1.0 initially, wean | Titrate to right-radial PaO₂/SpO₂ |
| Sweep | Start ≈ blood flow (1:1), titrate to PaCO₂ — **lower PaCO₂ gradually** (rapid falls linked to neurological injury) | Same principle |
| Targets | SaO₂ ≥85–88%, pH >7.3 | MAP ≥65, **pulse pressure >10 mmHg** (aortic valve opening), lactate clearing |
| Ventilator | "Lung rest": Pplat ≤25, ΔP ≤15, PEEP ≥10, RR 4–10, FiO₂ 0.3–0.5 | Lung-protective; FiO₂ enough to oxygenate native output |
| Anticoagulation | UFH: **anti-Xa 0.3–0.5 IU/mL** (ISTH 2023) or aPTT 1.5–2× (≈60–80 s); ACT 180–220 s at bedside · bivalirudin/argatroban for HIT · low-intensity strategies when bleeding {colspan="2"} |
| Transfusion | Hb ≈7–8 g/dL (restrictive acceptable) · platelets >50 × 10⁹/L (>100 if bleeding) · fibrinogen >1.5 g/L {colspan="2"} |
| Haemolysis | Plasma-free Hb <50 mg/dL (<0.5 g/L); LDH trend {colspan="2"} |
{: noclass}

**Recirculation (VV)** = (S[pre-oxy]{sub}O₂ − SvO₂) / (S[post-oxy]{sub}O₂ − SvO₂). High pre-oxygenator saturation + low SaO₂ = recirculation. **Weaning** — VV: sweep-off trial (FdO₂ 0.21 → sweep 0) on acceptable ventilator settings; VA: reduce flow to 1–1.5 L/min with echo (LVEF >20–25%, LVOT VTI ≥10 cm, stable MAP on low support).
{: .small}

## 5 · Troubleshooting & alarms {#troubleshooting-alarms toc="5 Troubleshooting"}

| Problem | Clue | Action |
| --- | --- | --- |
| **Access insufficiency** ("chatter") | Line shaking, P1 very negative, flow falls at same RPM | Volume, ↓ RPM, check cannula position/kink, IAP, tamponade, cough/agitation |
| Low flow, normal P1 | High afterload / return obstruction | Check kink, clot, high SVR (VA), P3 high |
| **Hypoxaemia on VV** | — | Check: post-oxy PaO₂ (membrane), recirculation, flow vs native CO (high CO dilutes), Hb, FdO₂; ↑ flow, reposition, cool fever, β-blocker for very high CO |
| **Oxygenator failure** | Post-oxy PaO₂ <150–200 on FdO₂ 1.0, ↑ΔP, ↑ D-dimer/haemolysis, visible clot | Plan elective change-out |
| Rising PaCO₂ | Water condensation in fibres, sweep disconnected | Brief high-flow "sigh" of sweep; check gas line |
| **Differential (north–south / Harlequin) hypoxia** (peripheral VA) | Low right-radial SpO₂ with good femoral SpO₂ — native LV ejects poorly oxygenated blood to coronaries/brain | ↑ ventilator FiO₂/PEEP, ↑ ECMO flow, convert to **VAV** or central/axillary return |
| **LV distension** (VA) | Pulse pressure <10, closed AV, pulmonary oedema, smoke in LV | ↓ flow, inotrope, vasodilator, **vent**: Impella (ECPELLA), IABP, atrial septostomy, surgical vent |
| Air in circuit | Bubble detector | Clamp, stop pump, de-air, find source (pre-pump negative side) |
| Pump stop/power failure | — | Clamp return line (VA: prevent retrograde flow), hand crank |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

::: grid g2
::: card
#### Patient

**Bleeding** (cannula sites, GI, ICH) · thrombosis/stroke · **haemolysis** · HIT, acquired von Willebrand syndrome · **limb ischaemia** (VA without DPC), compartment syndrome · LV distension, pulmonary oedema, LV thrombus · differential hypoxia · infection · AKI · neurological injury (ICH, hypoxic, rapid PaCO₂ change).
:::

::: card
#### Circuit

Oxygenator thrombosis/failure · pump thrombosis (haemolysis, noise) · air embolism · cannula dislodgement/decannulation (catastrophic) · tubing rupture · gas exchange failure from condensation · heater failure.
:::
:::

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Resource-intensive, needs specialist centre and team; complications common; no mortality benefit shown in AMI-CS.
- **CESAR** (Peek, Lancet 2009; n=180): referral to ECMO centre ↓ death/severe disability at 6 months (37% vs 53%).
- **EOLIA** (Combes, NEJM 2018; n=249): 60-day mortality 35% vs 46% (RR 0.76, p=0.09; 28% crossover); IPD meta-analysis (Combes, ICM 2020) — 90-day mortality 36% vs 48%.
- **PRONECMO** (Schmidt, JAMA 2023): prone positioning on VV-ECMO did not shorten time to successful weaning.
- **ECLS-SHOCK** (NEJM 2023) and **ECMO-CS** (Circulation 2023): no mortality benefit from early VA-ECMO in CS → 2025 ACC/AHA: routine VA-ECMO in AMI-CS Class 3.
- **ECPR**: ARREST (Lancet 2020; survival 43% vs 7%, single-centre, stopped early) · Prague OHCA (JAMA 2022; 180-day good neuro 31.5% vs 22.0%, NS) · INCEPTION (NEJM 2023; 20% vs 16%, NS) → ECPR only in selected patients in high-performing systems (AHA/ERC 2025).
- **LEVOECMO** (JAMA 2026): levosimendan did not improve weaning.

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - "VV-ECMO: patient still hypoxaemic despite full flow — why?" → recirculation, ECMO flow < native CO, oxygenator failure, low Hb.
> - "Where do you check oxygenation on peripheral VA?" → **right radial** (reflects blood reaching coronaries/brain).
> - "Oxygenation = blood flow; CO₂ = sweep." Say it.
