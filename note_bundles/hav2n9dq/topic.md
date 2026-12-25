<!-- hcm-bundle: right-heart-failure-icu | uid: hav2n9dq | rev: 0 | dialect: 1 -->
---
title: "Right Heart Failure in the ICU: physiology, diagnosis and management"
h1: "💙 Right Heart Failure and its Management"
subtitle: "DrNB / DM Critical Care · RV physiology, the failure spiral, echo and catheter criteria, preload, perfusion pressure, inotropes, pulmonary vasodilators, RV-protective ventilation, PE, RV infarction, ARDS, pulmonary hypertension and mechanical support"
system: "Cardiology"
subtopic: "Acute Heart Failure"
chips: ["HFSA statement 2026", "ESC 2026", "AHA/ACC PE 2026", "PAPi <1.5", "CVP/PCWP >0.86", "Norepinephrine first", "RV-protective ventilation", "RVAD · VA-ECMO"]
footer: "Sources: 2026 HFSA statement on right heart failure, 2026 ESC heart failure guideline, 2026 AHA/ACC pulmonary embolism guideline, European Heart Journal 2025 and Intensive Care Medicine 2018 reviews, and the studies listed under Sources; retrieved 2026-12-25 · Educational summary, confirm with local protocol."
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** the failing right ventricle dies from **too much volume, too much afterload and too little coronary perfusion**. Treat the cause first (embolism, infarction, ARDS, pulmonary hypertension). Then: stop routine fluids and decongest, raise systemic pressure with **norepinephrine**, add an **inotrope** if output stays low, lower pulmonary resistance (oxygen, normal pH, low airway pressure, inhaled vasodilator), restore sinus rhythm, and escalate early to **mechanical support**.

- **RV dysfunction** is an imaging or biomarker abnormality. **RV failure** is that dysfunction with congestion or low output. **Acute cor pulmonale** is RV dysfunction from a sudden rise in afterload.[^7]
- It complicates more than 25–30% of admissions for acute decompensated heart failure and is nearly universal in advanced pulmonary hypertension.[^2]
- The 2026 HFSA statement treats it as a distinct syndrome with three treatment pillars: **preload, afterload, and contractility with perfusion**.[^2]

::: grid g2
::: card red
#### Do not

- Give repeated fluid boluses to a dilated RV
- Intubate without a vasopressor running
- Tolerate PaCO₂ above 60 mmHg or acidosis
- Use phenylephrine as the main vasopressor
- Give nitrates or diuretics in preload-dependent RV infarction
:::

::: card green
#### Do

- Find and treat the cause first
- Repeat bedside echo after each intervention
- Keep systemic pressure above pulmonary artery pressure
- Target CVP 8–12 mmHg when congested
- Call the shock team early
:::
:::

## Physiology and the failure spiral {#physio toc="Physiology"}

::: grid g2
::: card blue
#### The normal right ventricle

- Thin-walled volume pump into a low-resistance circuit; normal supine CVP is 0–6 mmHg.[^1]
- Coupling of contractility to afterload (Ees/Ea) is normally 1.5–2; uncoupling starts below about 0.7–1.0.[^1]
- An unprepared RV cannot generate a systolic pulmonary pressure above about 50–60 mmHg.[^1]
- The right coronary artery normally perfuses it in **both systole and diastole**.[^4]
:::

::: card purple
#### What follows from this

- The RV tolerates volume better than pressure, and tolerates sudden pressure worst.
- A systolic PA pressure above 60 mmHg with a thick RV wall means the disease is chronic.
- When RV pressure approaches aortic pressure, systolic coronary flow stops, so systemic systolic pressure must stay above RV systolic pressure.[^13]
- The shared septum generates part of RV pressure, so an empty or failing LV worsens the RV.[^6]
:::
:::

::: figure rv-spiral alt="Vicious cycle of right ventricular failure from raised afterload through dilatation, septal shift, low output and ischaemia"
Figure 1. The RV failure spiral. Treatment breaks it at several points at once.[^1][^6]
<svg viewBox="0 0 420 330">
<defs><marker id="r1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="12" y="10" width="180" height="75" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="102" y="38" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">1  High afterload</text>
<text x="102" y="54" font-size="12" fill="var(--ink)" text-anchor="middle">or weak contraction</text>
<text x="102" y="68" font-size="12" fill="var(--ink)" text-anchor="middle">embolism, ARDS, infarct</text>
<rect x="228" y="10" width="180" height="75" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="318" y="38" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">2  RV dilates</text>
<text x="318" y="54" font-size="12" fill="var(--ink)" text-anchor="middle">tricuspid regurgitation</text>
<text x="318" y="68" font-size="12" fill="var(--ink)" text-anchor="middle">CVP rises</text>
<rect x="228" y="125" width="180" height="75" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="318" y="152" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">3  Septum shifts left</text>
<text x="318" y="168" font-size="12" fill="var(--ink)" text-anchor="middle">left ventricle</text>
<text x="318" y="184" font-size="12" fill="var(--ink)" text-anchor="middle">underfills</text>
<rect x="228" y="240" width="180" height="75" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="318" y="268" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">4  Cardiac output falls</text>
<text x="318" y="284" font-size="12" fill="var(--ink)" text-anchor="middle">systemic</text>
<text x="318" y="298" font-size="12" fill="var(--ink)" text-anchor="middle">hypotension</text>
<rect x="12" y="240" width="180" height="75" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="102" y="268" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">5  RV ischaemia</text>
<text x="102" y="284" font-size="12" fill="var(--ink)" text-anchor="middle">low coronary pressure</text>
<text x="102" y="298" font-size="12" fill="var(--ink)" text-anchor="middle">high wall tension</text>
<rect x="12" y="125" width="180" height="75" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="102" y="152" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">6  RV weaker still</text>
<text x="102" y="168" font-size="12" fill="var(--ink)" text-anchor="middle">congested kidney,</text>
<text x="102" y="184" font-size="12" fill="var(--ink)" text-anchor="middle">liver and gut</text>
<path d="M192,47 L228,47" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r1)"/>
<path d="M318,85 L318,125" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r1)"/>
<path d="M318,200 L318,240" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r1)"/>
<path d="M228,277 L192,277" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r1)"/>
<path d="M102,240 L102,200" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r1)"/>
<path d="M102,125 L102,85" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r1)"/>
</svg>
:::

::: formula
RV coronary perfusion depends on aortic pressure − RV pressure
:::

::: formula
Systemic perfusion pressure = MAP − CVP
:::

- With a MAP of 65 mmHg and a CVP of 20 mmHg, organ perfusion pressure is only 45 mmHg. Congestion injures kidney, liver and gut from the venous side.
- In critically ill patients with precapillary pulmonary hypertension, a MAP target of **60 mmHg + CVP** was associated with less kidney injury and lower in-hospital mortality than fixed targets.[^4]

## Causes {#causes}

| Mechanism | Causes | Clue |
| --- | --- | --- |
| Sudden pressure overload | Pulmonary embolism, ARDS, high airway pressure, hypoxia, hypercapnia, acidosis | Thin dilated RV, D-shaped septum in systole |
| Pressure overload on chronic disease | Pulmonary arterial hypertension, chronic thromboembolic disease, chronic lung disease, left heart disease | RV wall above 5 mm, very high PA pressure |
| Loss of contractility | RV infarction, myocarditis, sepsis, post-cardiotomy, after LVAD | Low PA pressure with high CVP |
| Volume overload | Tricuspid or pulmonary regurgitation, left-to-right shunt, excess fluid | D-shaped septum mainly in diastole |
| Mimics | Tamponade, constriction, tension pneumothorax, hypovolaemia with a chronic RV | Echo and lung ultrasound |

- RV infarction complicates about 30–50% of inferior infarctions, almost always from proximal right coronary occlusion.[^1]
- Acute cor pulmonale occurs in 22% of ventilated ARDS.[^9]
- ESC 2026: exclude **pulmonary embolism** and **RV infarction** first in any decompensated right heart failure.[^3]

> [!warn] **Pitfall:** positive pressure ventilation makes RV failure more frequent in the ICU, and fluid rarely raises its output.[^5] Look at the ventilator and the fluid chart before adding a drug.

## Diagnosis {#dx toc="Diagnosis"}

Suspect it in shock with raised JVP and clear lungs, or when a patient worsens after fluid or after PEEP is raised. Supporting signs are hepatomegaly, rising bilirubin and creatinine, and oedema.

::: tabs dx
::: tab echo on "Echo"
#### Bedside echo
{: .ptitle}

| Question | Abnormal finding |
| --- | --- |
| Is it dilated? | RV basal diameter >41 mm; RV/LV area ratio >1 |
| Is it contracting? | TAPSE <17 mm; S′ <9.5 cm/s; fractional area change <35% |
| Is afterload high? | TR velocity >2.8 m/s; PA acceleration time <105 ms |
| Is it uncoupled? | TAPSE/PASP <0.55 mm/mmHg |
| Is it congested? | IVC >21 mm with <50% collapse; VExUS grade |
| Is flow low? | RVOT VTI <12 cm (normal above 18 cm) |
| Is it chronic? | RV free wall >5 mm |

Cut-offs from the European Heart Journal 2025 and Lung 2025 reviews.[^1][^4]
{: .small}
:::

::: tab sev "Severity"
#### Grading systolic function
{: .ptitle}

| Measure | Mild | Moderate | Severe |
| --- | --- | --- | --- |
| TAPSE (cm) | ≤1.7 to >1.3 | ≤1.3 to >1.0 | ≤1.0 |
| Fractional area change (%) | ≤35 to >29 | ≤29 to >22 | ≤22 |
| S′ (cm/s) | ≤9.5 to >7.2 | ≤7.2 to >5.0 | ≤5.0 |

American Society of Echocardiography 2025 grades.[^4]
{: .small}
:::

::: tab other "ECG, CT, labs"
#### Other tests
{: .ptitle}

- **ECG:** right bundle branch block, T inversion in V1–V4, right axis; ST elevation in V4R (V3R–V6R) for RV infarction.[^11]
- **CT:** RV/LV diameter ratio above 1; clot; signs of chronic thromboembolic disease.
- **Labs:** natriuretic peptide, troponin, lactate, creatinine, bilirubin, ALP, GGT.
:::
:::

> [!warn] **Pitfall:** a dilated IVC alone does not prove venous congestion in a ventilated patient. Combine it with hepatic, portal and renal vein Doppler (VExUS) or a measured CVP.

## Pulmonary artery catheter {#pac toc="Catheter"}

::: formula
PAPi = (PA systolic − PA diastolic) ÷ CVP
:::

| Index | RV failure signal | What it tells you |
| --- | --- | --- |
| CVP | ≥12 mmHg, or a rise of ≥5 mmHg with fluid | Excess preload, RV on its flat curve[^1] |
| CVP/PCWP | >0.86 | RV failing out of proportion to the LV[^1] |
| PAPi | <1.5 | Poor RV pulsatile performance[^1] |
| Cardiac index | Low, with high CVP | Congestion plus low output |

| Pattern | CVP | PA pressure | PCWP | Think of |
| --- | --- | --- | --- | --- |
| Afterload failure | High | High | Normal or low | Embolism, pulmonary arterial hypertension, ARDS |
| Pump failure | High | Low or normal | Normal or low | RV infarction, post-cardiotomy |
| Left heart disease | High | High | High | LV failure, mitral disease |

> [!pearl] **Pearl:** PA pressure that **falls** while CVP rises is a bad sign. The RV can no longer generate pressure, and a "better" PA pressure means worse failure.

## Management framework {#mgmt toc="Management"}

::: figure rv-management alt="Stepwise management of acute right heart failure: cause, preload, pressure, contractility, afterload, rhythm and mechanical support"
Figure 2. Stepwise bedside management. Steps overlap; do not wait for one to fail.[^1][^2]
<svg viewBox="0 0 420 566">
<defs><marker id="r2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="10" width="380" height="45" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="30" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Shock, high CVP, dilated RV</text>
<text x="210" y="46" font-size="12" fill="var(--ink)" text-anchor="middle">echo now; exclude tamponade and tension</text>
<path d="M210,55 L210,73" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="73" width="380" height="45" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="93" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Reverse the cause</text>
<text x="210" y="109" font-size="12" fill="var(--ink)" text-anchor="middle">reperfuse embolism or infarct; fix the ventilator</text>
<path d="M110,118 L110,138" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<path d="M310,118 L310,138" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="138" width="180" height="75" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="110" y="158" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Congested</text>
<text x="110" y="174" font-size="12" fill="var(--ink)" text-anchor="middle">CVP ≥12 mmHg</text>
<text x="110" y="189" font-size="12" fill="var(--ink)" text-anchor="middle">diuretic, then</text>
<text x="110" y="204" font-size="12" fill="var(--ink)" text-anchor="middle">ultrafiltration</text>
<rect x="220" y="138" width="180" height="75" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="310" y="158" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Low CVP, not congested</text>
<text x="310" y="174" font-size="12" fill="var(--ink)" text-anchor="middle">one small bolus</text>
<text x="310" y="189" font-size="12" fill="var(--ink)" text-anchor="middle">stop if CVP rises</text>
<text x="310" y="204" font-size="12" fill="var(--ink)" text-anchor="middle">more than 5 mmHg</text>
<path d="M110,213 L110,235" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<path d="M310,213 L310,235" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="235" width="380" height="45" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="255" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Perfusion pressure</text>
<text x="210" y="271" font-size="12" fill="var(--ink)" text-anchor="middle">norepinephrine, then vasopressin</text>
<path d="M210,280 L210,300" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="300" width="380" height="45" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="320" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Output still low</text>
<text x="210" y="336" font-size="12" fill="var(--ink)" text-anchor="middle">dobutamine or milrinone</text>
<path d="M210,345 L210,365" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="365" width="380" height="60" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="385" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">Lower RV afterload</text>
<text x="210" y="401" font-size="12" fill="var(--ink)" text-anchor="middle">oxygen, PaCO₂ &lt;60 mmHg, plateau &lt;27 cmH₂O</text>
<text x="210" y="416" font-size="12" fill="var(--ink)" text-anchor="middle">inhaled nitric oxide 5–40 ppm</text>
<path d="M210,425 L210,445" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="445" width="380" height="45" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="465" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Restore sinus rhythm and AV synchrony</text>
<text x="210" y="481" font-size="12" fill="var(--ink)" text-anchor="middle">cardiovert or pace early</text>
<path d="M210,490 L210,510" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#r2)"/>
<rect x="20" y="510" width="380" height="45" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="530" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Refractory: RV device or VA-ECMO</text>
<text x="210" y="546" font-size="12" fill="var(--ink)" text-anchor="middle">bridge to a named destination</text>
</svg>
:::

::: algo
- **1 · Cause**Embolism, RV infarct, ARDS, PH crisis, tamponade => **Act**Reperfuse, relieve or drain now. Supportive care only buys time.
- **2 · Preload**CVP, VExUS, response to a small bolus => **Act**Congested: loop diuretic, then ultrafiltration. Empty: one small bolus with reassessment.
- **3 · Perfusion pressure**MAP low, or systemic pressure close to PA pressure => **Act**Norepinephrine first; add vasopressin.
- **4 · Contractility**Output low despite adequate pressure => **Act**Dobutamine or milrinone.
- **5 · Afterload**Hypoxia, hypercapnia, acidosis, high airway pressure => **Act**Correct each one, then an inhaled pulmonary vasodilator.
- **6 · Rhythm**AF, flutter, AV block, bradycardia => **Act**Cardiovert early; pace to restore AV synchrony.
- **7 · Refractory**Rising lactate or a second inotrope needed => **Act**Mechanical support as a bridge, if there is a destination.
:::

### Preload: when to give and when to remove

- **Give fluid only if** the patient is hypotensive, CVP is low and there is no venous congestion on ultrasound. Use a mini-challenge of 100 mL over 1 minute and re-image.[^7]
- **Stop** if CVP rises by more than 5 mmHg or stroke volume does not improve.[^1]
- **Exceptions that may need volume:** RV infarction with a low CVP, true hypovolaemia, septic vasodilatation.[^4]
- **Remove fluid** when congested. Start an IV loop diuretic at an adequate dose, check spot urine sodium at 2 h (goal above 50–70 mmol/L), and aim for a urine output of 100–150 mL/h.[^4]
- **Diuretic resistance:** add acetazolamide or a thiazide; if congestion persists, use ultrafiltration, or renal replacement therapy when there is acute kidney injury.[^1]
- Hypotension is not a reason to withhold decongestion: support MAP with a vasopressor and continue.[^4]

## Drugs {#drugs}

| Drug | Dose | Effect on the RV | Caution |
| --- | --- | --- | --- |
| Norepinephrine | 0.01–1 µg/kg/min | Raises MAP and coronary perfusion, mild inotropy | High doses may raise pulmonary resistance |
| Vasopressin | 0.01–0.04 U/min | Raises systemic but not pulmonary resistance | Digital and gut ischaemia at higher doses |
| Epinephrine | 0.01–0.1 µg/kg/min | Inotropy with pressure | Arrhythmia, lactate rise |
| Dobutamine | Start 2–5 µg/kg/min | Inotropy; pulmonary resistance unchanged at low dose | Above 10 µg/kg/min: tachycardia, hypotension |
| Milrinone | 0.375–0.75 µg/kg/min, no bolus in shock | Inotropy and pulmonary vasodilatation | Hypotension; accumulates in renal failure |
| Levosimendan | 0.1–0.2 µg/kg/min | Inotropy, pulmonary vasodilatation | Hypotension; long-acting metabolite |
| Inhaled nitric oxide | 5–40 ppm | Selective pulmonary vasodilator | Rebound on abrupt withdrawal, methaemoglobin |

Doses from the European Heart Journal 2025, Lung 2025 and ICU reviews.[^1][^4][^7]
{: .small}

- **Vasopressor order:** norepinephrine first, vasopressin early as the second agent. In embolism, add a second agent above 15 µg/min of norepinephrine rather than climbing further.[^8]
- **Avoid:** phenylephrine (pulmonary vasoconstriction, reflex bradycardia), dopamine (arrhythmia) and angiotensin II (raises pulmonary resistance).[^4]
- **Dobutamine or milrinone?** Prefer dobutamine when pressure is low, milrinone when pulmonary pressure is high and MAP is secure. After bypass, a 2026 randomised comparison found similar recovery, with more norepinephrine needed on milrinone.[^15]
- **Inotropes** are for hypoperfusion only; ESC 2026 grades them Class 2b.[^3]

> [!warn] **Pitfall:** do not start sildenafil, prostacyclin or another pulmonary vasodilator in RV failure caused by **left** heart disease. Extra flow into a stiff left ventricle causes pulmonary oedema.

## Airway and ventilation {#vent toc="Ventilation"}

::: grid g2
::: card teal
#### RV-protective settings

- Plateau pressure <27 cmH₂O[^7]
- Driving pressure <18 cmH₂O, lower if possible[^7]
- PaCO₂ <60 mmHg, and avoid acidosis[^7]
- Correct hypoxaemia promptly; it constricts pulmonary arteries
- Lowest PEEP that keeps the lung open
- Prone when PaO₂/FiO₂ <150 mmHg: it recruits lung **and** unloads the RV
:::

::: card red
#### Intubation can cause arrest

- Induction removes sympathetic tone, positive pressure cuts venous return and raises RV afterload.
- Prefer high-flow nasal oxygen if it is safe to wait.
- Start norepinephrine **before** induction, with an arterial line.
- Reduced-dose ketamine or etomidate; avoid propofol boluses.
- Most experienced operator, no apnoea, gentle first breaths.
- Have ECMO available when the RV is failing severely.
:::
:::

- In acute embolism, the 2026 AHA/ACC guideline gives Class 3 (harm) to deep sedation and mechanical ventilation unless clinically indicated, and Class 1 to having vasopressors, inotropes or VA-ECMO available when sedation for intubation is needed.[^8]
- In ARDS, four findings predict acute cor pulmonale: pneumonia, PaO₂/FiO₂ <150 mmHg, PaCO₂ ≥48 mmHg, driving pressure ≥18 cmH₂O. With two or more, do an echo.[^9][^7]

## Specific scenarios {#scenarios toc="Scenarios"}

::: tabs sc
::: tab pe on "Embolism"
#### Acute pulmonary embolism
{: .ptitle}

| AHA/ACC 2026 category | Meaning |
| --- | --- |
| A | Subclinical, incidental |
| B | Symptomatic, low severity score |
| C | Symptomatic, elevated severity score, with or without RV dysfunction or biomarkers |
| D | Incipient cardiopulmonary failure: transient hypotension (D1), or with hypoperfusion (D2) |
| E | Cardiopulmonary failure: cardiogenic shock (E1); refractory shock or arrest (E2) |

- **E1:** systemic thrombolysis, catheter therapy or surgical embolectomy is reasonable (Class 2a). **D1–D2:** may be considered (Class 2b).[^8]
- **A to C2:** systemic thrombolysis is harmful (Class 3).[^8]
- **D2 to E2:** vasopressors and/or inotropes are recommended (Class 1). Boluses of 500 mL or less, only when preload is in doubt.[^8]
- **E2:** VA-ECMO is reasonable where available (Class 2a).[^8]
:::

::: tab mi "RV infarction"
#### RV infarction
{: .ptitle}

- Inferior STEMI with hypotension, clear lungs, raised JVP and ST elevation in V4R.
- **Reperfuse at once.**[^10] The RV often recovers fully because its oxygen demand is low and collaterals are good.
- One small fluid bolus if CVP is low, then stop. Avoid nitrates, diuretics and opioids that vasodilate.
- Keep AV synchrony: atropine, then AV sequential pacing; cardiovert AF early.
- Persistent shock: norepinephrine, dobutamine, then a percutaneous RV device.
:::

::: tab ph "PH crisis"
#### Decompensated pulmonary hypertension
{: .ptitle}

- Find the trigger: infection, arrhythmia, missed drugs, embolism, anaemia, pregnancy.
- **Never stop** chronic prostacyclin or other pulmonary vasodilators; replace oral drugs with IV or inhaled forms.
- Diurese, keep systemic pressure above pulmonary pressure, cardiovert atrial arrhythmia, add an inhaled vasodilator.
- Avoid intubation if at all possible.
- Early call to a pulmonary hypertension and transplant centre; VA-ECMO as a bridge to recovery or transplant.
:::

::: tab lv "Post-LVAD"
#### After LVAD or cardiotomy
{: .ptitle}

- The LVAD increases venous return and pulls the septum leftward, so an RV that was coping can fail.
- Lower pump speed until the septum is midline, start inhaled nitric oxide and milrinone, and avoid excess transfusion.
- Decide on RV support in theatre rather than after hours of rising inotropes.
- Severe RV dysfunction despite euvolaemia is a contraindication to an isolated LVAD.[^3]
:::
:::

## Mechanical support {#mcs toc="Mechanical support"}

| Device | Path | Best for | Limits |
| --- | --- | --- | --- |
| Percutaneous RV pump (Impella RP) | IVC to pulmonary artery | RV infarction, post-LVAD | No oxygenation; weak when pulmonary resistance is very high |
| Dual-lumen RA-to-PA cannula (ProtekDuo) | Internal jugular vein to pulmonary artery | Longer support, walking patient, oxygenator can be added | Needs jugular access |
| VA-ECMO | Vein to artery | Embolism, arrest, biventricular or lung failure | Raises LV afterload; bleeding, limb ischaemia |
| Surgical RVAD | RA to pulmonary artery | Post-cardiotomy | Sternotomy |

- **Choose by the problem:** RV pump failure with good lungs suits a RA-to-PA device; high pulmonary resistance or arrest suits VA-ECMO, which bypasses the lungs.
- **Before the device, name the destination:** recovery, transplant, durable device or decision.

::: trial
tag neutral: Single-arm study
t: RECOVER RIGHT (Impella RP)
meta: J Heart Lung Transplant 2015 · n = 30 · refractory RV failure after LVAD, cardiotomy or MI
row: Cardiac index rose from 1.8 to 3.3 L/min/m² and CVP fell from 19.2 to 12.6 mmHg; 30-day survival 73.3%[^12]
take: **Take-home:** immediate haemodynamic benefit; no randomised survival evidence.
:::

::: trial
tag neutral: Meta-analysis
t: Temporary RV support devices (Elghazaly)
meta: Artif Organs 2026 · 4653 patients · mostly post-LVAD
row: Survival to discharge 60.4%; successful weaning 60.6%; bleeding 36.5%, renal complications 46.6%, stroke 14.5%[^14]
take: **Take-home:** six in ten survive, at a high complication cost.
:::

## Chronic right heart failure {#chronic toc="Chronic"}

| Feature | Acute | Chronic |
| --- | --- | --- |
| RV wall | Thin, dilated | Thick (above 5 mm), then dilated |
| PA systolic pressure | Rarely above 60 mmHg | Can be very high |
| Main picture | Shock, clear lungs | Oedema, ascites, cachexia |
| First step | Reverse the cause, restore perfusion | Diuretics and treat the cause |

- **Left heart disease:** guideline therapy for the LV and decongestion. Pulmonary arterial hypertension drugs are not used.
- **Pulmonary arterial hypertension:** combination targeted therapy at an expert centre.
- **Chronic thromboembolic disease:** lifelong anticoagulation, endarterectomy or balloon angioplasty.
- **Severe tricuspid regurgitation:** transcatheter treatment improves quality of life but has not reduced death at 1 year.[^3]
- **Lung disease:** oxygen, non-invasive ventilation for hypoventilation.

## One-liners {#pearls toc="One-liners"}

- Shock with clear lungs and a full neck vein: think right ventricle, tamponade, tension.
- The best drug for the right ventricle is often norepinephrine.
- If fluid did not help the first time, it will harm the second time.
- Hypercapnia, hypoxia and acidosis are pulmonary vasoconstrictors you can switch off.
- AF costs the failing RV its atrial kick; cardiovert before the pressure falls.
- A falling PA pressure with a rising CVP is a dying right ventricle.

## Sources {#sources}

::: refs
1. [Giannakoulas G et al. Acute right ventricular failure: pathophysiology, aetiology, assessment, and management. Eur Heart J 2025;46:2520](https://doi.org/10.1093/eurheartj/ehaf215)
2. [Kanwar MK et al. HFSA scientific statement on right heart failure. J Card Fail 2026](https://doi.org/10.1016/j.cardfail.2026.04.026)
3. [2026 ESC Guidelines for the management of heart failure. Eur Heart J 2026;47(38):5346](https://academic.oup.com/eurheartj/article/47/38/5346/8766302)
4. [Dodi AE, Jacobs M et al. Acute right ventricular failure in the medical ICU. Lung 2025;203:107](https://doi.org/10.1007/s00408-025-00862-y)
5. [Vieillard-Baron A et al. Diagnostic workup, etiologies and management of acute right ventricle failure. Intensive Care Med 2018](https://doi.org/10.1007/s00134-018-5172-2)
6. [Harjola VP et al. Contemporary management of acute right ventricular failure: HFA and ESC working group statement. Eur J Heart Fail 2016](https://doi.org/10.1002/ejhf.478)
7. [Grignola JC, Domingo E. Acute right ventricular dysfunction in intensive care unit. Biomed Res Int 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5671685)
8. [Creager MA et al. 2026 AHA/ACC multisociety guideline for acute pulmonary embolism in adults. Circulation 2026;153:e977](https://doi.org/10.1161/CIR.0000000000001415)
9. [Mekontso Dessap A et al. Acute cor pulmonale during protective ventilation for ARDS. Intensive Care Med 2016;42:862](https://doi.org/10.1007/s00134-015-4141-2)
10. [Rao SV et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI guideline for acute coronary syndromes. Circulation 2025;151:e771](https://doi.org/10.1161/CIR.0000000000001309)
11. [Fifth Universal Definition of Myocardial Infarction (2026). Circulation 2026](https://doi.org/10.1161/CIR.0000000000001477)
12. [Anderson MB et al. RECOVER RIGHT study of the Impella RP device. J Heart Lung Transplant 2015;34:1549](https://doi.org/10.1016/j.healun.2015.08.018)
13. [Ventetuolo CE, Klinger JR. Management of acute right ventricular failure in the ICU. Ann Am Thorac Soc 2014](https://doi.org/10.1513/AnnalsATS.201312-446FR)
14. [Elghazaly et al. Temporary RV mechanical support devices: systematic review and meta-analysis. Artif Organs 2026](https://doi.org/10.1111/aor.70256)
15. [Hegazy et al. Milrinone versus dobutamine for RV dysfunction after cardiopulmonary bypass. J Cardiothorac Vasc Anesth 2026;40:3513](https://doi.org/10.1053/j.jvca.2026.07.015)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
