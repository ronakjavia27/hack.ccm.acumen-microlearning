<!-- hcm-bundle: pr-ecmo-ecmo | uid: 5rcdaw69 | rev: 2 | dialect: 1 -->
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

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

VV flow 60 to 80 mL/kg/min · rest Pplat ≤25, PEEP ≥10 · anti-Xa 0.3 to 0.5 IU/mL · EOLIA: P/F <80 for >6 h
:::

::: card gl2
#### Must-quote

ESICM 2023: severe ARDS meeting EOLIA criteria should be treated with ECMO in an ECMO centre (strong recommendation, moderate evidence).[^1]
:::

::: card gl3
#### Classic trap

Turning the sweep off is a trial off VV-ECMO. On VA it creates a venous-to-arterial shunt.[^2]
:::
:::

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

On VV the two blood streams mix: ECMO flow below about 60% of cardiac output often leaves SaO₂ under 90% in ARDS.[^2]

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

**ELSO's shorter version**: after optimal care, including a prone trial unless contraindicated, consider VV-ECMO for P/F <80, or pH <7.25 with PaCO₂ ≥60 (RR 35, Pplat ≤30).[^2]

**Why**: ECMO only buys time, so the one absolute VV contraindication is no expected recovery and no plan to decannulate; anticoagulation and bleeding drive most of the relative ones.[^2] The **RESP** score (VV)[^3] and **SAVE** score (VA)[^4] estimate survival; they inform the decision and do not make it.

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

**Why these settings**

- **Sweep**: ELSO suggests starting sweep and blood flow both near 2 L/min and titrating, because a rapid CO₂ fall is associated with neurological injury.[^2]
- **Anticoagulation**: ISTH guidance covers agent, dose and monitoring.[^5] Low-dose heparin was associated with less intracranial bleeding and lower mortality in a pooled analysis of mixed study designs.[^6]
- **VA oxygen**: SaO₂ 92 to 96% versus 97 to 100% made no difference to ICU-free days (300 patients).[^7]
- **VA weaning**: in 51 patients, all those weaned had aortic VTI ≥10 cm, LVEF >20 to 25% and lateral mitral S′ ≥6 cm/s at minimal flow.[^8]

## 5 · Troubleshooting & alarms {#troubleshooting-alarms toc="5 Troubleshooting"}

| Problem | Clue | Action |
| --- | --- | --- |
| **Access insufficiency** ("chatter") | Line shaking, P1 very negative, flow falls at same RPM | ↓ RPM first, then check cannula position/kink, IAP, tamponade, cough/agitation; volume with care |
| Low flow, normal P1 | High afterload / return obstruction | Check kink, clot, high SVR (VA), P3 high |
| **Hypoxaemia on VV** | — | Check: post-oxy PaO₂ (membrane), recirculation, flow vs native CO (high CO dilutes), Hb, FdO₂; ↑ flow, reposition, cool fever, β-blocker for very high CO (net effect hard to predict) |
| **Oxygenator failure** | Post-oxy PaO₂ <150–200 on FdO₂ 1.0, ↑ΔP, ↑ D-dimer/haemolysis, visible clot | Plan elective change-out |
| Rising PaCO₂ | Water condensation in fibres, sweep disconnected | Brief high-flow "sigh" of sweep; check gas line |
| **Differential (north–south / Harlequin) hypoxia** (peripheral VA) | Low right-radial SpO₂ with good femoral SpO₂ — native LV ejects poorly oxygenated blood to coronaries/brain | ↑ ventilator FiO₂/PEEP, ↑ ECMO flow, convert to **VAV** or central/axillary return |
| **LV distension** (VA) | Pulse pressure <10, closed AV, pulmonary oedema, smoke in LV | ↓ flow, inotrope, vasodilator, **vent**: Impella (ECPELLA), IABP, atrial septostomy, surgical vent |
| Air in circuit | Bubble detector | Clamp, stop pump, de-air, find source (pre-pump negative side) |
| Pump stop/power failure | — | Clamp return line (VA: prevent retrograde flow), hand crank |
{: noclass}

**Saturation falls as VV flow rises** → think recirculation. Do not raise ventilator settings, or convert VV to VA, just for a low saturation.[^2]

::: figure dhypox narrow alt="Differential hypoxia: retrograde oxygenated ECMO flow meets poorly oxygenated LV output in the aorta"
Peripheral VA-ECMO with a recovering heart and bad lungs: the mixing zone decides what the brain receives.
<svg viewBox="0 0 420 330">
<defs><marker id="dh-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--red)"/></marker><marker id="dh-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--blue)"/></marker></defs>
<path d="M130,200 L130,100 Q130,45 195,45 Q260,45 260,100 L260,300" fill="none" stroke="var(--line)" stroke-width="30"/>
<circle cx="115" cy="235" r="40" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="2"/>
<line x1="165" y1="45" x2="145" y2="10" stroke="var(--line)" stroke-width="12"/>
<path d="M130,200 L130,110 Q132,66 172,52" fill="none" stroke="var(--blue)" stroke-width="5" marker-end="url(#dh-b)"/>
<path d="M260,295 L260,110 Q258,66 220,52" fill="none" stroke="var(--red)" stroke-width="5" marker-end="url(#dh-r)"/>
<path d="M140,75 Q158,58 148,24" fill="none" stroke="var(--blue)" stroke-width="3" marker-end="url(#dh-b)"/>
<circle cx="196" cy="45" r="15" fill="var(--amber-l)" stroke="var(--amber)" stroke-width="3"/>
<text x="115" y="240" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">LV</text>
<text x="10" y="300" font-size="13" fill="var(--muted)">blood from sick lungs</text>
<text x="196" y="95" text-anchor="middle" font-size="13" fill="var(--ink)">mixing zone</text>
<text x="30" y="24" font-size="13" font-weight="700" fill="var(--ink)">right arm:</text>
<text x="30" y="42" font-size="13" font-weight="700" fill="var(--ink)">check here</text>
<text x="275" y="250" font-size="13" fill="var(--ink)">ECMO return</text>
<text x="275" y="268" font-size="13" fill="var(--muted)">(femoral artery)</text>
</svg>
:::

## 6 · Complications {#complications toc="6 Complications"}

| Phase · risk | Prevent → manage |
| --- | --- |
| == Insertion |
| Vessel injury, cardiac perforation; a misplaced dual-lumen cannula can be fatal[^2] | Ultrasound for access; live fluoroscopy or TEE for dual-lumen[^2] → stop, image, surgical help |
| **limb ischaemia** (VA without DPC), compartment syndrome | Prophylactic distal perfusion cannula: less limb ischaemia, mortality unchanged[^9] → check pulses and limb NIRS |
| == In use |
| **Bleeding** (cannula sites, GI, ICH) | Monitored anticoagulation → lower or hold it, source control, products |
| thrombosis/stroke; LV thrombus; HIT, acquired von Willebrand syndrome | Daily limb, neuro and circuit checks → non-heparin agent for HIT |
| **haemolysis** | Avoid high RPM and suction; trend free Hb → find the clot or obstruction |
| LV distension, pulmonary oedema; differential hypoxia | Daily echo, pulse pressure, right radial gases → see Troubleshooting |
| infection; AKI; neurological injury (ICH, hypoxic, rapid PaCO₂ change) | Line care, renal support, lower PaCO₂ gradually, neuro monitoring |
| == Circuit |
| Oxygenator thrombosis/failure; pump thrombosis (haemolysis, noise) | Watch ΔP, post-oxygenator PaO₂ → elective change-out |
| air embolism; tubing rupture | Guard the negative-pressure side → clamp, stop, de-air |
| cannula dislodgement/decannulation (catastrophic) | Secure, check at every turn → clamp, pressure, re-cannulate |
| gas exchange failure from condensation; heater failure | Sweep "sigh", spare heater → replace |
| == Removal |
| Bleeding, air embolism, deep vein thrombosis | Hold heparin ≥1 h, head-down for a jugular cannula, ultrasound for DVT after 24 h (VV guidance)[^2] |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Resource-intensive, needs specialist centre and team; complications common; no mortality benefit shown in AMI-CS.

| Evidence | Finding → take-home |
| --- | --- |
| == VV |
| **CESAR** (Peek, Lancet 2009; n=180) | Referral to ECMO centre ↓ death/severe disability at 6 months (37% vs 53%); only 75% of that arm got ECMO[^10] |
| **EOLIA** (Combes, NEJM 2018; n=249) | 60-day mortality 35% vs 46% (RR 0.76, p=0.09; 28% crossover)[^11] |
| IPD meta-analysis (Combes, ICM 2020) | 90-day mortality 36% vs 48%[^12] |
| **PRONECMO** (Schmidt, JAMA 2023), 94% COVID | Prone positioning on VV-ECMO did not shorten time to successful weaning[^13] |
| == VA in shock |
| **ECLS-SHOCK** (NEJM 2023), n=420 | 30-day death 47.8% vs 49.0%; more bleeding and vascular complications[^14] |
| **ECMO-CS** (Circulation 2023), n=117 | Composite endpoint not reduced; 39% of the conservative arm later had VA-ECMO[^15] |
| IPD meta-analysis (Zeymer, 2023), 4 trials | No reduction in 30-day death (OR 0.93)[^16] |
| 2025 ACC/AHA | Routine VA-ECMO in AMI-CS Class 3[^17] |
| **LEVOECMO** (JAMA 2026), n=205 | Levosimendan did not improve weaning; more ventricular arrhythmias[^18] |
| == **ECPR** |
| ARREST (Lancet 2020) | Survival 43% vs 7%, single-centre, stopped early[^19] |
| Prague OHCA (JAMA 2022) | 180-day good neuro 31.5% vs 22.0%, NS[^20] |
| INCEPTION (NEJM 2023) | 20% vs 16%, NS[^21] |
{: .fit}

So ECPR only in selected patients in high-performing systems (AHA/ERC 2025); it needs an organised system to choose patients.[^22]

**Unloading the LV**: routine early transseptal venting did not lower 30-day mortality (EARLY-UNLOAD, 116 patients).[^23] Impella with VA-ECMO was linked to lower mortality but more complications in a cohort study.[^24] In 24 patients, a balloon pump improved myocardial oxygen balance and a microaxial pump did not.[^25]

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - "VV-ECMO: patient still hypoxaemic despite full flow — why?" → recirculation, ECMO flow < native CO, oxygenator failure, low Hb.
> - "Where do you check oxygenation on peripheral VA?" → **right radial** (reflects blood reaching coronaries/brain).
> - "Oxygenation = blood flow; CO₂ = sweep." Say it.

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask How do you choose VV or VA?
Ask what has failed. Lungs alone with a working heart: VV. Heart, with or without lungs: VA. Right heart strain from hypoxia and hypercapnia usually improves on VV, so it is not by itself a reason for VA.[^2]
:::

::: ask How do you recognise recirculation, and what do you do?
Drainage blood looks bright and pre-oxygenator saturation is high while the patient stays desaturated, sometimes worse when flow is raised.[^2] Image the cannulae, move the tips apart or change configuration, and use the lowest flow that gives adequate delivery.
:::

::: ask Day 2 on VA-ECMO: the pulse pressure has gone and the lungs are filling. Why, and what next?
Retrograde flow has raised LV afterload and the aortic valve is not opening. Lower flow if perfusion allows, add an inotrope, vent if still distended. Routine early venting did not lower mortality.[^23]
:::

::: ask How do you wean VA-ECMO?
Once the cause is treated and pulsatility is back, reduce flow to about 1 to 1.5 L/min under echo and watch blood pressure, VTI and ventricular function.[^8] Levosimendan did not speed weaning in a trial.[^18]
:::

::: ask Does ECMO improve survival in cardiac arrest?
Unsettled. One small single-centre trial was strongly positive, two larger ones were not significant.[^19][^20][^21] Offer it only to selected patients where a trained system can deliver it quickly.
:::

::: ask A VV patient reads SaO₂ 82% with normal lactate. Do you act?
Check delivery, not saturation alone. ELSO expects about 80 to 90% on VV and judges adequacy by tissue perfusion.[^2]
:::

## References {#refs toc="Refs"}

::: refs
Grasselli G et al. ESICM guidelines on acute respiratory distress syndrome. Intensive Care Med 2023;49:727-59. PMID 37326646. [doi:10.1007/s00134-023-07050-7](https://doi.org/10.1007/s00134-023-07050-7)
Tonna JE et al. Management of adult patients supported with venovenous ECMO: guideline from ELSO. ASAIO J 2021;67:601-10. PMID 33965970. [doi:10.1097/MAT.0000000000001432](https://doi.org/10.1097/MAT.0000000000001432)
Schmidt M et al. The RESP score: predicting survival after ECMO for respiratory failure. Am J Respir Crit Care Med 2014;189:1374-82. PMID 24693864. [doi:10.1164/rccm.201311-2023OC](https://doi.org/10.1164/rccm.201311-2023OC)
Schmidt M et al. The SAVE score: predicting survival after veno-arterial ECMO. Eur Heart J 2015;36:2246-56. PMID 26033984. [doi:10.1093/eurheartj/ehv194](https://doi.org/10.1093/eurheartj/ehv194)
Helms J et al. Anticoagulation in adult patients supported with ECMO: guidance from the ISTH SSC. J Thromb Haemost 2023;21:373-96. PMID 36700496. [doi:10.1016/j.jtha.2022.11.014](https://doi.org/10.1016/j.jtha.2022.11.014)
Ng WW et al. Low-dose vs standard-dose unfractionated heparin for ECMO: meta-analysis. Res Pract Thromb Haemost 2026;10:102732. PMID 41552749. [doi:10.1016/j.rpth.2025.102732](https://doi.org/10.1016/j.rpth.2025.102732)
Burrell A et al. Conservative or liberal oxygen targets on venoarterial ECMO (BLENDER). Intensive Care Med 2024;50:1470-83. PMID 39162827. [doi:10.1007/s00134-024-07564-8](https://doi.org/10.1007/s00134-024-07564-8)
Aissaoui N et al. Predictors of successful ECMO weaning after assistance for refractory cardiogenic shock. Intensive Care Med 2011;37:1738-45. PMID 21965097. [doi:10.1007/s00134-011-2358-2](https://doi.org/10.1007/s00134-011-2358-2)
Marbach JA et al. Strategies to reduce limb ischemia in peripheral venoarterial ECMO: meta-analysis. Int J Cardiol 2022;361:77-84. PMID 35523371. [doi:10.1016/j.ijcard.2022.04.084](https://doi.org/10.1016/j.ijcard.2022.04.084)
Peek GJ et al. CESAR trial. Lancet 2009;374:1351-63. PMID 19762075. [doi:10.1016/S0140-6736(09)61069-2](https://doi.org/10.1016/S0140-6736%2809%2961069-2)
Combes A et al. ECMO for severe acute respiratory distress syndrome (EOLIA). N Engl J Med 2018;378:1965-75. PMID 29791822. [doi:10.1056/NEJMoa1800385](https://doi.org/10.1056/NEJMoa1800385)
Combes A et al. ECMO for severe ARDS: individual patient data meta-analysis. Intensive Care Med 2020;46:2048-57. PMID 33021684. [doi:10.1007/s00134-020-06248-3](https://doi.org/10.1007/s00134-020-06248-3)
Schmidt M et al. Prone positioning during ECMO in severe ARDS (PRONECMO). JAMA 2023;330:2343-53. PMID 38038395. [doi:10.1001/jama.2023.24491](https://doi.org/10.1001/jama.2023.24491)
Thiele H et al. Extracorporeal life support in infarct-related cardiogenic shock (ECLS-SHOCK). N Engl J Med 2023;389:1286-97. PMID 37634145. [doi:10.1056/NEJMoa2307227](https://doi.org/10.1056/NEJMoa2307227)
Ostadal P et al. ECMO in the therapy of cardiogenic shock (ECMO-CS). Circulation 2023;147:454-64. PMID 36335478. [doi:10.1161/CIRCULATIONAHA.122.062949](https://doi.org/10.1161/CIRCULATIONAHA.122.062949)
Zeymer U et al. Venoarterial ECMO in infarct-related cardiogenic shock: individual patient data meta-analysis. Lancet 2023;402:1338-46. PMID 37643628. [doi:10.1016/S0140-6736(23)01607-0](https://doi.org/10.1016/S0140-6736%2823%2901607-0)
Rao SV et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI guideline for the management of patients with acute coronary syndromes. Circulation 2025;151:e771-e862. PMID 40014670. [doi:10.1161/CIR.0000000000001309](https://doi.org/10.1161/CIR.0000000000001309)
Combes A et al. Levosimendan to facilitate weaning from ECMO (LEVOECMO). JAMA 2026;335:60-9. PMID 41324946. [doi:10.1001/jama.2025.19843](https://doi.org/10.1001/jama.2025.19843)
Yannopoulos D et al. ARREST trial. Lancet 2020;396:1807-16. PMID 33197396. [doi:10.1016/S0140-6736(20)32338-2](https://doi.org/10.1016/S0140-6736%2820%2932338-2)
Belohlavek J et al. Prague OHCA trial. JAMA 2022;327:737-47. PMID 35191923. [doi:10.1001/jama.2022.1025](https://doi.org/10.1001/jama.2022.1025)
Suverein MM et al. Early extracorporeal CPR for refractory out-of-hospital cardiac arrest (INCEPTION). N Engl J Med 2023;388:299-309. PMID 36720132. [doi:10.1056/NEJMoa2204511](https://doi.org/10.1056/NEJMoa2204511)
Dezfulian C et al. Part 4: Systems of care. 2025 AHA guidelines for CPR and emergency cardiovascular care. Circulation 2025;152:S353-84. PMID 41122886. [doi:10.1161/CIR.0000000000001378](https://doi.org/10.1161/CIR.0000000000001378)
Kim MC et al. Early left ventricular unloading after venoarterial ECMO (EARLY-UNLOAD). Circulation 2023;148:1570-81. PMID 37850383. [doi:10.1161/CIRCULATIONAHA.123.066179](https://doi.org/10.1161/CIRCULATIONAHA.123.066179)
Schrage B et al. Left ventricular unloading is associated with lower mortality in cardiogenic shock treated with venoarterial ECMO. Circulation 2020;142:2095-106. PMID 33032450. [doi:10.1161/CIRCULATIONAHA.120.048792](https://doi.org/10.1161/CIRCULATIONAHA.120.048792)
Ezad SM et al. Impella or intra-aortic balloon counterpulsation during venoarterial ECMO (HERACLES). Circ Cardiovasc Interv 2026. PMID 42966011. [doi:10.1161/CIRCINTERVENTIONS.126.017625](https://doi.org/10.1161/CIRCINTERVENTIONS.126.017625)
:::
