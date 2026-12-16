<!-- hcm-bundle: cardiogenic-shock-mcs | uid: z2c2asm5 | rev: 0 | dialect: 1 -->
---
title: "Cardiogenic Shock and Mechanical Circulatory Support"
h1: "🫀 Cardiogenic Shock and Mechanical Circulatory Support"
subtitle: "Recognise, stage, phenotype and treat cardiogenic shock: vasoactive drugs, IABP, Impella, TandemHeart, VA-ECMO, RV devices, weaning and the trial evidence"
system: "Cardiology"
subtopic: "Cardiogenic Shock"
chips: ["SCAI A to E", "CPO 0.6 W", "PAPi", "Culprit-only PCI", "Impella CP", "VA-ECMO", "LV unloading"]
footer: "Sources: 2025 ACC cardiogenic shock guidance, 2025 ACC/AHA ACS guideline, 2026 ESC heart failure guideline, 2026 EAPCI/ACVC MCS consensus, SCAI 2022 and the trials listed under Sources. Retrieved 2026-12-13. · Educational summary, confirm with local protocol."
---

## Concept and physiology {#overview toc="Overview"}

> [!pearl] **In 30 seconds:** Cardiogenic shock is a cardiac disorder that causes sustained tissue hypoperfusion, whatever the blood pressure.[^1] **Stage** it (SCAI A to E), **phenotype** the failing ventricle, **treat the cause** (culprit artery first in infarction), support with norepinephrine and an inotrope, and escalate to a device early only when the patient, phenotype and exit strategy fit.

The downward spiral:

1. Contractility falls, so stroke volume and cardiac output fall.
2. Arterial pressure falls, so coronary perfusion falls and ischaemia spreads.
3. Sympathetic and renin-angiotensin responses raise afterload, heart rate and myocardial oxygen demand.
4. Filling pressures rise, causing pulmonary oedema, hypoxaemia and venous congestion of kidney and liver.
5. Prolonged hypoperfusion triggers inflammation and vasoplegia, adding a distributive component.

Each treatment breaks a different link: revascularisation restores contractility, vasoactive drugs restore pressure and flow at a metabolic cost, and mechanical circulatory support (MCS) adds flow without adding catecholamine load.

## Definition and SCAI staging {#diagnosis toc="Diagnosis"}

### Bedside definition

| Component | Criteria |
| --- | --- |
| Hypotension | SBP below 90 mmHg, or MAP below 60 mmHg, or a fall of more than 30 mmHg from baseline, for over 30 minutes[^1] |
| Hypoperfusion | Altered mentation, cold clammy skin, capillary refill over 2 s, urine output below 30 mL/h, lactate above 2 mmol/L[^1] |
| Organ injury | ALT above 200 U/L or 3 times normal, creatinine twice normal or more, pH below 7.2[^1] |
| Haemodynamic | Cardiac index below 2.2 L/min/m² with PCWP above 15 mmHg[^2] |

> [!warn] **Normotensive shock is still shock.** A patient with a normal blood pressure held up by vasoconstriction, with rising lactate, a narrow pulse pressure (below 25% of SBP) and falling urine output, needs the same urgency.[^1]

### SCAI SHOCK stages

| Stage | Meaning | Key features | Mortality in validation studies |
| --- | --- | --- | --- |
| A, At risk | Large infarct or heart failure, no shock | Warm, normal lactate, normotensive | 0 to 3.6% |
| B, Beginning | Hypotension or tachycardia without hypoperfusion | Raised JVP, warm, normal lactate | 0 to 33.9% |
| C, Classic | Hypoperfusion needing more than volume | Cold, mottled, lactate 2 mmol/L or more, CI below 2.2 | 12.4 to 53.9% |
| D, Deteriorating | Failing initial therapy | Rising lactate, more or higher-dose vasopressors, or a device added | 24.0 to 66.9% |
| E, Extremis | Actual or impending circulatory collapse | Lactate 8 mmol/L or more, pH below 7.2, CPR or bolus vasopressors | 42.0 to 77.4% |

Stages and ranges come from the SCAI 2022 update and its validation studies.[^2][^3] The **arrest modifier (A)** marks cardiac arrest with coma and possible anoxic brain injury.[^2] Re-stage every few hours: the trajectory matters more than the first stage.

## Causes and phenotypes {#causes toc="Causes"}

::: grid g2
::: card red
#### Infarct related

- Large left ventricular infarction
- Right ventricular infarction
- Papillary muscle rupture, ventricular septal rupture, free-wall rupture
:::

::: card blue
#### Not infarct related

- Acute on chronic heart failure (heart failure shock)
- Myocarditis, stress (Takotsubo) and peripartum cardiomyopathy
- Arrhythmia, acute valve failure, post-cardiotomy
- Massive pulmonary embolism, tamponade
- β-blocker or calcium-channel blocker poisoning
:::
:::

| Phenotype | RAP | PCWP | Typical picture |
| --- | --- | --- | --- |
| LV dominant | Normal or low | Above 15 mmHg | Pulmonary oedema, anterior infarct |
| RV dominant | Above 15 mmHg | Normal | Raised JVP, clear lungs, inferior infarct |
| Biventricular | High | High | Oedema and venous congestion together |
| Cardiogenic-vasoplegic | Variable | Variable | Warm periphery, low SVR, after long shock or with sepsis |

The RAP and PCWP cut-offs follow the ACC guidance.[^1] Clinically, cold and wet is the classic profile; cold and dry and warm and wet also occur, so lung signs alone do not exclude shock.

## Haemodynamic assessment {#haemo toc="Haemodynamics"}

Echocardiography first: ventricular size and function, valves, effusion, mechanical complications, LVOT obstruction and LVOT velocity time integral. A pulmonary artery catheter is recommended in the ACC guidance for diagnosis and for guiding therapy.[^1]

::: formula
CI = cardiac output / body surface area
CPO (W) = MAP × cardiac output / 451
PAPi = (PA systolic − PA diastolic) / RAP
SVR (dyn·s/cm⁵) = 80 × (MAP − RAP) / cardiac output
:::

| Index | Threshold | What it tells you |
| --- | --- | --- |
| Cardiac index | Below 2.2 L/min/m² | Low flow[^2] |
| Cardiac power output | 0.6 W or less | Strongest haemodynamic correlate of in-hospital death[^10] |
| PAPi | Below 0.9 in infarct shock; below 1.85 before LVAD | RV failure; most useful when RAP is above 10 mmHg and PA systolic is 50 mmHg or less[^1] |
| RAP/PCWP ratio | Above 0.6 | RV involvement and higher mortality[^1] |

### Worked example

MAP 62 mmHg, cardiac output 3.2 L/min, BSA 1.8 m², RAP 14 mmHg, PCWP 24 mmHg, PA 42/24 mmHg.

- CI = 3.2 / 1.8 = 1.78 L/min/m²
- CPO = 62 × 3.2 / 451 = 0.44 W
- PAPi = (42 − 24) / 14 = 1.29
- RAP/PCWP = 14 / 24 = 0.58
- SVR = 80 × (62 − 14) / 3.2 = 1200

Reading: low flow and low power with a high wedge and preserved RV indices. This is **LV-dominant** shock, so a left-sided device is logical if escalation is needed.

## First hour in the ICU {#initial toc="First hour"}

::: steps
- **Call the shock team** Cardiology, cardiac surgery, critical care and perfusion decide together.
- **ECG, echo, lactate** Find STEMI, mechanical complications, tamponade and the failing ventricle.
- **Treat the cause** Emergency revascularisation, cardioversion, pacing, drainage, surgery or reperfusion of pulmonary embolism.
- **Restore pressure and flow** Norepinephrine to a MAP of about 65 mmHg, then an inotrope if flow stays low.
- **Support lungs and kidneys** Oxygen, non-invasive or invasive ventilation, diuretic once perfused, dialysis when indicated.
- **Reassess within hours** Lactate, urine, mentation, haemodynamics and SCAI stage decide escalation or transfer.
:::

### Revascularisation

- Emergency revascularisation of the culprit artery is **Class 1** in acute coronary syndrome with shock, whatever the time since symptom onset.[^6]
- Treat the **culprit lesion only** at the index procedure; routine non-culprit PCI in shock is Class 3 (harm).[^6][^9]

### Ventilation, fluids and supportive care

- Positive pressure lowers LV afterload and work of breathing, but lowers RV preload and raises RV afterload. Run a vasopressor before induction and use a haemodynamically stable agent.
- Give small fluid boluses only for proven under-filling, such as RV infarction with low filling pressures; stop if RAP rises without a rise in output.
- Correct potassium, magnesium, acidosis and glucose; restore sinus rhythm when an arrhythmia limits output.

## Vasopressors and inotropes {#drugs toc="Drugs"}

Use the lowest dose for the shortest time.[^1]

| Drug | Dose | Role | Watch for |
| --- | --- | --- | --- |
| Norepinephrine | 0.05 to 1 mcg/kg/min | First-choice vasopressor | Afterload, arrhythmia |
| Vasopressin | 0.01 to 0.04 U/min | Catecholamine sparing; useful with RV failure or vasoplegia | Ischaemia of gut and digits |
| Epinephrine | 0.01 to 0.5 mcg/kg/min | Rescue, arrest | Lactic acidosis, tachycardia |
| Dopamine | 2 to 20 mcg/kg/min | Not preferred | Arrhythmia |
| Dobutamine | 2 to 10 mcg/kg/min | Inotrope | Hypotension, tachyarrhythmia |
| Milrinone | 0.125 to 0.5 mcg/kg/min | Inodilator, lowers pulmonary resistance | Hypotension, accumulates in kidney injury |
| Levosimendan | 0.05 to 0.2 mcg/kg/min | Calcium sensitiser, long-acting metabolite | Hypotension |
| Nitroglycerin | 25 to 200 mcg/min | Vasodilator when pressure allows | Hypotension, RV infarction |

Dose ranges follow the ACC guidance.[^1]

- **Norepinephrine over dopamine:** SOAP II found more arrhythmias with dopamine, and higher 28-day mortality in its cardiogenic shock subgroup.[^11]
- **Norepinephrine over epinephrine:** OptimaCC found refractory shock in 37% with epinephrine and 7% with norepinephrine.[^12]
- **Milrinone or dobutamine:** DOREMI found no significant difference; choose by heart rate, blood pressure, pulmonary pressure and renal function.[^13]
- Single-agent phenylephrine is discouraged.[^1] The main exception is LVOT obstruction.

## Special situations {#special toc="Special cases"}

| Situation | Clue | What changes |
| --- | --- | --- |
| RV infarction | Inferior STEMI, raised JVP, clear lungs, ST elevation in V4R | Early reperfusion, cautious fluid, no nitrates or diuretics while under-filled, keep AV synchrony |
| Papillary muscle rupture | Sudden pulmonary oedema, acute MR, often posteromedial | Urgent surgery; vasodilator or balloon pump as bridge |
| Ventricular septal rupture | New harsh pansystolic murmur, oxygen step-up from RA to PA | Surgical or device closure; temporary support as bridge |
| Free-wall rupture | Sudden tamponade or PEA | Emergency surgery |
| LVOT obstruction | Takotsubo or hypertrophy, shock worsens on inotropes | Stop inotropes, give fluid, use vasopressin or phenylephrine, cautious β-blocker, no balloon pump |
| Acute severe aortic regurgitation | Endocarditis or dissection, wide-open valve on echo | Balloon pump contraindicated; urgent surgery |
| Severe aortic stenosis | Low-output shock with calcified valve | Balloon valvuloplasty or valve replacement |
| Fulminant myocarditis | Young patient, viral prodrome, arrhythmia | Early transfer to a biopsy and MCS capable centre[^4] |
| β-blocker or calcium-channel blocker poisoning | Bradycardia, hypotension, ingestion history | Calcium, high-dose insulin with glucose, vasopressors, VA-ECMO if refractory |

## Mechanical circulatory support devices {#devices toc="Devices"}

| Device | Circuit | Flow | Size | Supports | Effect on LV |
| --- | --- | --- | --- | --- | --- |
| IABP | Balloon in descending aorta | 0.5 to 1 L/min | 7 to 8 Fr | LV, modest | Lowers afterload slightly, raises diastolic pressure |
| Impella CP | LV to ascending aorta | 3.7 to 4.0 L/min | 14 Fr | LV | Unloads |
| Impella 5.5 | LV to aorta, surgical axillary | About 5.5 L/min | 21 Fr pump | LV | Unloads more |
| TandemHeart | Left atrium (transseptal) to femoral artery | Up to 4 to 5 L/min | 21 Fr venous, 15 to 19 Fr arterial | LV | Unloads |
| VA-ECMO | Right atrium to aorta through an oxygenator | 3 to 7 L/min | 17 to 24 Fr venous, 15 to 21 Fr arterial | Both ventricles and lungs | Raises afterload |
| Impella RP | IVC to pulmonary artery | About 4 L/min | 22 Fr pump | RV | Raises LV preload |

Flows and sizes are typical published values and vary with model and cannula.[^25][^26]

::: tabs mcs
::: tab iabp on "IABP"
**How it works:** the balloon inflates in diastole and deflates just before systole (counterpulsation). Diastolic augmentation improves coronary perfusion; deflation lowers afterload.

- **Timing:** inflate at the dicrotic notch (aortic valve closure); deflate just before the aortic valve opens.
- **Harmful errors:** early inflation and late deflation both obstruct ejection. Late inflation and early deflation waste augmentation.
- **Position:** tip 1 to 2 cm distal to the left subclavian artery; check the chest radiograph, left radial pulse and urine output.[^27]
- **Contraindications:** significant aortic regurgitation, aortic dissection or aneurysm, severe peripheral arterial disease.
- **Current place:** not for routine use in infarct shock; a bridge for mechanical complications or acute mitral regurgitation.
:::

::: tab impella "Impella"
**How it works:** a catheter-mounted axial pump across the aortic valve draws blood from the LV and ejects it into the aorta, unloading the ventricle independent of rhythm. It needs adequate RV output to fill.

- **Position:** inlet about 3.5 cm below the aortic annulus for the CP, about 5 cm for the 5.5; confirm by echo.[^24]
- **Console:** set by performance level (P-level); avoid running below P2 because blood flows back into the LV.[^28]
- **Suction alarm:** check position, preload, RV function and thrombus; lower the P-level while you find the cause.[^24]
- **Haemolysis:** dark urine and rising LDH; plasma-free haemoglobin above 40 mg/dL needs action.[^28]
- **Contraindications:** LV thrombus, mechanical aortic valve, severe aortic stenosis or regurgitation, severe peripheral arterial disease, inability to anticoagulate.
:::

::: tab ecmo "VA-ECMO"
**How it works:** a drainage cannula takes venous blood from the right atrium, a centrifugal pump drives it through a membrane oxygenator, and it returns to the arterial tree (femoral in peripheral ECMO).

- **Blood flow** sets circulatory support. **Sweep gas flow** sets CO2 removal. **Oxygen fraction of the sweep** sets circuit oxygenation.
- **Sample from the right radial artery**, which best reflects what the heart and brain receive.
- **Watch pulsatility and the aortic valve:** a flat arterial trace and a closed valve mean the LV is not ejecting.
- **Distal perfusion cannula** in the superficial femoral artery reduces limb ischaemia.
- **Contraindications:** significant aortic regurgitation, aortic dissection, severe peripheral arterial disease (for femoral access), irreversible brain or organ injury, no exit strategy.
:::

::: tab tandem "TandemHeart"
**How it works:** a venous cannula crosses the interatrial septum into the left atrium; an external centrifugal pump returns blood to the femoral artery.

- Unloads the LV without crossing the aortic valve, so it remains an option in severe aortic stenosis.
- Needs transseptal expertise; cannula migration into the right atrium causes sudden desaturation.
- **Avoid with:** ventricular septal defect, significant aortic regurgitation, left atrial thrombus.
:::

::: tab rv "RV support"
- **Impella RP:** percutaneous axial pump from the inferior vena cava to the pulmonary artery.
- **ProtekDuo:** dual-lumen internal jugular cannula draining the right atrium and returning to the pulmonary artery; an oxygenator can be added.
- **Surgical RVAD:** after cardiotomy or LVAD implantation.
- **VA-ECMO:** when RV failure comes with severe hypoxaemia or LV failure.
- A right-sided pump pushes more blood into the lungs, so watch for pulmonary oedema if the LV is also weak.
:::
:::

## Choosing and timing a device {#select toc="Selection"}

Ask four questions: is the cause reversible, which chamber has failed, are the lungs failing, and what is the exit (recovery, durable LVAD, transplant or none)?

::: algo
- Shock persisting on norepinephrine and an inotrope => Shock team now; transfer early if the centre lacks MCS
- STEMI, LV dominant, not comatose after arrest, no RV failure or mechanical complication => Microaxial flow pump
- Biventricular failure, severe hypoxaemia or refractory arrest => VA-ECMO, with LV venting when the LV distends
- RV dominant shock with adequate oxygenation => Right-sided pump; treat pulmonary vascular resistance
- Mechanical complication of infarction => Temporary support as a bridge to surgery
- Advanced heart failure, candidate for LVAD or transplant => Temporary support as a bridge, chosen by the failing chamber
- Irreversible brain injury, futile organ failure or no exit => Do not escalate; agree goals and palliative care
:::

- Delayed or bail-out support is associated with worse outcomes, so decide before multiorgan failure sets in.[^5]
- Factors against support include age above 75 years, severe neurological impairment, refractory organ dysfunction and mixed vasoplegic shock.[^5]
- Unselected use of temporary MCS in infarct shock is not recommended because of harm.[^4]

## ICU care on support {#care toc="Care on MCS"}

Major bleeding affects up to 60% of patients with infarct shock, and limb ischaemia is about 4 times more likely with temporary MCS.[^1]

### Daily bundle

- Limbs: pulses, Doppler, colour and temperature every hour; near-infrared spectroscopy where available.
- Blood: haemoglobin, platelets, fibrinogen, plasma-free haemoglobin, LDH, bilirubin and anticoagulation level.
- Position: cannula and catheter depth at the skin every shift; echo daily and after every move.
- Anticoagulation: heparin or bivalirudin by local protocol; look for heparin-induced thrombocytopenia if platelets fall.
- Brain: hourly pupils and neurological checks, especially on VA-ECMO.
- Drugs: review antimicrobial and sedative dosing, since the ECMO circuit sequesters lipophilic drugs.

### Troubleshooting

::: algo
- Cold, pale or pulseless limb => Check flow in the distal perfusion cannula, image the vessel, remove or re-site the device
- Low SpO2 in the right arm with pink legs on VA-ECMO => Differential hypoxaemia: optimise ventilator oxygen and PEEP, then move to VAV or a more proximal return
- Flat arterial trace, closed aortic valve, pulmonary oedema on VA-ECMO => LV distension: reduce flow if tolerated, add inotrope, vent the LV
- Suction alarm or falling Impella flow => Echo for position, volume, RV function and thrombus
- ECMO line chatter and falling flow => Drainage insufficiency: check hypovolaemia, tamponade, tension pneumothorax and cannula position
- Dark urine with rising plasma-free haemoglobin => Haemolysis: check position and circuit clot, reduce speed, replace the failing component
:::

**LV venting options:** microaxial pump (ECPELLA), balloon pump, atrial septostomy, left atrial cannula or surgical vent. Vent for signs of overload: in the EARLY-UNLOAD trial, routine early transseptal venting did not reduce death.[^20]

## Weaning and exit {#wean toc="Weaning"}

### Temporary percutaneous support

- Assess daily: haemodynamics, vasoactive need, volume status and recovery of the cause.[^1]
- Lower flow by about 0.5 to 1 L/min per step (about two Impella P-levels) every 2 to 4 hours, checking perfusion and echo at each step.[^1]
- Balloon pump: reduce the assist ratio from 1:1 to 1:2 and then 1:3, then remove.

### VA-ECMO

| Step | Criteria |
| --- | --- |
| Ready to try | Cause treated, pulsatile trace, MAP above 60 mmHg for 24 hours on little vasoactive support, organs recovering, PaO2/FiO2 above 100 |
| Flow reduction trial | Lower flow in steps with echo and haemodynamics, watching RV size |
| Likely to succeed | LVEF above 20 to 25%, aortic VTI 10 cm or more, mitral annulus systolic velocity 6 cm/s or more at minimal flow[^23] |
| Both ECMO and Impella in place | Remove ECMO first, keep the Impella to support the LV |

Levosimendan did not improve weaning success in the LEVOECMO trial.[^14] Survival is not the same as weaning, so keep following the patient after decannulation.

**Exit routes:** recovery, durable LVAD, heart transplant or planned withdrawal. Agree the route, review dates and stopping criteria with the family at the start.

## Evidence: drugs and revascularisation {#trials toc="Trials: drugs"}

::: trial
tag benefit: Benefit
t: SHOCK: early revascularisation
meta: Hochman et al. · NEJM 1999 · 302 patients
row: 30-day mortality 46.7% vs 56.0% (not significant); 6-month mortality 50.3% vs 63.1%.[^8]
take: Revascularise early.
:::

::: trial
tag benefit: Benefit
t: CULPRIT-SHOCK: culprit-only versus multivessel PCI
meta: Thiele et al. · NEJM 2017 · 706 randomised
row: Death or renal replacement at 30 days 45.9% vs 55.4%.[^9]
take: Culprit lesion only; stage the rest.
:::

::: trial
tag neutral: Neutral
t: DOREMI: milrinone versus dobutamine
meta: Mathew et al. · NEJM 2021 · 192 patients
row: Composite outcome 49% vs 54%; in-hospital death 37% vs 43%.[^13]
take: Neither inotrope is superior.
:::

::: trial
tag neutral: Neutral
t: LEVOECMO: levosimendan on VA-ECMO
meta: Combes et al. · JAMA 2026 · 205 patients
row: Successful weaning at day 30 was 68.3% in both groups.[^14]
take: No routine levosimendan to wean ECMO.
:::

## Evidence: mechanical support {#evid toc="Trials: MCS"}

::: trial
tag neutral: Neutral
t: IABP-SHOCK II: balloon pump in infarct shock
meta: Thiele et al. · NEJM 2012 · 600 patients
row: 30-day mortality 39.7% vs 41.3%.[^15]
take: No routine balloon pump.
:::

::: trial
tag neutral: Neutral
t: ALTSHOCK-2: early balloon pump in heart failure shock
meta: Morici et al. · JACC 2025 · 101 patients
row: Survival or bridge to heart replacement at 60 days 81% vs 75% (not significant).[^16]
take: Early balloon pump is not a default in heart failure shock.
:::

::: trial
tag neutral: Neutral
t: ECLS-SHOCK: early VA-ECMO in infarct shock
meta: Thiele et al. · NEJM 2023 · 417 analysed
row: 30-day mortality 47.8% vs 49.0%; moderate or severe bleeding 23.4% vs 9.6%; vascular complications 11.0% vs 3.8%. Only 5.8% of the ECMO arm had LV unloading.[^17]
take: No routine early VA-ECMO.
:::

::: trial
tag neutral: Neutral
t: ECMO-CS: immediate versus deferred VA-ECMO
meta: Ostadal et al. · Circulation 2023 · 117 patients
row: Composite outcome 63.8% vs 71.2%; death 50.0% vs 47.5%; 39% of the deferred group later needed ECMO.[^18]
take: Watchful escalation is acceptable with rescue available.
:::

::: trial
tag benefit: Benefit
t: DanGer Shock: Impella CP in STEMI shock
meta: Møller et al. · NEJM 2024 · 355 analysed
row: 180-day mortality 45.8% vs 58.5% (HR 0.74); safety events 24.0% vs 6.2%; renal replacement 41.9% vs 26.7%.[^21] At up to 10 years the hazard ratio was 0.70, with about 600 more days alive.[^7][^22]
take: Survival benefit in selected patients, paid for with complications.
:::

A pooled analysis of four trials (567 patients) found no 30-day benefit from early VA-ECMO (OR 0.93), with more major bleeding and limb ischaemia.[^19]

> [!warn] **DanGer Shock is narrow.** It enrolled STEMI shock with LVEF below 45% and lactate of 2.5 mmol/L or more, and excluded comatose survivors of out-of-hospital arrest, overt RV failure and mechanical complications.[^7][^21] Do not extend the result to those groups.

## Guideline positions {#guidelines toc="Guidelines"}

| Recommendation | Class | Guideline |
| --- | --- | --- |
| Emergency culprit revascularisation in shock | 1 | ACC/AHA 2025[^6] |
| Routine non-culprit PCI at the index procedure in shock | 3, harm | ACC/AHA 2025[^6] |
| Microaxial pump in selected STEMI with severe or refractory shock | 2a | ACC/AHA 2025[^6][^7] |
| Routine balloon pump or VA-ECMO in infarct shock | 3, no benefit | ACC/AHA 2025[^6][^7] |
| Multidisciplinary shock team to choose temporary MCS | I, C | ESC 2026[^4] |
| Microaxial pump: selected STEMI shock, LV dysfunction, no risk of hypoxic brain injury | IIa, B | ESC 2026[^4] |
| Temporary MCS in unselected infarct shock | III, B | ESC 2026[^4] |
| Balloon pump in unselected cardiogenic shock | III, B | ESC 2026[^4] |
| Temporary MCS for mechanical complications of infarction, as a bridge | IIa, C | ESC 2026[^4] |
| Temporary MCS in unstable heart failure, as a bridge | IIa, C | ESC 2026[^4] |

The 2026 EAPCI/ACVC consensus favours a microaxial pump for left-predominant STEMI shock with a reversible cause, advises against routine VA-ECMO, and reserves it for selected biventricular patients, particularly with respiratory failure.[^5]

## Bedside scenarios {#cases toc="Scenarios"}

::: grid g2
::: card teal
#### Anterior STEMI, cold and wet

Awake, lactate 5 mmol/L, BP 82/54, LVEF 25%, good RV. Open the culprit artery, start norepinephrine, and place a microaxial pump if the team has the expertise.
:::

::: card orange
#### Inferior STEMI, clear lungs

Hypotensive with raised JVP. Think RV infarction: reperfuse, give a cautious bolus, avoid nitrates, restore AV synchrony, add an inotrope.
:::

::: card red
#### Day 3 after infarct, sudden oedema

New murmur and collapse. Echo now for papillary or septal rupture; support as a bridge and call the surgeon.
:::

::: card purple
#### Fulminant myocarditis

Recurrent VT, biventricular failure, rising lactate. VA-ECMO, watch the aortic valve, vent the LV if it distends, and plan biopsy.
:::
:::

## One-liners {#oneliners toc="One-liners"}

- A normal blood pressure does not exclude shock.
- Stage, then re-stage.
- Phenotype before device.
- Culprit only in shock.
- Norepinephrine first; inotrope for low flow.
- Cardiac power combines pressure and flow.
- VA-ECMO supports the circulation but loads the LV.
- Sample the right arm on peripheral VA-ECMO.
- Every device needs an exit plan.

## Sources {#sources toc="Sources"}

::: refs
1. [Sinha SS et al. 2025 ACC concise clinical guidance: evaluation and management of cardiogenic shock. J Am Coll Cardiol 2025](https://www.inovanewsroom.org/wp-content/uploads/2025/06/Sinha-et-al-JACC-2025-ACC-Concise-Clinical-Guidance-on-Cardiogenic-Shock.pdf)
2. [Naidu SS et al. SCAI SHOCK stage classification expert consensus update, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC11308837)
3. [Optimal perfusion targets in cardiogenic shock. JACC Adv 2022, table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11198174)
4. [2026 ESC guidelines for the management of heart failure. Eur Heart J 2026](https://academic.oup.com/eurheartj/article/47/38/5346/8766302)
5. [EAPCI and ACVC clinical consensus statement on temporary MCS in cardiogenic shock. Eur Heart J 2026](https://doi.org/10.1093/eurheartj/ehag708)
6. [2025 ACC/AHA/ACEP/NAEMSP/SCAI guideline for acute coronary syndromes. J Am Coll Cardiol 2025](https://doi.org/10.1016/j.jacc.2024.11.009)
7. [ACC: cardiogenic shock and mechanical circulatory support, year in review 2025](https://www.acc.org/latest-in-cardiology/articles/2026/08/03/15/28/cardiogenic-shock-and-mechanical-circulatory-support)
8. [Hochman JS et al. SHOCK trial. N Engl J Med 1999](https://doi.org/10.1056/NEJM199908263410901)
9. [Thiele H et al. CULPRIT-SHOCK. N Engl J Med 2017](https://doi.org/10.1056/NEJMoa1710261)
10. [Fincke R et al. Cardiac power and mortality in the SHOCK registry. J Am Coll Cardiol 2004](https://core.ac.uk/download/475609554.pdf)
11. [De Backer D et al. SOAP II. N Engl J Med 2010](https://doi.org/10.1056/NEJMoa0907118)
12. [Levy B et al. OptimaCC. J Am Coll Cardiol 2018](https://doi.org/10.1016/j.jacc.2018.04.051)
13. [Mathew R et al. DOREMI. N Engl J Med 2021](https://doi.org/10.1056/NEJMoa2026845)
14. [Combes A et al. LEVOECMO. JAMA 2026](https://doi.org/10.1001/jama.2025.19843)
15. [Thiele H et al. IABP-SHOCK II. N Engl J Med 2012](https://doi.org/10.1056/NEJMoa1208410)
16. [ACC trial summary: ALTSHOCK-2](https://www.acc.org/Latest-in-Cardiology/Clinical-Trials/2025/03/28/02/34/altshock-2)
17. [Thiele H et al. ECLS-SHOCK. N Engl J Med 2023](https://doi.org/10.1056/NEJMoa2307227)
18. [Ostadal P et al. ECMO-CS. Circulation 2023](https://doi.org/10.1161/CIRCULATIONAHA.122.062949)
19. [Zeymer U et al. VA-ECMO individual patient data meta-analysis. Lancet 2023](https://doi.org/10.1016/S0140-6736%2823%2901607-0)
20. [EARLY-UNLOAD trial, one-year outcomes. Eur Heart J Acute Cardiovasc Care 2025](https://doi.org/10.1093/ehjacc/zuae150)
21. [Møller JE et al. DanGer Shock. N Engl J Med 2024](https://doi.org/10.1056/NEJMoa2312572)
22. [Møller JE et al. Long-term outcomes of DanGer Shock. N Engl J Med 2025](https://doi.org/10.1056/NEJMc2508284)
23. [Aissaoui N et al. Predictors of successful ECMO weaning. Intensive Care Med 2011](https://doi.org/10.1007/s00134-011-2358-2)
24. [ESC ACVC handbook: Impella troubleshooting](https://www.escardio.org/static-file/Escardio/Subspecialty/ACCA/Publications/ACVC%20Handbook%20MCS%202022/ESC-HandbookMCS-IMPELLA%20TROUBLESHOOTING%20AND%20RESUSCITATION.pdf)
25. [Temporary MCS device characteristics. J Clin Med 2019, table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6724052)
26. [Advanced percutaneous mechanical circulatory support devices for cardiogenic shock. Crit Care Med 2017, table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5640487/table/T1)
27. [Farkas J. Intra-aortic balloon pump, Internet Book of Critical Care](https://cmefix.emcrit.org/ibcc/iabp/)
28. [Farkas J. Impella, Internet Book of Critical Care](https://cmefix.emcrit.org/ibcc/impella/)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
