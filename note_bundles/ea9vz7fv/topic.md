<!-- hcm-bundle: acute-coronary-syndrome-icu | uid: ea9vz7fv | rev: 0 | dialect: 1 -->
---
title: "Acute Coronary Syndrome in the ICU: 2025 ACC/AHA guideline and the Fifth Universal Definition"
h1: "🫀 Acute Coronary Syndrome (ACS)"
subtitle: "DrNB / DM Critical Care · primary, secondary and procedure-related MI, occlusion ECG, reperfusion timelines, antithrombotics, shock, mechanical complications and the trials up to 2026"
system: "Cardiology"
subtopic: "Acute Coronary Syndromes"
chips: ["ACC/AHA 2025", "5th Universal Definition 2026", "FMC to device ≤90 min", "Fibrinolysis", "DAPT de-escalation", "Cardiogenic shock", "Mechanical complications"]
footer: "Sources: 2025 ACC/AHA/ACEP/NAEMSP/SCAI ACS guideline, Fifth Universal Definition of MI (2026), 2026 ESC heart failure guideline and the original trial reports listed under Sources; retrieved 2026-12-25 · Educational summary, confirm with local protocol."
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** ECG within 10 minutes. **STEMI under 12 h:** primary PCI with first medical contact to device ≤90 min (≤120 min if transferred); if that is impossible, fibrinolysis, then angiography at 2–24 h. **NSTE-ACS:** angiography within 2 h if unstable, within 24 h if high risk, before discharge otherwise. **Shock:** culprit vessel only, at any time from onset. MI is now classified as **primary, secondary or procedure-related**; the numbered types 1 to 5 are retired.[^1][^2]

- ACS covers unstable angina, NSTEMI and STEMI: acute coronary pathology, usually plaque rupture or erosion with thrombus.
- Occlusive thrombus gives transmural ischaemia and STEMI; subtotal or embolising thrombus gives NSTE-ACS.
- Necrosis spreads from subendocardium to epicardium over hours, so delay costs muscle.

::: grid g2
::: card teal
#### What is new since 2025

- One combined STEMI and NSTE-ACS guideline[^1]
- Complete revascularisation is Class 1 in stable patients
- Ticagrelor monotherapy from 1 month is Class 1
- Intracoronary imaging is Class 1 for left main and complex stenting
- Microaxial flow pump is Class 2a in selected STEMI shock
:::

::: card blue
#### What is new in 2026

- Fifth Universal Definition: numbered MI types removed[^2]
- MINOCA now means myocardial **injury** with non-obstructive coronary arteries[^2]
- SWITCH-SWEDEHEART: prasugrel and ticagrelor policies gave similar ischaemic outcomes[^12]
- DAPT-SHOCK-AMI: first P2Y12 strategy trial in infarct shock[^24]
:::
:::

## Defining MI: the 2026 classification {#definition toc="MI definition"}

- **Acute myocardial injury:** rise and/or fall in cardiac troponin with at least one value above the sex-specific 99th percentile upper reference limit.[^2]
- **Chronic myocardial injury:** two or more values above that limit in a stable clinical setting, explained by a condition that remodels the heart.[^2]
- **Myocardial infarction:** acute myocardial injury plus evidence of ischaemia (symptoms, new ischaemic ECG changes, pathological Q waves, acute coronary pathology, or new ischaemic-pattern wall motion loss).[^2]

| Class (2026) | What it means | Confirmed by | Replaces |
| --- | --- | --- | --- |
| Primary | Spontaneous acute coronary pathology: atherothrombosis, dissection, embolism, vasospasm; also stent thrombosis, restenosis or graft failure more than 30 days after the procedure | Coronary or cardiac imaging | Type 1, plus the coronary causes once called type 2 |
| Secondary | Oxygen supply–demand imbalance from another acute condition | Obstructive coronary disease without acute coronary pathology, or a new regional wall motion abnormality or loss of viable myocardium | Remaining type 2 |
| Procedure-related | Coronary complication within 30 days of any cardiac procedure | Angiographic complication or new imaging loss; **both** are needed if it arises during the procedure or in the setting of acute MI | Types 4a, 4b, 5 |

Type 3 is removed: a death from likely MI is classified by its setting or post-mortem findings.[^2]
{: .small}

::: figure mi-classes alt="Fifth Universal Definition pathway from acute myocardial injury to primary, secondary or procedure-related infarction"
Figure 1. From troponin rise to the 2026 MI class.[^2]
<svg viewBox="0 0 420 340">
<defs><marker id="m1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="10" width="380" height="60" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="30" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Acute myocardial injury</text>
<text x="210" y="46" font-size="12" fill="var(--ink)" text-anchor="middle">troponin rise and/or fall above the</text>
<text x="210" y="61" font-size="12" fill="var(--ink)" text-anchor="middle">sex-specific 99th percentile</text>
<path d="M210,70 L210,88" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m1)"/>
<rect x="20" y="88" width="380" height="45" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="108" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Symptoms or signs of ischaemia?</text>
<text x="210" y="124" font-size="12" fill="var(--ink)" text-anchor="middle">no: injury only, find the cause</text>
<path d="M82,133 L82,162" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m1)"/>
<path d="M210,133 L210,162" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m1)"/>
<path d="M338,133 L338,162" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m1)"/>
<rect x="20" y="162" width="124" height="168" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="82" y="198" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Primary</text>
<text x="82" y="214" font-size="12" fill="var(--ink)" text-anchor="middle">spontaneous</text>
<text x="82" y="230" font-size="12" fill="var(--ink)" text-anchor="middle">acute coronary</text>
<text x="82" y="244" font-size="12" fill="var(--ink)" text-anchor="middle">pathology</text>
<text x="82" y="260" font-size="12" fill="var(--ink)" text-anchor="middle"></text>
<text x="82" y="274" font-size="12" fill="var(--ink)" text-anchor="middle">atherothrombosis,</text>
<text x="82" y="290" font-size="12" fill="var(--ink)" text-anchor="middle">dissection, spasm,</text>
<text x="82" y="304" font-size="12" fill="var(--ink)" text-anchor="middle">embolism</text>
<rect x="148" y="162" width="124" height="168" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="206" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Secondary</text>
<text x="210" y="222" font-size="12" fill="var(--ink)" text-anchor="middle">another acute</text>
<text x="210" y="237" font-size="12" fill="var(--ink)" text-anchor="middle">condition</text>
<text x="210" y="252" font-size="12" fill="var(--ink)" text-anchor="middle"></text>
<text x="210" y="267" font-size="12" fill="var(--ink)" text-anchor="middle">supply–demand</text>
<text x="210" y="282" font-size="12" fill="var(--ink)" text-anchor="middle">imbalance,</text>
<text x="210" y="297" font-size="12" fill="var(--ink)" text-anchor="middle">imaging support</text>
<rect x="276" y="162" width="124" height="168" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="338" y="206" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Procedure</text>
<text x="338" y="222" font-size="12" fill="var(--ink)" text-anchor="middle">within 30 days</text>
<text x="338" y="237" font-size="12" fill="var(--ink)" text-anchor="middle">of a cardiac</text>
<text x="338" y="252" font-size="12" fill="var(--ink)" text-anchor="middle">procedure</text>
<text x="338" y="267" font-size="12" fill="var(--ink)" text-anchor="middle"></text>
<text x="338" y="282" font-size="12" fill="var(--ink)" text-anchor="middle">coronary</text>
<text x="338" y="297" font-size="12" fill="var(--ink)" text-anchor="middle">complication</text>
</svg>
:::

> [!info] **MINOCA is a working diagnosis.** No stenosis of 50% or more with a clinical picture of MI. Cardiac MRI within 2 weeks shows infarction in only 22–27%; myocarditis and takotsubo are common alternatives.[^2]

> [!warn] **Pitfall:** troponin above the 99th percentile in sepsis is acute myocardial injury, not MI, until ischaemia is shown and imaging supports it. Heparin and dual antiplatelets for a troponin number cause bleeding without benefit.

## ECG: find the occlusion {#ecg toc="ECG"}

| Leads | New ST elevation at the J point in 2 contiguous leads |
| --- | --- |
| All leads except V2–V3 | ≥1 mm |
| V2–V3, men aged 40 or older | ≥2 mm |
| V2–V3, men younger than 40 | ≥2.5 mm |
| V2–V3, women of any age | ≥1.5 mm |

These thresholds apply without left ventricular hypertrophy or left bundle branch block.[^2]
{: .small}

::: grid g2
::: card red
#### Occlusion without classic ST elevation

- **Posterior MI:** ST depression ≥1 mm in V1–V3 with a dominant R wave; confirm in V7–V9.
- **LBBB or paced rhythm:** concordant ST elevation ≥1 mm, ST depression ≥1 mm in V1–V3, or discordant ST elevation ≥5 mm (Sgarbossa); modified rule: discordant ST/S ratio of 0.25 or more in magnitude.
- **de Winter:** upsloping ST depression with tall symmetric T waves in V2–V5.
- **Hyperacute T waves:** broad, symmetric, out of proportion to the QRS.
- **Aslanger pattern** and the **South African flag sign.**
:::

::: card orange
#### High-risk, not yet occluded

- **Wellens:** biphasic or deeply inverted T waves in V2–V3 when pain-free, from critical proximal LAD disease.
- **ST elevation in aVR** with diffuse ST depression: left main or balanced three-vessel ischaemia.
- **Dynamic ST change** during pain.
- Repeat the ECG if the first is non-diagnostic and pain continues.
:::
:::

- Up to 1 in 4 patients managed as NSTEMI have an acutely occluded culprit artery.[^2]
- New LBBB in an asymptomatic patient is not a STEMI equivalent.[^1]

| Territory | ST elevation | Usual artery | Watch for |
| --- | --- | --- | --- |
| Anterior | V1–V4 | LAD | LV failure, shock, septal rupture, infranodal block |
| Lateral | I, aVL, V5–V6 | Circumflex or diagonal | Electrically subtle |
| Inferior | II, III, aVF | Right coronary, less often circumflex | RV infarction, nodal AV block |
| Right ventricle | V4R (V3R–V6R) | Proximal right coronary | Preload dependence |
| Posterior | V7–V9 | Circumflex or right coronary | Missed occlusion, papillary muscle rupture |

## Work-up in the ICU {#workup toc="Work-up"}

- **Troponin:** measure at once; repeat at 1–2 h with a high-sensitivity assay or at 3–6 h with a conventional assay.[^1] In STEMI, activate the cath lab without waiting; about 1 in 6 early STEMI samples are still below the 99th percentile.[^2]
- **Echo:** wall motion, LVEF, right ventricle, effusion, new regurgitation or septal defect.
- **Bloods:** haemoglobin, creatinine, potassium, magnesium, glucose, lactate, lipids, coagulation.
- **Aortic dissection check** before any fibrinolytic or anticoagulant: tearing pain, pulse deficit, new aortic regurgitation, wide mediastinum.

::: algo
- **Raised troponin in a septic patient**No ischaemic symptoms or ECG change => **Acute myocardial injury**Treat sepsis, echo, trend troponin. No antithrombotic loading.
- **Raised troponin with rapid AF and ST depression**ST change resolves after rate control => **Possible secondary MI**Treat the trigger; image the coronaries or myocardium after recovery.
- **Raised troponin with persistent regional ST change**Not explained by the acute illness => **Primary MI likely**Urgent angiography with cardiology; weigh bleeding and transfer risk.
:::

- ST elevation is common and less specific in critically ill patients, and sedation hides symptoms, so a serial troponin pattern and echo carry more weight.[^2]

| Killip class | Findings | Original in-hospital mortality (1967) |
| --- | --- | --- |
| I | No heart failure | 6% |
| II | Basal crackles, S3 or raised JVP | 17% |
| III | Pulmonary oedema | 38% |
| IV | Cardiogenic shock | 81% |

## STEMI reperfusion {#stemi toc="STEMI"}

::: figure stemi-flow alt="STEMI reperfusion flowchart: primary PCI within time targets, otherwise fibrinolysis followed by rescue PCI or routine angiography"
Figure 2. STEMI reperfusion pathway.[^1]
<svg viewBox="0 0 420 470">
<defs><marker id="m2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="10" width="380" height="45" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="30" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">STEMI, onset under 12 h</text>
<text x="210" y="46" font-size="12" fill="var(--ink)" text-anchor="middle">ECG within 10 min of first medical contact</text>
<path d="M210,55 L210,75" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m2)"/>
<rect x="20" y="75" width="380" height="45" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="95" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">PCI possible within 120 min of contact?</text>
<text x="210" y="111" font-size="12" fill="var(--ink)" text-anchor="middle">shock: angiography whatever the delay</text>
<path d="M110,120 L110,162" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m2)"/>
<text x="78" y="146" font-size="12" font-weight="700" fill="var(--muted)" text-anchor="middle">Yes</text>
<path d="M310,120 L310,162" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m2)"/>
<text x="340" y="146" font-size="12" font-weight="700" fill="var(--muted)" text-anchor="middle">No</text>
<rect x="20" y="162" width="180" height="75" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="110" y="182" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">Primary PCI</text>
<text x="110" y="198" font-size="12" fill="var(--ink)" text-anchor="middle">≤90 min on site</text>
<text x="110" y="213" font-size="12" fill="var(--ink)" text-anchor="middle">≤120 min if transferred</text>
<text x="110" y="228" font-size="12" fill="var(--ink)" text-anchor="middle">radial access</text>
<rect x="220" y="162" width="180" height="75" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="310" y="182" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Fibrinolysis</text>
<text x="310" y="198" font-size="12" fill="var(--ink)" text-anchor="middle">no contraindication</text>
<text x="310" y="213" font-size="12" fill="var(--ink)" text-anchor="middle">transfer at once</text>
<text x="310" y="228" font-size="12" fill="var(--ink)" text-anchor="middle">to a PCI centre</text>
<path d="M310,237 L310,257" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m2)"/>
<rect x="220" y="257" width="180" height="45" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="310" y="277" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">ECG at 60–90 min</text>
<text x="310" y="293" font-size="12" fill="var(--ink)" text-anchor="middle">ST resolution?</text>
<path d="M270,302 L270,324 L110,324 L110,346" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m2)"/>
<path d="M335,302 L335,346" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#m2)"/>
<text x="190" y="318" font-size="12" font-weight="700" fill="var(--muted)" text-anchor="middle">Failed</text>
<text x="368" y="328" font-size="12" font-weight="700" fill="var(--muted)" text-anchor="middle">Success</text>
<rect x="20" y="346" width="180" height="60" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="110" y="366" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Rescue PCI now</text>
<text x="110" y="382" font-size="12" fill="var(--ink)" text-anchor="middle">do not repeat</text>
<text x="110" y="397" font-size="12" fill="var(--ink)" text-anchor="middle">the lytic</text>
<rect x="220" y="346" width="180" height="60" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="310" y="366" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">Angiography</text>
<text x="310" y="382" font-size="12" fill="var(--ink)" text-anchor="middle">2–24 h after</text>
<text x="310" y="397" font-size="12" fill="var(--ink)" text-anchor="middle">successful lysis</text>
<rect x="20" y="420" width="380" height="40" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="445" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Stable multivessel disease: complete revascularisation</text>
</svg>
:::

| Situation | Action | Class |
| --- | --- | --- |
| Onset under 12 h | Primary PCI: first medical contact to device ≤90 min, ≤120 min if transferred | 1 |
| Onset under 12 h, expected PCI delay over 120 min | Fibrinolysis if no contraindication, then immediate transfer | 1 |
| Shock or haemodynamic instability | Emergency PCI or CABG regardless of time from onset | 1 |
| Onset 12–24 h | Primary PCI is reasonable | 2a |
| Beyond 24 h with ongoing ischaemia or life-threatening arrhythmia | Primary PCI is reasonable | 2a |
| Beyond 24 h, stable, totally occluded artery, no ischaemia | Do not open the artery | 3, no benefit |

Classes from the 2025 ACC/AHA guideline.[^1] The last row rests on the OAT trial.[^21]
{: .small}

- **Access:** radial over femoral (Class 1) to reduce bleeding, vascular complications and death.[^1]
- **Thrombus aspiration:** not routine.[^1]
- **After successful lysis:** angiography at 2–24 h. **Failed lysis:** immediate rescue PCI.[^1]
- **Failed lysis on ECG:** ST resolution under 50% in anterior leads or under 70% in inferior leads, assessed at 60–90 min, or persistent pain or instability.
- **Multivessel disease, stable:** complete revascularisation, during the index procedure or staged (Class 1).[^1]

### Fibrinolytic doses

| Agent | Dose | Notes |
| --- | --- | --- |
| Tenecteplase | Single IV bolus: <60 kg 30 mg; 60–69 kg 35 mg; 70–79 kg 40 mg; 80–89 kg 45 mg; ≥90 kg 50 mg | Half dose from age 75 (STREAM amendment)[^19] |
| Alteplase, accelerated | 15 mg bolus, 0.75 mg/kg over 30 min (max 50 mg), then 0.5 mg/kg over 60 min (max 35 mg) | Total maximum 100 mg |
| Reteplase | 10 units, then 10 units after 30 min | Double bolus |
| Streptokinase | 1.5 million units over 30–60 min | Not fibrin-specific; hypotension; do not repeat[^26] |

::: grid g2
::: card red
#### Absolute contraindications

- Any prior intracranial haemorrhage
- Structural cerebral vascular lesion or intracranial malignancy
- Ischaemic stroke within 3 months
- Suspected aortic dissection
- Active bleeding or bleeding diathesis
- Significant closed-head or facial trauma within 3 months
- Intracranial or spinal surgery within 2 months
- Severe uncontrolled hypertension (above 180/110 mmHg)
:::

::: card teal
#### Drugs given with fibrinolysis

- **Aspirin** 162–325 mg
- **Clopidogrel** 300 mg, or 75 mg if older than 75
- **Enoxaparin** under 75 years: 30 mg IV, then 1 mg/kg SC every 12 h
- **Enoxaparin** from 75 years: no bolus, 0.75 mg/kg SC every 12 h
- Continue the anticoagulant until revascularisation or for up to 8 days
:::
:::

> [!warn] **Pitfall:** ST depression alone is not an indication for fibrinolysis; it causes harm. The one exception is a true posterior MI.[^1]

## NSTE-ACS: timing of angiography {#nste toc="NSTE-ACS"}

| Risk | Features | Angiography | Class |
| --- | --- | --- | --- |
| Unstable | Refractory angina, haemodynamic or electrical instability | Immediate, within 2 h | 1 |
| High | GRACE above 140, rising troponin, dynamic ST change | Within 24 h | 2a |
| Intermediate | Not high risk, invasive route intended | Before discharge | 2a |
| Low | No high-risk feature | Routine or selective, after further risk stratification | 1 |

- Shock, VT or VF, acute heart failure from ischaemia or a mechanical complication puts the patient in the first row, whatever the troponin.
- **CABG over multivessel PCI** is favoured by complex left main or multivessel disease, diabetes with LAD involvement, and severe LV dysfunction.[^1]
- Weigh life expectancy, active bleeding, severe thrombocytopenia (platelets below 50 × 10⁹/L) and acute kidney injury before a routine invasive approach.[^1]

## Antithrombotic therapy {#antithrombotic toc="Antithrombotics"}

::: tabs at
::: tab ap on "Antiplatelets"
#### Oral and IV antiplatelets
{: .ptitle}

| Drug | Load | Maintenance | Key point |
| --- | --- | --- | --- |
| Aspirin | 162–325 mg | 75–100 mg daily | Keep at 100 mg or less with ticagrelor |
| Ticagrelor | 180 mg | 90 mg twice daily | Reversible; dyspnoea, bradycardia |
| Prasugrel | 60 mg | 10 mg daily; 5 mg if <60 kg or ≥75 years | Contraindicated after stroke or TIA |
| Clopidogrel | 300–600 mg | 75 mg daily | Choice with fibrinolysis or an oral anticoagulant |
| Cangrelor | 30 µg/kg bolus | 4 µg/kg/min | IV option at PCI when no P2Y12 inhibitor is on board (Class 2b) |
| GP IIb/IIIa inhibitor | IV or intracoronary | During PCI | Large thrombus or no-reflow only; routine use is harmful |

Ticagrelor or prasugrel is preferred over clopidogrel in patients having PCI (Class 1).[^1]
:::

::: tab ac "Anticoagulants"
#### Parenteral anticoagulants
{: .ptitle}

| Drug | Dose | Key point |
| --- | --- | --- |
| Unfractionated heparin | Medical: 60 U/kg (max 4000), then 12 U/kg/h (max 1000 U/h). PCI: 70–100 U/kg | Default in PCI, renal failure and shock |
| Enoxaparin | 1 mg/kg SC every 12 h; once daily if CrCl <30 mL/min | Avoid switching between heparins |
| Bivalirudin | 0.75 mg/kg, then 1.75 mg/kg/h | Class 1 alternative in STEMI PCI; choice in HIT |
| Fondaparinux | 2.5 mg SC daily | Avoid if CrCl <30 mL/min; never the sole anticoagulant for PCI |
:::

::: tab du "DAPT duration"
#### Duration and de-escalation
{: .ptitle}

- **Default:** aspirin plus a P2Y12 inhibitor for at least 12 months if bleeding risk is not high (Class 1).[^1]
- **Ticagrelor monotherapy** from 1 month after PCI if DAPT was tolerated (Class 1).[^1]
- **On an oral anticoagulant:** stop aspirin after 1–4 weeks, continue a P2Y12 inhibitor, preferably clopidogrel (Class 1).[^1]
- **GI bleeding risk:** add a proton pump inhibitor (Class 1).[^1]
- **Do not drop aspirin before 1 month:** in NEO-MINDSET, stopping it straight after PCI failed non-inferiority, and stent thrombosis occurred in 12 versus 4 patients.[^13]
:::
:::

## Supportive drugs and secondary prevention {#drugs toc="Other drugs"}

| Therapy | How to use it |
| --- | --- |
| Oxygen | Only if SpO₂ <90%; routine oxygen has no benefit[^1][^15] |
| Nitrates | For pain, hypertension or pulmonary oedema. Avoid if SBP <90 mmHg, RV infarction, sildenafil within 24 h or tadalafil within 48 h |
| Opioids | Only for resistant pain; they delay absorption of oral P2Y12 inhibitors |
| NSAIDs | Avoid, apart from aspirin |
| Beta-blocker | Oral within 24 h if no contraindication (Class 1). Withhold in Killip II–IV, shock risk, PR above 0.24 s or advanced AV block |
| ACE inhibitor or ARB | LVEF ≤40%, hypertension, diabetes or anterior STEMI (Class 1) |
| Mineralocorticoid antagonist | LVEF ≤40% with heart failure or diabetes (Class 1) |
| Statin | High intensity for all: atorvastatin 40–80 mg or rosuvastatin 20–40 mg (Class 1) |
| Non-statin | Add if LDL-C ≥70 mg/dL on maximal statin (Class 1); reasonable at 55–69 mg/dL (Class 2a) |
| Colchicine | May be reasonable (Class 2b); neutral in CLEAR SYNERGY[^17] |
| Transfusion | Haemoglobin of 10 g/dL or higher may be reasonable in anaemia without active bleeding (Class 2b)[^18] |

- **Long-term beta-blocker with preserved LVEF:** no benefit in a 2025 meta-analysis of 17,801 patients with LVEF of 50% or more (death, MI or heart failure 8.1% versus 8.3%).[^16]

## Cardiogenic shock {#shock toc="Shock"}

- **Revascularise the culprit now**, by PCI or CABG, regardless of time from onset (Class 1).[^1]
- **Do not treat non-culprit arteries** during the index procedure (Class 3, harm).[^1][^5]
- **Pressure:** norepinephrine is the preferred vasopressor; the 2026 ESC guideline grades it Class 2b because trial evidence is thin.[^3]
- **Output:** add dobutamine or milrinone for persistent hypoperfusion; neither has a mortality advantage.[^3]
- **Oral drugs may not absorb:** crush ticagrelor, or use IV cangrelor. In DAPT-SHOCK-AMI adequate platelet inhibition was reached in 100% with cangrelor and 22% with crushed ticagrelor, but clinical non-inferiority was not shown.[^24]

| Device | Guideline position | Evidence |
| --- | --- | --- |
| Microaxial flow pump | Class 2a in selected STEMI with severe or refractory shock[^1] | DanGer Shock: 180-day death 45.8% versus 58.5%[^6] |
| Intra-aortic balloon pump | Not routine (Class 3); bridge for mechanical complications | IABP-SHOCK II: 30-day death 39.7% versus 41.3%[^8] |
| VA-ECMO | Not routine (Class 3); selected rescue | ECLS-SHOCK: 30-day death 47.8% versus 49.0%[^7] |

> [!warn] **Pitfall:** the DanGer Shock result does not apply to every shocked patient. It enrolled STEMI, excluded comatose cardiac arrest survivors, and paid for survival with more severe bleeding, limb ischaemia and renal replacement therapy.[^6]

## Complications {#complications}

| Complication | Timing | Recognition | Action |
| --- | --- | --- | --- |
| RV infarction | Hours | Inferior STEMI, hypotension, clear lungs, raised JVP, V4R elevation | Reperfuse; no nitrates or diuretics; small fluid bolus only if CVP is low; keep AV synchrony |
| Papillary muscle rupture | Days 3–5 | Flash pulmonary oedema; murmur may be soft or absent | Afterload reduction, temporary support, emergency surgery |
| Ventricular septal rupture | First 24 h, or days 3–5 | New harsh pansystolic murmur, shock, saturation step-up from RA to RV | Temporary support, early surgical or device closure |
| Free wall rupture | Days 1–14 | Sudden tamponade or PEA | Emergency surgery; pericardiocentesis only as a bridge |
| Stent thrombosis | Hours to 30 days | Recurrent pain with ST elevation | Emergency angiography; check P2Y12 dosing and absorption |
| LV thrombus | Days to weeks | Apical akinesia after a large anterior MI | Anticoagulate for about 3 months, then re-image |
| Late pericarditis | Weeks | Pleuritic pain, fever, effusion | Aspirin 500–1000 mg every 6–8 h plus colchicine; avoid steroids and other NSAIDs |

- **Why the posteromedial papillary muscle ruptures more often:** it has a single blood supply from the posterior descending artery, while the anterolateral muscle is supplied by both the LAD and circumflex.
- **AV block:** with an inferior MI it is nodal and usually transient; with an anterior MI it is infranodal, wide-complex and dangerous. Persistent high-grade or infranodal block needs a permanent pacemaker (Class 1).[^1]
- **VT or VF within 48 h** is ischaemic: defibrillate, correct potassium and magnesium, and reperfuse. It is not by itself an indication for an ICD.
- **Primary-prevention ICD:** reassess LVEF at least 40 days after MI and at least 90 days after revascularisation.[^1]

## Landmark trials {#evidence toc="Trials"}

::: grid g2
::: trial
tag benefit: Benefit
t: COMPLETE
meta: NEJM 2019 · n = 4041 · STEMI with multivessel disease
row: Complete revascularisation versus culprit-only PCI; CV death or MI 7.8% versus 10.5%[^4]
take: **Take-home:** treat significant non-culprit lesions in stable patients. A 2025 pooled analysis of 8836 patients also showed lower all-cause death (7.2% versus 8.1%).[^23]
:::

::: trial
tag harm: Harm
t: CULPRIT-SHOCK
meta: NEJM 2017 · MI with cardiogenic shock and multivessel disease
row: Culprit-only versus immediate multivessel PCI; 30-day death or renal replacement 45.9% versus 55.4%[^5]
take: **Take-home:** in shock, treat the culprit only.
:::

::: trial
tag benefit: Benefit
t: DanGer Shock
meta: NEJM 2024 · 355 analysed · STEMI with cardiogenic shock
row: Microaxial flow pump plus standard care versus standard care; 180-day death 45.8% versus 58.5%; renal replacement 41.9% versus 26.7%[^6]
take: **Take-home:** survival benefit in selected patients, with more complications.
:::

::: trial
tag benefit: Benefit
t: SHOCK
meta: NEJM 1999 · MI with cardiogenic shock
row: Emergency revascularisation versus initial medical stabilisation; 30-day death 46.7% versus 56.0% (not significant); 6-month death 50.3% versus 63.1%[^22]
take: **Take-home:** early revascularisation is the foundation of shock care.
:::

::: trial
tag benefit: Benefit
t: PLATO and TRITON-TIMI 38
meta: NEJM 2009 · NEJM 2007 · ACS
row: Ticagrelor versus clopidogrel: CV death, MI or stroke 9.8% versus 11.7%[^9]; prasugrel versus clopidogrel: 9.9% versus 12.1%[^10]
take: **Take-home:** potent P2Y12 inhibitors beat clopidogrel; prasugrel bleeds more.
:::

::: trial
tag mixed: Mixed
t: ISAR-REACT 5 and SWITCH-SWEDEHEART
meta: NEJM 2019 · n = 4018 | NEJM 2026 · n = 17,095
row: Prasugrel versus ticagrelor: 6.9% versus 9.3% in ISAR-REACT 5[^11]; 11.1% versus 11.8% with default policies in SWITCH-SWEDEHEART (not significant)[^12]
take: **Take-home:** either potent agent is acceptable; choose by stroke history, age and weight.
:::

::: trial
tag mixed: Mixed
t: TARGET-FIRST and NEO-MINDSET
meta: NEJM 2025 · early aspirin withdrawal after PCI
row: Stopping aspirin after 1 month in low-risk MI was non-inferior with less bleeding (2.6% versus 5.6%)[^14]; stopping it straight after PCI was not non-inferior[^13]
take: **Take-home:** one month of DAPT is the floor.
:::

::: trial
tag neutral: Neutral
t: STREAM
meta: NEJM 2013 · STEMI within 3 h, PCI not possible within 1 h
row: Tenecteplase with early angiography versus primary PCI; composite 12.4% versus 14.3%; intracranial haemorrhage 1.0% versus 0.2%[^19]
take: **Take-home:** a pharmaco-invasive strategy is valid when PCI is late. STREAM-2 tested half-dose tenecteplase in older patients.[^20]
:::

::: trial
tag neutral: Neutral
t: MINT
meta: NEJM 2023 · n = 3504 · MI with anaemia
row: Restrictive versus liberal transfusion; 30-day death or MI 16.9% versus 14.5% (P = 0.07)[^18]
take: **Take-home:** the direction favours a liberal threshold of 10 g/dL.
:::

::: trial
tag neutral: Neutral
t: LIBREXIA-ACS
meta: NEJM 2026 · n = 14,194 · recent ACS
row: Milvexian (oral factor XIa inhibitor) versus placebo on top of antiplatelets; CV death, MI or stroke 5.4% versus 5.1%[^25]
take: **Take-home:** factor XIa inhibition adds no ischaemic protection after ACS.
:::
:::

## One-liners {#pearls toc="One-liners"}

- Time zero is first medical contact, not arrival at the cath lab.
- Record V4R in every inferior STEMI before giving a nitrate.
- Posterior leads take one minute and rescue the missed circumflex occlusion.
- Shock removes every time limit on revascularisation.
- A new murmur on day 3 is a surgical emergency.
- Stent thrombosis within 30 days is procedure-related; after 30 days it is a primary MI.

## Sources {#sources}

::: refs
1. [Rao SV et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI guideline for the management of patients with acute coronary syndromes. Circulation 2025;151:e771-e862](https://doi.org/10.1161/CIR.0000000000001309)
2. [Fifth Universal Definition of Myocardial Infarction (2026), ESC/ACC/AHA/WHF Task Force. Circulation 2026](https://doi.org/10.1161/CIR.0000000000001477)
3. [2026 ESC Guidelines for the management of heart failure. Eur Heart J 2026;47(38):5346](https://academic.oup.com/eurheartj/article/47/38/5346/8766302)
4. [Mehta SR et al. Complete revascularization with multivessel PCI (COMPLETE). N Engl J Med 2019;381:1411](https://doi.org/10.1056/NEJMoa1907775)
5. [Thiele H et al. PCI strategies in infarct-related cardiogenic shock (CULPRIT-SHOCK). N Engl J Med 2017;377:2419](https://doi.org/10.1056/NEJMoa1710261)
6. [Møller JE et al. Microaxial flow pump in infarct-related cardiogenic shock (DanGer Shock). N Engl J Med 2024;390:1382](https://doi.org/10.1056/NEJMoa2312572)
7. [Thiele H et al. Extracorporeal life support in infarct-related shock (ECLS-SHOCK). N Engl J Med 2023;389:1286](https://doi.org/10.1056/NEJMoa2307227)
8. [Thiele H et al. Intraaortic balloon support in infarct-related shock (IABP-SHOCK II). N Engl J Med 2012;367:1287](https://doi.org/10.1056/NEJMoa1208410)
9. [Wallentin L et al. Ticagrelor versus clopidogrel (PLATO). N Engl J Med 2009;361:1045](https://doi.org/10.1056/NEJMoa0904327)
10. [Wiviott SD et al. Prasugrel versus clopidogrel (TRITON-TIMI 38). N Engl J Med 2007;357:2001](https://doi.org/10.1056/NEJMoa0706482)
11. [Schüpke S et al. Ticagrelor or prasugrel in ACS (ISAR-REACT 5). N Engl J Med 2019;381:1524](https://doi.org/10.1056/NEJMoa1908973)
12. [Omerovic E et al. Prasugrel versus ticagrelor in ACS (SWITCH-SWEDEHEART). N Engl J Med 2026;395:1911](https://doi.org/10.1056/NEJMoa2609057)
13. [Guimarães PO et al. Early withdrawal of aspirin after PCI in ACS (NEO-MINDSET). N Engl J Med 2025](https://doi.org/10.1056/NEJMoa2507980)
14. [Tarantini G et al. Early discontinuation of aspirin after PCI in low-risk MI (TARGET-FIRST). N Engl J Med 2025](https://doi.org/10.1056/NEJMoa2508808)
15. [Hofmann R et al. Oxygen therapy in suspected acute MI (DETO2X-AMI). N Engl J Med 2017;377:1240](https://doi.org/10.1056/NEJMoa1706222)
16. [Kristensen AMD et al. Beta-blockers after MI with normal ejection fraction. N Engl J Med 2025](https://doi.org/10.1056/NEJMoa2512686)
17. [Jolly SS et al. Colchicine in acute MI (CLEAR SYNERGY). N Engl J Med 2025;392:633](https://doi.org/10.1056/NEJMoa2405922)
18. [Carson JL et al. Restrictive or liberal transfusion in MI and anemia (MINT). N Engl J Med 2023;389:2446](https://doi.org/10.1056/NEJMoa2307983)
19. [Armstrong PW et al. Fibrinolysis or primary PCI in STEMI (STREAM). N Engl J Med 2013;368:1379](https://doi.org/10.1056/NEJMoa1301092)
20. [Van de Werf F et al. Half-dose tenecteplase or primary PCI in older patients (STREAM-2). Circulation 2023;148:753](https://doi.org/10.1161/CIRCULATIONAHA.123.064521)
21. [Hochman JS et al. Coronary intervention for persistent occlusion after MI (OAT). N Engl J Med 2006;355:2395](https://doi.org/10.1056/NEJMoa066139)
22. [Hochman JS et al. Early revascularization in infarct-related cardiogenic shock (SHOCK). N Engl J Med 1999;341:625](https://doi.org/10.1056/NEJM199908263410901)
23. [Mehta SR et al. Complete versus culprit-only revascularisation: individual patient data meta-analysis. Lancet 2025;406:2772](https://doi.org/10.1016/S0140-6736%2825%2902170-1)
24. [Motovska Z et al. Cangrelor versus crushed ticagrelor in infarct shock (DAPT-SHOCK-AMI). Lancet 2026](https://doi.org/10.1016/S0140-6736%2826%2900976-1)
25. [Gibson CM et al. Milvexian after an ACS event (LIBREXIA-ACS). N Engl J Med 2026](https://doi.org/10.1056/NEJMoa2608717)
26. [O'Gara PT et al. 2013 ACCF/AHA guideline for the management of STEMI. Circulation 2013;127:e362](https://doi.org/10.1161/CIR.0b013e3182742cf6)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
