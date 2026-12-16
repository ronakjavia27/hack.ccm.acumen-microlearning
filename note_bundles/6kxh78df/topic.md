<!-- hcm-bundle: traumatic-brain-injury-icu | uid: 6kxh78df | rev: 0 | dialect: 1 -->
---
title: "Traumatic Brain Injury in the ICU — pathophysiology, ICP escalation, surgery and recent evidence"
h1: "🧠 Traumatic Brain Injury"
subtitle: "Adult neurocritical care · aetiology, secondary injury, investigations, physiological targets, stepwise ICP and brain oxygen management, surgery, complications and the trials that matter"
system: "Trauma"
subtopic: "Traumatic Brain Injury"
chips: ["GCS and pupils", "Secondary insults", "SIBICC tiers", "PbtO₂", "Decompressive craniectomy", "Recent trials"]
footer: "Sources: Brain Trauma Foundation 4th edition, SIBICC consensus algorithms, ACS TQIP TBI guideline 2024, neurocritical care guidelines and randomised trials listed under References · Educational summary, confirm with local protocol."
---

## Overview and classification {#overview toc="Overview"}

> [!pearl] **In 30 seconds:** the primary injury is already done at arrival. ICU care prevents the second hit: hypotension, hypoxaemia, abnormal CO₂, fever, seizures and raised ICP. Find the surgical clot early, then treat ICP and brain oxygen in tiers.

Traumatic brain injury (TBI) is disruption of brain function or structure by an external force. It affects about 55 million people worldwide. More than 90% of injuries are mild, and over half of people with mild TBI have not fully recovered at 6 months.[^1]

| GCS after resuscitation | Severity | Usual level of care |
| --- | --- | --- |
| ! 13–15 | Mild | Risk-stratify for CT; observe if high risk |
| ! 9–12 | Moderate | Admit, serial neurological checks, HDU or ICU |
| ! 3–8 | Severe | Intubation, ICU, ICP monitoring decision |

GCS alone mislabels patients who are sedated, intoxicated, intubated or hypotensive. Record the **motor score** and both **pupils** every time. The GCS-Pupils score is the GCS minus the number of unreactive pupils.

The NIH-NINDS CBI-M framework (2025) describes TBI on four pillars: **C**linical (full GCS and pupils), **B**iomarkers, **I**maging and **M**odifiers such as age, frailty and mechanism. It is intended to replace the mild, moderate and severe labels but still needs validation.[^2]

## Aetiology and injury types {#etiology toc="Aetiology"}

| Mechanism | Typical patient | Typical injury |
| --- | --- | --- |
| ! Road traffic injury | Young adult, motorcyclist or pedestrian | Diffuse axonal injury, contusions, polytrauma |
| ! Fall | Older adult, often on antithrombotics | Subdural haematoma, contusions |
| ! Assault | Young adult | Skull fracture, extradural or subdural haematoma |
| ! Penetrating or blast | Firearm, sharp object, explosion | Tract injury, vascular injury, infection |
| ! Sport and work | Any age | Concussion, extradural haematoma |

Road traffic injury dominates in low- and middle-income countries, where it causes about three times as much TBI as falls. Falls in older people dominate in high-income countries.[^1]

| Lesion | Mechanism | CT appearance and clue |
| --- | --- | --- |
| == Focal |
| ! Extradural haematoma | Middle meningeal artery tear, often with temporal fracture | Biconvex, does not cross sutures; a lucid interval may occur |
| ! Acute subdural haematoma | Bridging vein or cortical vessel tear | Crescent, crosses sutures; underlying brain often injured |
| ! Contusion and intracerebral haematoma | Coup and contrecoup impact, frontal and temporal poles | Patchy haemorrhage that can enlarge and coalesce |
| == Diffuse |
| ! Diffuse axonal injury | Rotational acceleration and shear | Coma out of proportion to CT; MRI (SWI, DWI) shows the lesions |
| ! Traumatic subarachnoid haemorrhage | Cortical vessel disruption | Sulcal blood; marker of severity |
| ! Diffuse swelling | Hyperaemia and oedema | Effaced sulci and basal cisterns |

Diffuse axonal injury is graded by the deepest lesion: grade I hemispheric grey-white junction, grade II corpus callosum, grade III dorsolateral brainstem.

## Pathophysiology {#patho toc="Pathophysiology"}

**Primary injury** is the mechanical damage at impact: contusion, laceration, haematoma and axonal shear. Only prevention reduces it. **Secondary injury** develops over hours to days and is the target of intensive care.

::: grid g2
::: card orange
#### Cellular cascade

- Glutamate excitotoxicity and calcium influx
- Mitochondrial failure and energy crisis
- Free radical injury and neuroinflammation
- Blood–brain barrier disruption
- Spreading depolarisations
- Necrosis and delayed apoptosis
:::

::: card red
#### Systemic second insults

- Hypotension and hypoxaemia
- Hypocapnia or hypercapnia
- Fever, hypoglycaemia and hyperglycaemia
- Hyponatraemia
- Anaemia and coagulopathy
- Seizures
:::
:::

**Monro-Kellie doctrine:** the skull holds brain, blood and cerebrospinal fluid (CSF) in a fixed volume. CSF and venous blood shift out first. Once this reserve is used up, a small added volume causes a steep rise in intracranial pressure (ICP). Normal supine ICP is 5–15 mmHg.

::: formula
CPP = MAP − ICP (level the arterial transducer at the tragus)
:::

- **Autoregulation** normally holds cerebral blood flow steady across a range of pressures. After TBI it is often impaired, so flow follows blood pressure.
- **PaCO₂** controls vessel calibre: hyperventilation lowers ICP by vasoconstriction and can cause ischaemia; hypoventilation raises ICP.
- **Hypoxaemia** and **fever** raise cerebral blood volume or metabolic demand and enlarge the mismatch between supply and need.
- **Oedema** is cytotoxic (cell swelling from energy failure) and vasogenic (barrier leak).
- **Coagulopathy:** tissue factor release and hyperfibrinolysis drive haemorrhage progression.
- **Sympathetic surge** can cause neurogenic stunned myocardium and neurogenic pulmonary oedema.

::: figure tbi-cascade alt="Vicious cycle linking brain swelling, raised ICP, low perfusion pressure and ischaemia"
Figure 1. The secondary injury cycle that intensive care aims to break.
<svg viewBox="0 0 420 400">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="100" y="10" width="220" height="44" rx="9" fill="var(--grey-l)" stroke="var(--muted)" stroke-width="1.5"/>
<text x="210" y="37" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Primary impact</text>
<path d="M210,54 L210,72" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="100" y="74" width="220" height="48" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="95" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Oedema and haematoma</text>
<text x="210" y="112" font-size="11" fill="var(--ink)" text-anchor="middle">added intracranial volume</text>
<path d="M210,122 L210,140" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="100" y="142" width="220" height="48" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="163" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">ICP rises</text>
<text x="210" y="180" font-size="11" fill="var(--ink)" text-anchor="middle">CPP = MAP − ICP falls</text>
<path d="M210,190 L210,208" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="100" y="210" width="220" height="48" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="231" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Ischaemia and hypoxia</text>
<text x="210" y="248" font-size="11" fill="var(--ink)" text-anchor="middle">energy failure, cell swelling</text>
<path d="M100,234 C40,210 40,120 96,100" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<text x="30" y="170" font-size="11" fill="var(--ink)" text-anchor="middle">more</text>
<text x="30" y="186" font-size="11" fill="var(--ink)" text-anchor="middle">swelling</text>
<path d="M210,258 L210,278" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="100" y="280" width="220" height="48" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="301" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Herniation</text>
<text x="210" y="318" font-size="11" fill="var(--ink)" text-anchor="middle">brainstem compression</text>
<rect x="40" y="344" width="340" height="46" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="364" font-size="11" fill="var(--ink)" text-anchor="middle">Break it: oxygen, pressure, normal CO₂,</text>
<text x="210" y="380" font-size="11" fill="var(--ink)" text-anchor="middle">no fever or seizures, evacuate clot</text>
</svg>
:::

## Assessment and investigations {#ix toc="Investigations"}

::: steps
- **Primary survey**Airway with cervical spine protection, breathing, circulation with haemorrhage control. Treat hypotension and hypoxaemia before transfer to CT.
- **Neurology**GCS by component, pupils (size, symmetry, reactivity), lateralising signs, and the drug, alcohol and glucose status.
- **Imaging**Non-contrast CT head with cervical spine imaging; whole-body CT in high-energy trauma.
- **Repeat CT**For neurological deterioration, new pupil change, unexplained ICP rise, or as planned follow-up of haemorrhage.
:::

> [!info] **Who needs CT after mild TBI (Canadian CT Head Rule):** GCS below 15 at 2 hours, suspected open, depressed or basal skull fracture, vomiting twice or more, age 65 or older, amnesia before impact of 30 minutes or more, or a dangerous mechanism. The rule applies after loss of consciousness, amnesia or disorientation and excludes patients on anticoagulants, who should be imaged.

In adults with GCS 13–15, a plasma GFAP below 30 pg/mL with UCH-L1 below 360 pg/mL on the point-of-care assay within 24 hours makes an intracranial lesion very unlikely and can avoid CT.[^3]

| Marshall CT class | Findings |
| --- | --- |
| ! Diffuse injury I | No visible intracranial pathology |
| ! Diffuse injury II | Cisterns present, midline shift 0–5 mm, no lesion above 25 mL |
| ! Diffuse injury III | Cisterns compressed or absent, shift 0–5 mm |
| ! Diffuse injury IV | Midline shift above 5 mm |
| ! Mass lesion | Evacuated, or non-evacuated above 25 mL |

The **Rotterdam CT score** (1–6) adds basal cisterns, midline shift above 5 mm, extradural lesion and intraventricular or subarachnoid blood. The **IMPACT** and **CRASH** models estimate prognosis from age, GCS or motor score, pupils and other findings; use them to inform, never to decide alone.

### Other tests

- **Bloods:** glucose, sodium, blood gas, haemoglobin, platelets, INR, aPTT, fibrinogen, viscoelastic testing, group and crossmatch, toxicology.
- **Anticoagulant history:** drug, dose and time of last intake; anti-Xa level or thrombin time where available.
- **CT angiography of head and neck:** penetrating injury, skull base fracture across the carotid canal, cervical spine fracture, severe facial fracture or unexplained deficit (blunt cerebrovascular injury).[^4]
- **MRI:** coma unexplained by CT, suspected diffuse axonal or brainstem injury, and prognosis once stable.
- **EEG:** unexplained or fluctuating consciousness, to detect non-convulsive seizures.

### Multimodal neuromonitoring

| Tool | What it tells you | Working threshold |
| --- | --- | --- |
| ! ICP (parenchymal or EVD) | Pressure; EVD also drains CSF | Treat above 22 mmHg |
| ! PbtO₂ | Regional brain tissue oxygen | Act below 20 mmHg |
| ! Jugular venous saturation | Global supply versus demand | Below 50% indicates ischaemia |
| ! Transcranial Doppler | Flow velocity and pulsatility | Trend; vasospasm and high resistance |
| ! Pupillometry | Objective pupil reactivity | NPi below 3 is abnormal |
| ! Optic nerve sheath ultrasound | Screening for raised ICP | Above about 5–6 mm |
| ! Continuous EEG | Seizures and background | Electrographic seizures |
| ! Microdialysis | Brain metabolism | Lactate:pyruvate ratio above 40 |

ICP waveform: P1 is percussion, P2 tidal and P3 dicrotic. P2 rising above P1 signals poor compliance. Lundberg A (plateau) waves are always pathological.

## Physiological targets and ICU care {#targets toc="ICU care"}

| Variable | Target |
| --- | --- |
| ! Systolic blood pressure | At least 100 mmHg (age 50–69); at least 110 mmHg (age 15–49 or above 70)[^5] |
| ! SpO₂ and PaO₂ | SpO₂ 94% or more; PaO₂ 80–100 mmHg[^3] |
| ! PaCO₂ | 35–45 mmHg |
| ! ICP | Below 22 mmHg[^5] |
| ! CPP | 60–70 mmHg; pushing above 70 raises ARDS risk[^5] |
| ! PbtO₂ (if monitored) | 20 mmHg or more |
| ! Temperature | 36.0–37.9 °C |
| ! Serum sodium | 135–145 mmol/L unless on hyperosmolar therapy |
| ! Glucose | 100–180 mg/dL |
| ! Platelets and INR | 75,000/µL or more; INR 1.4 or less |
| ! pH | 7.35–7.45 |

These figures are a starting bundle. Individualise them with monitoring and autoregulation status.[^3]

> [!warn] **One episode counts:** a single period of hypotension or hypoxaemia worsens outcome. Prehospital and transfer care aim for SpO₂ above 90%, systolic pressure at least 100 mmHg and end-tidal CO₂ 35–45 mmHg.[^6]

::: grid g2
::: card teal
#### Airway, ventilation, sedation

- Intubate for GCS 8 or less, airway risk, respiratory failure or agitation that blocks imaging
- Haemodynamically stable induction; preoxygenate and have vasopressor ready
- Lung-protective tidal volume; apply PEEP as needed with ICP watched
- Analgesia first, then propofol or midazolam
- Head up about 30°, neck neutral, tube ties loose
- Early tracheostomy shortens ventilation but does not reduce mortality
:::

::: card blue
#### Fluids, blood and nutrition

- Isotonic saline for resuscitation; avoid albumin and hypotonic fluids
- Noradrenaline once volume is restored
- Transfusion threshold: see the trial evidence below
- Feed early; reach basal calories by day 5, at the latest day 7[^5]
- Transgastric jejunal feeding can reduce ventilator-associated pneumonia
:::
:::

**Fluids and steroids with proven harm:** 4% albumin increased 24-month mortality compared with saline (33.2% versus 20.4%).[^7] High-dose methylprednisolone increased 2-week mortality (21.1% versus 17.9%). Corticosteroids are contraindicated in TBI.[^8]

**Tranexamic acid:** give 1 g over 10 minutes, then 1 g over 8 hours, within 3 hours of injury, for GCS 12 or less or any bleed on CT, when there is no major extracranial bleeding. The benefit is in mild and moderate injury.[^9]

**Seizures:** early seizures occur within 7 days. Phenytoin (load 15–20 mg/kg) or levetiracetam reduces them; if a drug is used, levetiracetam is preferred and the course is 7 days or less. Antiseizure medication does not prevent late post-traumatic epilepsy.[^10]

**Venous thromboembolism:** start mechanical prophylaxis on admission. Start enoxaparin 30 mg 12-hourly (or unfractionated heparin 5,000 units 8-hourly) once follow-up CT is stable: within 24 hours for low-risk and 24–48 hours for moderate or high-risk injury patterns.[^3]

### Reversal of antithrombotics

| Agent | Reversal |
| --- | --- |
| ! Vitamin K antagonist | 4-factor PCC by INR and weight, plus vitamin K 10 mg IV |
| ! Dabigatran | Idarucizumab 5 g IV |
| ! Factor Xa inhibitor | 4-factor PCC, preferred over andexanet alfa[^11] |
| ! Unfractionated heparin | Protamine 1 mg per 100 units recently given (maximum 50 mg) |
| ! Low-molecular-weight heparin | Protamine for partial reversal: 1 mg per 1 mg enoxaparin given within 8 hours (maximum 50 mg) |
| ! Antiplatelet | Platelets and desmopressin are unproven in traumatic bleeding; individualise, for example before neurosurgery[^11] |

## ICP monitoring and stepwise escalation {#escalation toc="ICP escalation"}

**Monitor ICP** in salvageable severe TBI (GCS 3–8) with an abnormal CT, or with a normal CT and at least two of: age above 40, motor posturing, systolic pressure below 90 mmHg.[^5] Treatment guided by ICP monitoring reduces in-hospital and 2-week mortality.

Before escalating, exclude an artefact or a reversible cause: transducer level, neck position, ventilator dyssynchrony, hypoxaemia, hypercapnia, fever, pain, seizure, hyponatraemia and a new or expanding lesion on CT.

::: algo
- Tier 0: every monitored patient => ICU care, analgesia and sedation, head up, temperature below 38 °C, CPP 60 mmHg or more
- Tier 1: ICP above 22 mmHg => deeper sedation, hypertonic saline or mannitol bolus, CSF drainage, EEG and a short course of antiseizure drug
- Tier 2: still raised => neuromuscular blocker trial, PaCO₂ 32–35 mmHg, MAP challenge and higher CPP if autoregulation is intact
- Tier 3: refractory => barbiturate coma with EEG, mild hypothermia 35–36 °C, secondary decompressive craniectomy
:::

Move up one tier at a time, repeat the CT and reassess surgical options before each step. There is no required order within a tier.[^12]

**MAP challenge:** raise MAP by 10 mmHg for up to 20 minutes. A stable or falling ICP suggests intact autoregulation, so a higher CPP may help.[^12]

| Hyperosmolar agent | Dose | Limits and cautions |
| --- | --- | --- |
| ! 20% mannitol | 0.25–1 g/kg bolus | Stop if osmolality exceeds 320 mOsm/kg; causes diuresis and hypotension |
| ! 3% saline | About 2.5 mL/kg bolus | Watch sodium and chloride; hold above 155 mmol/L |
| ! 23.4% saline | 30 mL | Central line only |

Hypertonic saline and mannitol lower ICP to a similar degree without a proven outcome difference.[^13] Use boluses for a measured rise or signs of herniation, not on a fixed schedule.

> [!warn] **Do not use:** routine hyperventilation to PaCO₂ below 30 mmHg, prophylactic barbiturates, high-dose propofol to burst suppression, hypothermia below 35 °C, furosemide for ICP, lumbar CSF drainage or steroids.[^12]

**Impending herniation** (new unilateral dilated pupil, posturing, Cushing response): head up, check airway and ventilation, give a hyperosmolar bolus, hyperventilate briefly as a bridge, and get an urgent CT and neurosurgical review.

### Adding brain tissue oxygen

| Type | ICP | PbtO₂ | Main response |
| --- | --- | --- | --- |
| ! A | 22 mmHg or less | 20 mmHg or more | Continue baseline care |
| ! B | Above 22 mmHg | 20 mmHg or more | Lower ICP |
| ! C | 22 mmHg or less | Below 20 mmHg | Raise oxygen delivery: CPP, PaO₂, PaCO₂, haemoglobin |
| ! D | Above 22 mmHg | Below 20 mmHg | Treat both |

The SIBICC consensus gives three tiers for types B, C and D.[^14]

## Surgical management {#surgery toc="Surgery"}

| Lesion | Operate when[^15] |
| --- | --- |
| ! Extradural haematoma | Volume above 30 cm³ at any GCS; urgently if coma with anisocoria |
| ! Acute subdural haematoma | Thickness above 10 mm or shift above 5 mm at any GCS; in coma also if GCS falls 2 points, pupils are abnormal or ICP is above 20 mmHg |
| ! Contusion or intracerebral haematoma | Deterioration, refractory ICP or mass effect; any lesion above 50 cm³ |
| ! Frontal or temporal contusion, GCS 6–8 | Above 20 cm³ with shift of 5 mm or more or compressed cisterns |
| ! Posterior fossa lesion | Fourth ventricle or cistern compression, hydrocephalus or neurological dysfunction |
| ! Depressed skull fracture | Open fracture depressed more than the skull thickness |

An extradural haematoma below 30 cm³, under 15 mm thick, with shift below 5 mm, GCS above 8 and no focal deficit can be observed with serial CT in a neurosurgical centre.[^15]

- **Primary decompressive craniectomy:** the bone flap is left off when a mass lesion is evacuated.
- **Secondary decompressive craniectomy:** performed later for raised ICP. It is recommended for late refractory ICP, not for early refractory ICP. A large frontotemporoparietal flap (at least 12 × 15 cm) is preferred.[^16]
- **External ventricular drain:** measures ICP and drains CSF.

**Penetrating TBI:** obtain CT angiography at the first CT, proceed to catheter angiography if it shows vascular injury, and repeat vascular imaging later. Debride and close the dura early, monitor ICP in severe injury, give antiseizure prophylaxis and consider antibiotic prophylaxis.[^4]

## Complications {#complications}

**Herniation syndromes:**

- **Uncal:** dilated pupil on the side of the lesion and weakness of the opposite side; a Kernohan notch can cause weakness on the same side (false localising).
- **Central:** falling consciousness, small then mid-position pupils and posturing.
- **Tonsillar:** Cushing triad (hypertension, bradycardia, irregular breathing) and apnoea.

| Complication | Clue | Action |
| --- | --- | --- |
| == Neurological |
| ! Haematoma expansion | GCS fall, ICP rise, anticoagulant use | Repeat CT, reverse coagulopathy, surgery |
| ! Seizure or non-convulsive status | Unexplained drowsiness, ICP spikes | EEG, antiseizure therapy |
| ! CSF leak and meningitis | Rhinorrhoea, otorrhoea, fever | Image, sample CSF, targeted antibiotics |
| ! Ventriculitis | Fever with an EVD | CSF analysis, change or remove drain |
| ! Post-traumatic hydrocephalus | Failure to improve, enlarging ventricles | CSF diversion |
| ! Cerebrovascular injury or vasospasm | New deficit, rising velocities | CT angiography, antithrombotic when safe |
| == Systemic |
| ! Ventilator-associated pneumonia and ARDS | Fever, secretions, hypoxaemia | Cultures, antibiotics, protective ventilation |
| ! Neurogenic pulmonary oedema and cardiac stunning | Early hypoxaemia, shock, ECG change | Echocardiography, supportive care |
| ! Coagulopathy | Raised INR, low platelets or fibrinogen | Goal-directed replacement |
| ! Venous thromboembolism | Limb swelling, unexplained hypoxaemia | Imaging; anticoagulate or filter by bleeding risk |
| ! Propofol infusion syndrome | Acidosis, rhabdomyolysis, arrhythmia | Stop propofol |
| ! Barbiturate toxicity | Hypotension, ileus, infection, low potassium | EEG-guided dose; watch for rebound hyperkalaemia |

### Sodium and water disorders

| Feature | Diabetes insipidus | SIADH | Cerebral salt wasting |
| --- | --- | --- | --- |
| Serum sodium | High | Low | Low |
| Urine output | Very high, dilute | Low to normal | High |
| Volume status | Low | Normal | Low |
| Treatment | Water replacement, desmopressin | Restrict free water cautiously, hypertonic saline | Salt and volume, fludrocortisone |

Screen for **hypopituitarism**: unexplained hypotension, hypoglycaemia or hyponatraemia needs a cortisol test and hydrocortisone if deficient.

**Paroxysmal sympathetic hyperactivity:** episodes of tachycardia, hypertension, fever, tachypnoea, sweating and posturing, often as sedation is withdrawn. Exclude sepsis, seizures and raised ICP first. Treat with opioids, propranolol, clonidine or dexmedetomidine, gabapentin, and bromocriptine or baclofen.

**Late problems:** post-traumatic epilepsy, cognitive and behavioural change, depression, spasticity and disorders of consciousness. Amantadine started 4–16 weeks after injury speeded recovery in patients in a vegetative or minimally conscious state.[^17]

> [!info] **Brain death:** when all brainstem function appears lost, remove confounders (drugs, hypothermia, hypotension, metabolic disturbance) and certify under national law. In India, the Transplantation of Human Organs and Tissues Act requires two examinations at least 6 hours apart by a four-member board.

## Recent evidence {#evidence toc="Evidence"}

::: trial
tag neutral: Randomised trial
t: HEMOTION: liberal versus restrictive transfusion in moderate or severe TBI
meta: Turgeon et al. · NEJM 2024
row: **Result:** unfavourable neurological outcome at 6 months 68.4% liberal (haemoglobin 10 g/dL or less triggers transfusion) versus 73.5% restrictive (7 g/dL), not significant; ARDS 3.3% versus 0.8%.[^18]
take: **Take-home:** no proven benefit, but the confidence interval allows one; liberal transfusion carried more ARDS.
:::

::: trial
tag benefit: Randomised trial
t: TRAIN: liberal versus restrictive transfusion in acute brain injury
meta: Taccone et al. · JAMA 2024
row: **Result:** unfavourable outcome 62.6% with a threshold below 9 g/dL versus 72.6% with below 7 g/dL (relative risk 0.86).[^19] In the TBI subgroup of 475 patients it was 58.5% versus 67.4%, with a fragility index of 1.[^20]
take: **Take-home:** a haemoglobin target near 9 g/dL is reasonable in acute brain injury.
:::

::: trial
tag benefit: Randomised trial
t: CRASH-3: tranexamic acid in TBI
meta: Lancet 2019 · within 3 hours of injury
row: **Result:** head-injury death 18.5% versus 19.8% overall (not significant); relative risk 0.78 in mild to moderate and 0.99 in severe injury, with no rise in vascular occlusive events or seizures.[^9]
take: **Take-home:** give it early, before the bleed expands.
:::

::: trial
tag neutral: Randomised trial
t: DECRA: early bifrontotemporoparietal decompression for diffuse injury
meta: Cooper et al. · NEJM 2011 · ICP above 20 mmHg early after injury
row: **Result:** ICP and ICU stay fell, but 6-month function was worse (unadjusted odds ratio 1.84), with no mortality difference.[^21]
take: **Take-home:** do not decompress early for moderate ICP elevation.
:::

::: trial
tag benefit: Randomised trial
t: RESCUEicp: decompression as last-tier therapy
meta: Hutchinson et al. · NEJM 2016 · ICP above 25 mmHg despite two tiers
row: **Result:** 6-month death 26.9% with surgery versus 48.9% with medical care, with more survivors in a vegetative or severely disabled state. Favourable outcome at 12 months 45.4% versus 32.4%.[^22]
take: **Take-home:** life-saving, at the cost of more dependency; discuss likely outcomes with the family.
:::

::: trial
tag neutral: Randomised trial
t: RESCUE-ASDH: craniotomy versus craniectomy for acute subdural haematoma
meta: Hutchinson et al. · NEJM 2023 · 450 patients
row: **Result:** similar 12-month disability (common odds ratio 0.85) and death (30.2% versus 32.2%); more further surgery after craniotomy and more wound complications after craniectomy.[^23]
take: **Take-home:** replace the bone flap when it can be done without compressing the brain.
:::

::: trial
tag neutral: Randomised trial
t: BEST:TRIP: ICP monitoring versus imaging and examination
meta: Chesnut et al. · NEJM 2012 · severe TBI in Bolivia and Ecuador · 324 patients
row: **Result:** survival and functional outcome at 6 months did not differ between monitor-guided care and care guided by imaging and examination.[^30]
take: **Take-home:** it compared two ways of guiding treatment; without a monitor, follow a structured protocol with serial CT and examination.
:::

::: trial
tag neutral: Randomised trial
t: OXY-TC: ICP plus PbtO₂ guided care versus ICP guided care
meta: Lancet Neurology 2023 · 318 randomised
row: **Result:** poor 6-month outcome 51% with ICP care versus 52% with combined monitoring; catheter dysfunction was more frequent with the oxygen probe.[^24]
take: **Take-home:** routine PbtO₂ guidance has not yet improved outcome; BOOST-3 and BONANZA are testing it further.[^25]
:::

::: trial
tag neutral: Randomised trials
t: Cooling: Eurotherm3235 and POLAR
meta: NEJM 2015 · JAMA 2018
row: **Result:** cooling to 32–35 °C for raised ICP gave fewer favourable outcomes (25.7% versus 36.5%).[^26] Early prophylactic hypothermia did not help (48.8% versus 49.1%).[^27]
take: **Take-home:** prevent fever; do not cool routinely.
:::

::: trial
tag neutral: Randomised trial
t: COBI: continuous hypertonic saline
meta: Roquilly et al. · JAMA 2021 · 370 patients
row: **Result:** a continuous 20% saline infusion did not improve 6-month function in moderate to severe TBI.[^28]
take: **Take-home:** treat measured ICP with boluses.
:::

| Recent update | What changes |
| --- | --- |
| ! Decompression meta-analysis 2026 | No overall difference in unfavourable outcome (risk ratio 1.00); lower mortality with secondary surgery (0.61). Select individually[^29] |
| ! BTF penetrating TBI, 2nd edition 2026 | Early vascular imaging, ICP-guided care, infection and seizure prophylaxis[^4] |
| ! NCS/SCCM antithrombotic update | 4-factor PCC over andexanet; no recommendation for platelets in traumatic bleeding[^11] |
| ! NCS seizure prophylaxis 2024 | Drug or no drug both acceptable; levetiracetam if used, 7 days or less[^10] |
| ! CBI-M framework 2025 | Multidimensional classification replacing GCS-only severity[^2] |

## Bedside scenarios and one-liners {#bedside toc="Bedside"}

::: grid g2
::: card teal
#### ICP 30 mmHg, pupils equal

Check transducer, neck, ventilator, temperature and gases. Deepen sedation, give a hyperosmolar bolus, drain CSF, repeat CT, then move to Tier 2.
:::

::: card red
#### New fixed dilated pupil

Treat as herniation: hyperosmolar bolus, brief hyperventilation, urgent CT and surgery.
:::

::: card orange
#### ICP normal, PbtO₂ 12 mmHg

Type C: check probe position, then raise CPP, correct hypoxaemia and hypocapnia, review haemoglobin, fever and seizures.
:::

::: card blue
#### Older patient on apixaban after a fall

CT at once, 4-factor PCC for bleeding, repeat CT, hold anticoagulant and plan a restart date.
:::
:::

- Protect blood pressure and oxygen before anything else.
- A change in pupils or motor score is a surgical question until CT says otherwise.
- Hyperventilation is a bridge, not a treatment.
- ICP numbers need a CPP, an examination and a scan beside them.
- Do not treat TBI with high-dose corticosteroids or albumin.
- Prognosticate late and cautiously; early pessimism becomes self-fulfilling.

## References {#refs}

::: refs
1. [Maas AIR et al. Traumatic brain injury: progress and challenges, Lancet Neurology Commission 2022](https://pubmed.ncbi.nlm.nih.gov/36183712/)
2. [Manley GT et al. A new characterisation of acute traumatic brain injury (NIH-NINDS), Lancet Neurol 2025](https://pubmed.ncbi.nlm.nih.gov/40409315/)
3. [American College of Surgeons TQIP. Best Practices Guidelines: Traumatic Brain Injury, 2024](https://ww2.facs.org/media/vgfgjpfk/best-practices-guidelines-traumatic-brain-injury.pdf)
4. [Brain Trauma Foundation. Guidelines for the management of penetrating TBI, 2nd edition, Neurosurgery 2026](https://doi.org/10.1227/neu.0000000000003738)
5. [Carney N et al. Guidelines for the management of severe TBI, 4th edition, Neurosurgery 2017](https://doi.org/10.1227/NEU.0000000000001432)
6. [Lulla A et al. Prehospital guidelines for the management of TBI, 3rd edition, 2023](https://pubmed.ncbi.nlm.nih.gov/37079803/)
7. [SAFE-TBI: saline or albumin for resuscitation in traumatic brain injury, N Engl J Med 2007](https://pubmed.ncbi.nlm.nih.gov/17761591/)
8. [CRASH trial: intravenous corticosteroids in head injury, Lancet 2004](https://pubmed.ncbi.nlm.nih.gov/15474134/)
9. [CRASH-3: tranexamic acid in acute traumatic brain injury, Lancet 2019](https://pubmed.ncbi.nlm.nih.gov/31623894/)
10. [Neurocritical Care Society guideline: seizure prophylaxis in adults with TBI, 2024](https://pubmed.ncbi.nlm.nih.gov/38316735/)
11. [NCS/SCCM focused update: antithrombotic-associated intracranial haemorrhage, factor Xa reversal, platelets and desmopressin (preprint)](https://sciety.org/articles/activity/10.21203/rs.3.rs-8928593/v1)
12. [Hawryluk GWJ et al. SIBICC algorithm for ICP-monitored severe TBI, Intensive Care Med 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6863785/)
13. [Hypertonic saline versus mannitol in TBI: meta-analysis, Neurol Res 2024](https://pubmed.ncbi.nlm.nih.gov/38825027/)
14. [Chesnut R et al. SIBICC algorithm for ICP and brain oxygen monitoring, Intensive Care Med 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7210240/)
15. [Bullock MR et al. Guidelines for the surgical management of TBI, Neurosurgery 2006](https://braintrauma.org/coma/guidelines/surgical)
16. [Hawryluk GWJ et al. Guidelines update on decompressive craniectomy, Neurosurgery 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7426189/)
17. [Giacino JT et al. Amantadine for severe traumatic brain injury, N Engl J Med 2012](https://doi.org/10.1056/NEJMoa1102609)
18. [HEMOTION: liberal or restrictive transfusion in traumatic brain injury, N Engl J Med 2024](https://pubmed.ncbi.nlm.nih.gov/38869931/)
19. [TRAIN: restrictive versus liberal transfusion in acute brain injury, JAMA 2024](https://pubmed.ncbi.nlm.nih.gov/39382241/)
20. [TRAIN secondary analysis in traumatic brain injury, JAMA Netw Open 2026](https://pubmed.ncbi.nlm.nih.gov/42709438/)
21. [Cooper DJ et al. Decompressive craniectomy in diffuse TBI (DECRA), N Engl J Med 2011](https://doi.org/10.1056/NEJMoa1102077)
22. [Hutchinson PJ et al. Decompressive craniectomy for traumatic intracranial hypertension (RESCUEicp), N Engl J Med 2016](https://pubmed.ncbi.nlm.nih.gov/27602507/)
23. [Hutchinson PJ et al. Craniotomy or craniectomy for acute subdural haematoma (RESCUE-ASDH), N Engl J Med 2023](https://pubmed.ncbi.nlm.nih.gov/37092792/)
24. [OXY-TC: brain oxygen and ICP monitoring in severe TBI, Lancet Neurol 2023](https://pubmed.ncbi.nlm.nih.gov/37863590/)
25. [BOOST-3, ClinicalTrials.gov NCT03754114](https://clinicaltrials.gov/study/NCT03754114)
26. [Andrews PJD et al. Hypothermia for intracranial hypertension (Eurotherm3235), N Engl J Med 2015](https://doi.org/10.1056/NEJMoa1507581)
27. [POLAR: early prophylactic hypothermia in severe TBI, JAMA 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6583488/)
28. [COBI: continuous hyperosmolar therapy in TBI, JAMA 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8150692/)
29. [Decompressive craniectomy in TBI: meta-analysis, Crit Care Resusc 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13676264/)
30. [Chesnut RM et al. A trial of intracranial-pressure monitoring in traumatic brain injury (BEST:TRIP), N Engl J Med 2012](https://doi.org/10.1056/NEJMoa1207363)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
