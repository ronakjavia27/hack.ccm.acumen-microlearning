<!-- hcm-bundle: ascites-sbp | uid: tvbn4ynk | rev: 0 | dialect: 1 -->
---
title: "Ascites and Spontaneous Bacterial Peritonitis in the ICU — aetiology, pathophysiology, work-up, management and complications"
h1: "💧 Ascites and Spontaneous Bacterial Peritonitis"
subtitle: "Critical care hepatology · aetiology and pathophysiology, ascitic fluid work-up, diuretics and paracentesis, refractory ascites, SBP diagnosis, antibiotics, albumin and prophylaxis, HRS-AKI and complications"
system: "Hepatology"
subtopic: "Cirrhosis"
chips: ["SAAG", "Diagnostic paracentesis", "Diuretics", "Large-volume paracentesis", "Refractory ascites and TIPS", "SBP", "Albumin", "Prophylaxis", "HRS-AKI"]
footer: "Sources: AASLD 2021 practice guidance, EASL 2018 decompensated cirrhosis guideline, BSG 2020 ascites guideline, ICA-ADQI 2024 consensus, Sort 1999, Piano 2016, Bureau 2017, ANSWER, PRECIOSA, ATTIRE, CONFIRM; retrieved 2026-12-15 · Educational summary, confirm with local protocol."
---

## Overview {#overview toc="Overview"}

> [!pearl] **In 30 seconds:** Ascites in cirrhosis is portal hypertension plus splanchnic vasodilation and renal sodium retention. Tap every new or admitted ascites: **SAAG ≥1.1 g/dL** means portal hypertension, **neutrophils ≥250/mm³** means SBP, and the culture goes into blood culture bottles at the bedside. Treat with 87–113 mmol/day sodium restriction and spironolactone with or without furosemide, use large-volume paracentesis with albumin for tense ascites, and consider covered TIPS when ascites recurs. SBP needs a cephalosporin (a broader drug if nosocomial or critically ill) plus albumin 1.5 g/kg on day 1 and 1 g/kg on day 3, then secondary prophylaxis. A rising creatinine means stop diuretics and nephrotoxins and think of HRS-AKI.[^1][^3]

Ascites is usually the first decompensating event of cirrhosis: 5%–10% of patients with compensated cirrhosis develop it each year, and 5-year survival falls from 80% to 30% once it appears.[^1] Patients with ascites are also prone to bacterial infection, electrolyte abnormalities, hepatorenal syndrome and hepatic encephalopathy.[^1]

::: kv
- SAAG ≥1.1 g/dL = portal hypertension
- Neutrophils ≥250/mm³ = SBP
- Spironolactone 100 mg up to 400 mg
- LVP over 5 L: albumin 6–8 g per litre removed
- SBP: albumin 1.5 g/kg then 1 g/kg
:::

::: grid g2
::: card teal
#### ICU presentations

- Tense ascites that limits ventilation or renal perfusion
- Fever, shock, encephalopathy or AKI in a patient with ascites
- Variceal or other GI bleeding in a cirrhotic patient with ascites
- Refractory ascites needing repeated paracentesis
:::

::: card blue
#### Note map

- Aetiology and pathophysiology
- Investigations and the ascitic fluid work-up
- Ascites management and refractory ascites
- SBP: diagnosis, treatment, prophylaxis
- HRS-AKI and other complications
:::
:::

## Aetiology {#etio toc="Aetiology"}

The first question is whether the ascites is due to portal hypertension. The serum–ascites albumin gradient (SAAG) answers it: a value of 1.1 g/dL (11 g/L) or more ascribes the ascites to portal hypertension.[^2][^3]

::: formula
SAAG = serum albumin − ascitic fluid albumin (same day); SAAG ≥1.1 g/dL = portal hypertension
:::

| Group | Causes | Ascitic fluid clues |
| --- | --- | --- |
| SAAG ≥1.1 g/dL, ascitic protein <2.5 g/dL (sinusoidal) | Cirrhosis of any cause (alcohol, hepatitis B or C, metabolic, autoimmune), alcohol-associated hepatitis, massive liver metastases, sinusoidal obstruction syndrome | Low protein; protein <1.5 g/dL marks a high SBP risk |
| SAAG ≥1.1 g/dL, ascitic protein ≥2.5 g/dL (post-sinusoidal) | Right heart failure, constrictive pericarditis, Budd–Chiari syndrome | High protein; BNP when a cardiac cause is suspected |
| SAAG <1.1 g/dL (non-portal) | Peritoneal carcinomatosis, tuberculous peritonitis, pancreatic ascites, nephrotic syndrome, serositis | Cytology; ADA for TB; amylase >1000 IU/L for pancreatic ascites |

In a patient with known cirrhosis, look for what pushed them into decompensation:

- Infection, above all SBP
- Gastrointestinal bleeding
- Alcohol relapse or alcohol-associated hepatitis
- Hepatocellular carcinoma or portal vein thrombosis
- Excess dietary sodium or stopped diuretics
- Nephrotoxic drugs: NSAIDs, ACE inhibitors, angiotensin receptor blockers

> [!warn] **Pitfall:** A SAAG ≥1.1 g/dL does not exclude a second cause. Tuberculous peritonitis and malignancy can coexist with cirrhosis (mixed ascites), so a lymphocyte-predominant fluid or a raised ADA in a cirrhotic patient needs further work-up.

## Pathophysiology {#patho toc="Pathophysiology"}

Portal hypertension drives splanchnic arterial vasodilation, largely through nitric oxide. The effective arterial blood volume falls, so the renin–angiotensin–aldosterone system, the sympathetic nervous system and vasopressin (ADH) are activated. The kidney retains sodium and water; the expanded plasma volume, high sinusoidal pressure and increased lymph formation push fluid into the peritoneal cavity.[^1]

- **Dilutional hyponatraemia:** ADH raises aquaporin-2 expression, so the kidney retains free water.
- **HRS-AKI:** the end of the same sequence, with renal vasoconstriction and low renal perfusion without structural kidney damage.
- **Refractory ascites:** appears as vasodilation worsens and cirrhotic cardiomyopathy limits the compensatory rise in cardiac output.
- **SBP:** gut bacteria translocate into a fluid with a low protein content; the infection then deepens vasodilation and precipitates HRS-AKI.

::: figure ascites-patho alt="Flowchart: portal hypertension, splanchnic vasodilation, renal sodium retention leading to ascites, hyponatraemia and HRS-AKI, with SBP as an amplifier"
Figure 1. From portal hypertension to ascites, dilutional hyponatraemia and HRS-AKI, with SBP as an amplifier.[^1]
<svg viewBox="0 0 420 482">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="60" y="10" width="300" height="40" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="34" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Cirrhosis: portal hypertension</text>
<path d="M210,50 L210,68" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="60" y="68" width="300" height="48" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="88" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Splanchnic arterial vasodilation</text>
<text x="210.0" y="104" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">nitric oxide mediated</text>
<path d="M210,116 L210,134" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="60" y="134" width="300" height="40" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210.0" y="158" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Low effective arterial volume</text>
<path d="M210,174 L210,192" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="60" y="192" width="300" height="48" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="212" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">RAAS, sympathetic and ADH activation</text>
<text x="210.0" y="228" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">vasoconstriction and water retention</text>
<path d="M210,240 L210,258" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="60" y="258" width="300" height="40" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="282" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Renal sodium and water retention</text>
<path d="M210,298 L70,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M210,298 L210,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M210,298 L350,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="330" width="120" height="52" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="70.0" y="352" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Ascites</text>
<text x="70.0" y="368" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">fluid leak</text>
<rect x="150" y="330" width="120" height="52" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="352" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Hyponatraemia</text>
<text x="210.0" y="368" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">dilutional</text>
<rect x="290" y="330" width="120" height="52" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="350.0" y="352" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">HRS-AKI</text>
<text x="350.0" y="368" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">renal hypoperfusion</text>
<path d="M70,382 L70,408" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M350,408 L350,382" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="408" width="400" height="64" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210.0" y="428" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Gut bacterial translocation causes SBP</text>
<text x="210.0" y="444" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">SBP deepens vasodilation</text>
<text x="210.0" y="460" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">and precipitates HRS-AKI</text>
</svg>
:::

> [!warn] **Pitfall:** Ascites in cirrhosis is not simple fluid overload. The circulation is underfilled, so aggressive diuresis, large-volume paracentesis without albumin and nephrotoxins all push the patient towards AKI.

## Clinical features and investigations {#ix toc="Investigations"}

Ascites presents with abdominal distension, weight gain, flank bulging and shifting dullness, often with leg oedema, an umbilical hernia or dyspnoea from tense ascites or hepatic hydrothorax. Grade it by examination and ultrasound.[^2]

| Grade | Finding | Treatment |
| --- | --- | --- |
| 1 (mild) | Detectable only by ultrasound | No specific treatment |
| 2 (moderate) | Moderate symmetrical abdominal distension | Sodium restriction and diuretics |
| 3 (large) | Marked abdominal distension | Large-volume paracentesis, then sodium restriction and diuretics |

### Diagnostic paracentesis

- Tap every patient with new-onset ascites, worsening distension, an admission to hospital with ascites, or any decompensation: GI bleeding, shock, fever or systemic inflammation, GI symptoms, encephalopathy, worsening liver or kidney function.[^1][^3][^4]
- Do it without delay and before antibiotics, with ultrasound guidance when available.
- No routine prothrombin time or platelet count, and no prophylactic plasma or platelets, before paracentesis.[^3]

| Test | Purpose | Interpretation |
| --- | --- | --- |
| Neutrophil (PMN) count | Diagnose SBP | ≥250/mm³ = SBP (manual or automated count); in blood-stained fluid subtract 1 neutrophil per 250 red cells/mm³ |
| Albumin with same-day serum albumin | SAAG | ≥1.1 g/dL = portal hypertension |
| Total protein | SBP risk and fluid type | <1.5 g/dL is an SBP risk factor and a primary prophylaxis criterion |
| Culture | Organism and sensitivities | At least 10 mL into blood culture bottles at the bedside, before antibiotics; add blood cultures |
| Glucose and LDH | Secondary peritonitis | Runyon criteria in the SBP section |
| Cytology | Peritoneal carcinomatosis | Send when malignancy is suspected |
| Amylase | Pancreatic ascites | >1000 IU/L |
| ADA | Tuberculous peritonitis | <40 IU/L helps to exclude TB |
| BNP | Cardiac ascites | When heart failure is suspected |

Blood tests and imaging: creatinine, sodium, potassium, bilirubin, INR, albumin and lactate; blood cultures; ultrasound with Doppler for portal vein thrombosis, hepatic veins and hepatocellular carcinoma; CT of the abdomen when secondary peritonitis is suspected; chest imaging for hepatic hydrothorax; echocardiography when a cardiac cause is possible.

::: figure fluid-algorithm alt="Flowchart: ascitic fluid analysis showing neutrophil count for SBP and SAAG for portal versus non-portal causes"
Figure 2. What to send from the diagnostic tap and how to read it.[^2][^3]
<svg viewBox="0 0 420 376">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="60" y="8" width="300" height="36" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="30" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Diagnostic paracentesis</text>
<path d="M210,44 L210,58" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="58" width="380" height="62" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="77" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Send every time</text>
<text x="210.0" y="93" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">neutrophil count, albumin for SAAG, total protein,</text>
<text x="210.0" y="109" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">culture in blood culture bottles at the bedside</text>
<path d="M210,120 L210,132 L6,132 L6,330" stroke="var(--muted)" stroke-width="2" fill="none"/>
<path d="M6,178 L20,178" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M6,254 L20,254" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M6,330 L20,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="146" width="380" height="64" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210.0" y="166" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Neutrophils ≥250/mm³ = SBP</text>
<text x="210.0" y="182" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">start antibiotics and albumin at once</text>
<text x="210.0" y="198" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">polymicrobial or Runyon criteria: secondary peritonitis</text>
<rect x="20" y="222" width="380" height="64" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210.0" y="242" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">SAAG ≥1.1 g/dL: portal hypertension</text>
<text x="210.0" y="258" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">cirrhosis, heart failure, Budd-Chiari syndrome</text>
<text x="210.0" y="274" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">protein under 2.5 g/dL: sinusoidal; 2.5 g/dL or more: cardiac</text>
<rect x="20" y="298" width="380" height="64" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="318" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">SAAG under 1.1 g/dL: non-portal</text>
<text x="210.0" y="334" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">carcinomatosis, TB, pancreatic, nephrotic</text>
<text x="210.0" y="350" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">cytology, ADA, amylase over 1000 IU/L</text>
</svg>
:::

> [!pearl] **Pearl:** Inoculating blood culture bottles at the bedside before antibiotics is what turns a negative ascitic culture into a positive one, and blood cultures should go as well because up to 50% of SBP patients are bacteraemic.[^5]

## Ascites management {#mx toc="Ascites management"}

::: steps
- **Sodium restriction**Moderate: 87–113 mmol sodium per day (5–6.5 g salt), no added salt, no pre-cooked meals. Do not go below 40 mmol/day.
- **Spironolactone**Start 100 mg/day, increase in 100 mg steps every 72 h to a maximum of 400 mg/day.
- **Add furosemide**40 mg/day, up to 160 mg/day, when weight loss is under 2 kg/week or hyperkalaemia develops.
- **Paracentesis**Large-volume paracentesis with albumin for grade 3 or tense ascites.
- **Recurrent or refractory**Covered TIPS or repeated paracentesis with albumin, and early transplant assessment.
:::

::: figure ascites-ladder alt="Stepwise flowchart for ascites: sodium restriction, spironolactone, furosemide, paracentesis with albumin, TIPS, then transplant or palliative care"
Figure 3. Stepwise management of ascites in cirrhosis.[^2][^3]
<svg viewBox="0 0 420 400">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="30" y="10" width="360" height="50" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="31" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">1  Sodium restriction</text>
<text x="210.0" y="47" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">87–113 mmol/day; stop NSAIDs, ACE inhibitors, ARBs</text>
<path d="M210,60 L210,76" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="30" y="76" width="360" height="50" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="97" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">2  Spironolactone 100 mg</text>
<text x="210.0" y="113" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">increase every 72 h up to 400 mg</text>
<path d="M210,126 L210,142" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="30" y="142" width="360" height="50" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="163" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">3  Add furosemide 40 mg</text>
<text x="210.0" y="179" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">up to 160 mg if response is poor</text>
<path d="M210,192 L210,208" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="30" y="208" width="360" height="50" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="229" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">4  Tense ascites: LVP plus albumin</text>
<text x="210.0" y="245" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">6–8 g albumin per litre removed over 5 L</text>
<path d="M210,258 L210,274" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="30" y="274" width="360" height="50" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210.0" y="295" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">5  Recurrent or refractory ascites</text>
<text x="210.0" y="311" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">covered TIPS, or repeat LVP plus albumin</text>
<path d="M210,324 L210,340" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="30" y="340" width="360" height="50" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210.0" y="361" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">6  Transplant assessment</text>
<text x="210.0" y="377" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">palliative care when not a candidate</text>
</svg>
:::

### Diuretics and sodium

| Drug | Start | Titration | Maximum | Reduce or stop when |
| --- | --- | --- | --- | --- |
| Spironolactone | 100 mg/day | +100 mg every 72 h | 400 mg/day | Potassium >6 mmol/L |
| Furosemide | 40 mg/day | +40 mg steps | 160 mg/day | Potassium <3 mmol/L |

- Stop diuretics for sodium <125 mmol/L, AKI, worsening encephalopathy or incapacitating cramps.[^2][^3]
- Weight loss should not exceed 0.5 kg/day without oedema or 1 kg/day with oedema; faster loss risks AKI and hyponatraemia.[^2]
- Check sodium, potassium and creatinine soon after each change; almost half of patients need a dose reduction or discontinuation.[^3]
- Once the ascites has cleared, taper to the lowest effective dose.
- Avoid NSAIDs, ACE inhibitors, angiotensin receptor blockers and alpha-1 blockers; aminoglycosides are discouraged.[^2]
- Avoid sodium restriction below 40 mmol/day, and do not restrict fluid routinely unless the patient is hyponatraemic.[^2][^3]

### Large-volume paracentesis (LVP)

- LVP (more than 5 L) is first-line for large or tense ascites and for refractory ascites; remove the fluid in one session.[^2][^4]
- After LVP of more than 5 L give albumin 6–8 g per litre removed (20% or 25% solution). Below 5 L the same dose is considered in ACLF or when the risk of AKI is high.[^3][^4]
- Worked example: 8 L removed needs 48–64 g of albumin (6–8 g × 8 L).
- Post-paracentesis circulatory dysfunction becomes more likely when more than 8 L is removed; it shows as hepatorenal syndrome, hepatic encephalopathy or hyponatraemia, and beta-blocker users are at higher risk.[^4]
- Restart sodium restriction and diuretics afterwards unless there is AKI or hyponatraemia.
- In ventilated patients, tense ascites raises intra-abdominal pressure and limits ventilation and renal perfusion, so drain it early.

### Refractory ascites

| Type | Definition |
| --- | --- |
| Diuretic-resistant | No response (weight loss under 0.8 kg over 4 days) to spironolactone 400 mg plus furosemide 160 mg for at least 1 week on under 90 mmol/day sodium[^2] |
| Diuretic-intractable | Recurrent or persistent diuretic side effects prevent an effective dose[^4] |
| Early recurrence | Grade 2 or 3 ascites returns within 4 weeks of mobilisation[^2] |

- Repeated LVP with albumin is the base treatment; covered TIPS is the main alternative.
- **TIPS:** recommended for recurrent ascites and considered for refractory ascites, using small-diameter PTFE-covered stents.[^2] In the Bureau trial, 93% of TIPS patients versus 52% of LVP patients were alive without transplant at 1 year.[^11]
- **Higher TIPS risk:** age over 70, bilirubin over 50 µmol/L, platelets <75×10⁹/L, MELD ≥18, current hepatic encephalopathy, active infection or hepatorenal syndrome.[^3][^4]
- **Beta-blockers:** refractory ascites is not a contraindication, but reduce or stop them for systolic pressure <90 mmHg, MAP <65 mmHg or HRS-AKI.[^3][^17]
- **Midodrine** can be tried case by case; long-term albumin is not yet routine (see the evidence section).
- Refer early for liver transplant assessment, and for palliative care when the patient is not a transplant candidate.[^3]

> [!warn] **Pitfall:** Hyponatraemia, a rising creatinine or encephalopathy during diuresis is the signal to stop diuretics, not to push on.

## SBP: diagnosis {#sbp toc="SBP: diagnosis"}

Spontaneous bacterial peritonitis is infection of ascitic fluid with no intra-abdominal, surgically treatable source. It occurs in 10–30% of patients with cirrhosis and ascites, and in-hospital mortality is about 20% even when the infection resolves.[^5]

- **Mechanism:** bacterial translocation from the gut into ascitic fluid that has a low protein content.
- **Risk factors:** ascitic protein <1.5 g/dL, previous SBP, GI bleeding and serum bilirubin >2.5 mg/dL; proton pump inhibitors may slightly raise the risk.[^3][^5]
- **Presentation:** fever, abdominal pain or tenderness, vomiting, diarrhoea or ileus, but also silent: new encephalopathy, AKI, GI bleeding, shock or worsening ascites. Tap every decompensation.
- **Diagnosis:** ascitic neutrophils ≥250/mm³; a positive culture is not required.[^3][^4]
- **Organisms:** E. coli and Klebsiella dominate; gram-positive cocci (Streptococcus, Staphylococcus, Enterococcus) have increased, and about 30% of gram-negative isolates resist fluoroquinolones and co-trimoxazole.[^5]
- **Nosocomial SBP** is SBP that appears more than 48 hours after admission; multidrug-resistant organisms are common.[^8]

| Variant | Neutrophils | Culture | Action |
| --- | --- | --- | --- |
| SBP | ≥250/mm³ | Positive | Treat |
| Culture-negative neutrocytic ascites | ≥250/mm³ | Negative | Treat as SBP; exclude pancreatitis, carcinomatosis, TB and recent antibiotics |
| Monomicrobial bacterascites | <250/mm³ | Positive, one organism | Treat if there are signs of infection; otherwise repeat the tap |
| Secondary bacterial peritonitis | ≥250/mm³ | Polymicrobial, or Runyon criteria met | CT, surgical review, broad antibiotics |

**Runyon criteria for secondary peritonitis:** at least two of ascitic total protein >1 g/dL, glucose <50 mg/dL and LDH above the upper limit of normal for serum; sensitivity 67% and specificity 96%.[^16] Ascitic CEA >5 ng/mL and alkaline phosphatase >240 U/L point to gut perforation.[^5]

> [!warn] **Pitfall:** A negative culture does not exclude SBP. Neutrophils ≥250/mm³ define it, and culture-negative neutrocytic ascites is treated in the same way. A positive culture with neutrophils <250/mm³ in an asymptomatic patient is not SBP.

## SBP: treatment and prevention {#sbpmx toc="SBP treatment"}

| Setting | Empirical regimen | Notes |
| --- | --- | --- |
| Community-acquired, low MDR prevalence | Cefotaxime 2 g IV every 8 h, or ceftriaxone 2 g every 24 h | 5 days; ceftriaxone 1 g every 12 h is an alternative[^5] |
| Nosocomial, healthcare-associated, critically ill, prior MDR infection or high local MDR | Piperacillin-tazobactam plus vancomycin, or meropenem | Use meropenem if piperacillin-tazobactam was used recently; add daptomycin for prior VRE[^4][^5] |

- In nosocomial SBP, meropenem 1 g/8 h plus daptomycin 6 mg/kg/day resolved the infection in 86.7% versus 25% with ceftazidime 2 g/8 h.[^8]
- Narrow the regimen to the culture result; treat for at least 5 days and until ascitic neutrophils fall below 250/mm³.
- **Repeat the tap at 48 hours.** A neutrophil fall of under 25% means treatment failure: broaden cover, look for resistant organisms and consider secondary peritonitis.[^3][^5]

### Albumin

- Give albumin 1.5 g/kg within 6 hours of diagnosis (day 1) and 1 g/kg on day 3, in addition to the antibiotic.[^7]
- Give it whenever creatinine is above 1 mg/dL, BUN above 30 mg/dL or bilirubin above 4 mg/dL, which covers most ICU patients.[^5]
- Low-risk episodes (urea under 11 mmol/L and bilirubin under 68 µmol/L) had in-hospital mortality of 3.1% without albumin.[^9]
- Watch for pulmonary oedema and fluid overload, especially in patients with heart or lung disease.[^14]

### Supportive measures

- Hold diuretics and nephrotoxins; look for HRS-AKI at every creatinine rise.
- Reduce or stop beta-blockers for systolic pressure <90 mmHg, MAP <65 mmHg or HRS-AKI.[^17]
- Treat shock with norepinephrine, and treat encephalopathy and any GI bleed in parallel.

::: figure sbp-flow alt="Flowchart: diagnosis and treatment of SBP from diagnostic paracentesis to antibiotics, albumin, 48 hour repeat tap and secondary prophylaxis"
Figure 4. SBP from the first tap to secondary prophylaxis.[^1][^5]
<svg viewBox="0 0 420 458">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="10" y="8" width="400" height="52" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="22" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Diagnostic paracentesis without delay</text>
<text x="210.0" y="38" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">every admission with ascites or any decompensation</text>
<text x="210.0" y="54" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">inoculate culture bottles at the bedside, before antibiotics</text>
<path d="M110,60 L110,78" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="78" width="200" height="52" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="110.0" y="100" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Neutrophils ≥250/mm³?</text>
<text x="110.0" y="116" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">SBP if yes</text>
<path d="M210,104 L238,104" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<text x="224" y="96" font-size="11" font-weight="700" fill="var(--muted)" text-anchor="middle">No</text>
<rect x="238" y="78" width="172" height="52" rx="9" fill="var(--grey-l)" stroke="var(--muted)" stroke-width="1.5"/>
<text x="324.0" y="92" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Bacterascites</text>
<text x="324.0" y="108" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">culture positive, under 250:</text>
<text x="324.0" y="124" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">treat if infected, else retap</text>
<path d="M110,130 L110,140 L312,140" stroke="var(--muted)" stroke-width="2" fill="none"/>
<path d="M110,140 L110,150" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M312,140 L312,150" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<text x="102" y="143" font-size="11" font-weight="700" fill="var(--muted)" text-anchor="end">Yes</text>
<rect x="10" y="150" width="196" height="66" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="108.0" y="171" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Community, low MDR risk</text>
<text x="108.0" y="187" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">cefotaxime 2 g every 8 h</text>
<text x="108.0" y="203" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">or ceftriaxone 2 g every 24 h</text>
<rect x="214" y="150" width="196" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="312.0" y="171" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Nosocomial or critically ill</text>
<text x="312.0" y="187" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">piperacillin-tazobactam or</text>
<text x="312.0" y="203" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">meropenem; add vancomycin</text>
<path d="M108,216 L108,236 L312,236 L312,216" stroke="var(--muted)" stroke-width="2" fill="none"/>
<path d="M210,236 L210,244" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="244" width="400" height="62" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210.0" y="263" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Albumin 1.5 g/kg day 1, 1 g/kg day 3</text>
<text x="210.0" y="279" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">if creatinine above 1 mg/dL, BUN above 30 mg/dL</text>
<text x="210.0" y="295" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">or bilirubin above 4 mg/dL</text>
<path d="M210,306 L210,324" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="324" width="400" height="56" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="340" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Repeat tap at 48 hours</text>
<text x="210.0" y="356" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">neutrophil fall under 25% = failure:</text>
<text x="210.0" y="372" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">broaden cover, look for secondary peritonitis</text>
<path d="M210,380 L210,398" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="398" width="400" height="52" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210.0" y="420" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">At least 5 days, then prophylaxis</text>
<text x="210.0" y="436" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">norfloxacin 400 mg once daily after any SBP</text>
</svg>
:::

### Prevention

| Situation | Who | Regimen |
| --- | --- | --- |
| Secondary prophylaxis | Every survivor of an SBP episode | Norfloxacin 400 mg once daily; ciprofloxacin 500 mg once daily or co-trimoxazole one double-strength tablet daily when norfloxacin is unavailable[^3][^5] |
| Primary prophylaxis | Ascitic protein <1.5 g/dL plus renal dysfunction (creatinine ≥1.2 mg/dL, BUN ≥25 mg/dL or sodium ≤130 mmol/L) or liver failure (Child–Pugh ≥9 with bilirubin ≥3 mg/dL) | Norfloxacin 400 mg once daily; ciprofloxacin 500 mg once daily[^5][^10] |
| GI bleeding with cirrhosis | Every patient | Ceftriaxone 1 g IV every 24 h for 7 days[^4][^5] |

- Without prophylaxis, SBP recurs in about 70% within a year; secondary prophylaxis cuts recurrence from 68% to 20%.[^5]
- Stop proton pump inhibitors that have no clear indication.

## HRS-AKI {#hrs toc="HRS-AKI"}

AKI occurs in up to 60% of hospitalised patients with cirrhosis.[^6] Hypovolaemia (prerenal) accounts for about 50% of cases, intrinsic kidney disease about 30%, hepatorenal syndrome 15–20% and post-renal causes under 1%.[^19] Hepatorenal syndrome is a diagnosis of exclusion within AKI.

**ICA-ADQI criteria for HRS-AKI (all four):**

1. Cirrhosis with ascites.
2. Creatinine rise ≥0.3 mg/dL within 48 h, or ≥50% from a baseline within the previous 7 days, and/or urine output ≤0.5 mL/kg for ≥6 h.
3. No improvement in creatinine or urine output within 24 h of adequate volume resuscitation, when clinically indicated.
4. No strong evidence of another primary cause of AKI.[^6]

- If volume status is unclear, give a challenge of crystalloid 250–500 mL or albumin 1–1.5 g/kg (20–25%) and reassess at 24 h; 48 hours of systematic albumin is no longer required before the diagnosis.[^6]
- Look for alternative causes: septic shock needing vasopressors, drug-induced AKI, obstruction and glomerular disease. A coexisting cause does not exclude HRS-AKI, and isolated proteinuria does not either.
- **Terlipressin with albumin is first-line:** 1–2 mg IV every 6 h or 2–12 mg/day by continuous infusion, increased every 24 h if creatinine has not fallen by 25%, to a maximum of 12 mg/day.[^6] Terlipressin carries a risk of respiratory failure: the best balance of benefit and risk is in patients without ACLF grade 3 and without creatinine ≥5 mg/dL, with oxygen saturation and fluid balance monitored throughout.[^15][^18]
- **Norepinephrine** 0.5–3 mg/h by central line in the ICU is the alternative; raise it every 4 h in 0.5 mg/h steps if MAP has not risen by more than 10 mmHg.[^6]
- **Albumin** 20–40 g/day (20–25% solution), adjusted to volume status and withheld in fluid overload or pulmonary oedema.[^6]
- **Stop the vasoconstrictor** when creatinine is within 0.3 mg/dL of baseline, for a serious adverse reaction, after 48–72 h without improvement at the maximum tolerated dose, when RRT is needed, at liver transplantation, or at 14 days.[^6]
- **RRT** is individualised and can bridge to transplant; vasoconstrictors bridge to transplant or renal recovery and do not by themselves improve transplant-free survival.[^6]

::: figure hrs-aki-flow alt="Flowchart: AKI in cirrhosis, removing precipitants, volume challenge, HRS-AKI diagnosis, terlipressin or norepinephrine with albumin, stopping rules and transplant"
Figure 5. Approach to AKI and HRS-AKI in cirrhosis.[^6]
<svg viewBox="0 0 420 530">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="10" y="10" width="400" height="50" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210.0" y="31" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">AKI in cirrhosis with ascites</text>
<text x="210.0" y="47" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">creatinine up 0.3 mg/dL in 48 h, or 50% in 7 days</text>
<path d="M210,60 L210,76" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="76" width="400" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210.0" y="97" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Remove the cause</text>
<text x="210.0" y="113" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">stop diuretics and nephrotoxins; treat infection and bleeding</text>
<text x="210.0" y="129" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">reduce beta-blocker if MAP under 65 mmHg</text>
<path d="M210,142 L210,158" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="158" width="400" height="66" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210.0" y="179" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Volume challenge</text>
<text x="210.0" y="195" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">albumin 1–1.5 g/kg (20–25%) or crystalloid 250–500 mL</text>
<text x="210.0" y="211" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">reassess creatinine at 24 hours</text>
<path d="M210,224 L210,240" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="240" width="400" height="50" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210.0" y="261" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">HRS-AKI</text>
<text x="210.0" y="277" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">no response at 24 h and no alternative cause</text>
<path d="M210,290 L210,306" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="306" width="400" height="66" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210.0" y="327" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Vasoconstrictor plus albumin</text>
<text x="210.0" y="343" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">terlipressin 1–2 mg IV every 6 h, or norepinephrine</text>
<text x="210.0" y="359" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">0.5–3 mg/h in ICU; albumin 20–40 g/day</text>
<path d="M210,372 L210,388" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="388" width="400" height="66" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210.0" y="409" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">Stop vasoconstrictor when</text>
<text x="210.0" y="425" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">creatinine within 0.3 mg/dL of baseline, no response</text>
<text x="210.0" y="441" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">at 48–72 h on maximum dose, RRT, transplant or day 14</text>
<path d="M210,454 L210,470" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="470" width="400" height="50" rx="9" fill="var(--grey-l)" stroke="var(--muted)" stroke-width="1.5"/>
<text x="210.0" y="491" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">RRT as a bridge; transplant is definitive</text>
<text x="210.0" y="507" font-size="11" font-weight="400" fill="var(--ink)" text-anchor="middle">early transplant assessment after any AKI episode</text>
</svg>
:::

> [!pearl] **Pearl:** Stopping diuretics, treating infection and giving albumin for SBP or after LVP prevent more HRS-AKI than any vasoconstrictor treats.

## Complications {#comp toc="Complications"}

| Complication | Key facts | Management |
| --- | --- | --- |
| SBP | Present in 10–30% of ascitic patients; recurrence about 70% within a year without prophylaxis | Antibiotics, albumin, secondary prophylaxis |
| HRS-AKI | Renal hypoperfusion without structural injury; precipitated by SBP, LVP without albumin, GI bleeding and nephrotoxins | Terlipressin or norepinephrine with albumin; transplant |
| Dilutional hyponatraemia | ADH-driven free water retention; sodium <135 mmol/L | Stop diuretics below 125 mmol/L; fluid restriction 1–1.5 L/day only if hypervolaemic with sodium <125 mmol/L; correct no faster than 8 mmol/L per 24 h[^2][^3] |
| Hepatic hydrothorax | Occurs in 4–12% of cirrhotic patients; usually right-sided transudate through diaphragmatic defects | Sodium restriction, diuretics, therapeutic thoracentesis, TIPS; avoid a chest drain |
| Post-paracentesis circulatory dysfunction | More than 8 L removed, beta-blocker use, no albumin | Albumin 6–8 g per litre; avoid large taps without albumin |
| Hepatic encephalopathy | Precipitated by SBP, AKI, hyponatraemia, over-diuresis | Treat the precipitant; stop diuretics |
| Abdominal wall hernia | Umbilical hernias enlarge with tension; risk of leak and incarceration | Control ascites first; elective repair once ascites is controlled; urgent surgery for incarceration or rupture |
| Tense ascites | Raised intra-abdominal pressure, limits ventilation and renal perfusion | Large-volume paracentesis |

- **Hyponatraemia:** hypertonic 3% saline is for severe symptomatic acute hyponatraemia only; vaptans are limited to 30 days; severe hyponatraemia may be treated with concentrated albumin.[^3][^4]
- **Paracentesis risks:** leak, abdominal wall haematoma, infection and bowel injury; ultrasound guidance reduces them.[^3]
- **Prognosis:** ascites marks a prognostic watershed, and refractory ascites, SBP and HRS-AKI each shorten survival further, so transplant assessment should begin when ascites becomes recurrent.[^1]

## Evidence at a glance {#evid toc="Evidence"}

::: trial
tag benefit: Randomised trial
t: Sort 1999: albumin added to cefotaxime in SBP
meta: Sort et al. · NEJM 1999 · 126 patients with cirrhosis and SBP
row: **Result:** albumin 1.5 g/kg at diagnosis and 1 g/kg on day 3 reduced renal impairment (10% versus 33%) and in-hospital mortality (10% versus 29%); 3-month mortality was 22% versus 41%.[^7]
take: **Take-home:** albumin changed SBP from a 29% in-hospital death to a 10% death, mainly by preventing HRS-AKI; it is now standard for high-risk patients.
:::

::: trial
tag benefit: Randomised trial
t: Piano 2016: meropenem plus daptomycin versus ceftazidime in nosocomial SBP
meta: Piano et al. · Hepatology 2016 · 32 randomised patients, 31 analysed
row: **Result:** infection resolved in 86.7% with meropenem 1 g/8 h plus daptomycin 6 mg/kg/day versus 25% with ceftazidime 2 g/8 h (P<0.001).[^8]
take: **Take-home:** third-generation cephalosporins fail often in nosocomial SBP; effective empirical treatment predicts 90-day survival, though the trial was small.
:::

::: trial
tag benefit: Randomised trial
t: Bureau 2017: covered TIPS versus LVP with albumin
meta: Bureau et al. · Gastroenterology 2017 · 62 patients with recurrent ascites
row: **Result:** 93% of TIPS patients versus 52% of LVP patients were alive without transplant at 1 year (P=0.003); 32 versus 320 paracenteses; 17 versus 35 days in hospital; encephalopathy-free probability was 65% in both groups.[^11]
take: **Take-home:** in selected patients with recurrent ascites, covered TIPS should be considered early instead of repeated LVP.
:::

::: trial
tag neutral: Randomised trial
t: ANSWER 2018: weekly albumin on top of diuretics
meta: Caraceni et al. · Lancet 2018 · 33 Italian hospitals, uncomplicated ascites on diuretics
row: **Result:** long-term albumin lowered 18-month mortality (hazard ratio 0.62, 95% CI 0.40 to 0.95) and reduced the need for paracentesis.[^12]
take: **Take-home:** an open-label benefit that the later placebo-controlled MACHT trial of midodrine plus albumin did not reproduce.
:::

::: trial
tag neutral: Randomised trial
t: PRECIOSA: long-term albumin in decompensated cirrhosis
meta: Fernández et al. · EASL Congress 2025 · albumin 1.5 g/kg every 10 days for up to 12 months
row: **Result:** the primary endpoint of 1-year transplant-free survival was not met (hazard ratio 0.80, 95% CI 0.58 to 1.10, P=0.17); the safety profile was favourable.[^13]
take: **Take-home:** long-term albumin is not yet routine care for ascites; the data support selected, individualised use.
:::

::: trial
tag neutral: Randomised trial
t: ATTIRE: targeted albumin in hospitalised decompensated cirrhosis
meta: China et al. · NEJM 2021 · 777 patients at 35 UK sites
row: **Result:** daily albumin to a serum level of at least 30 g/L did not improve the composite of infection, kidney dysfunction and death; serious adverse events from pulmonary oedema or fluid overload were 6% versus 2%.[^14]
take: **Take-home:** albumin has strong indications (SBP, LVP, HRS-AKI) but is not a general tonic for low serum albumin.
:::

::: trial
tag benefit: Randomised trial
t: CONFIRM: terlipressin plus albumin in HRS-AKI
meta: Wong et al. · NEJM 2021 · 300 patients, terlipressin 1 mg every 6 h or placebo
row: **Result:** verified HRS reversal in 32% with terlipressin versus 17% with placebo (P=0.006), with more respiratory failure and deaths from respiratory disorders in the terlipressin group.[^15]
take: **Take-home:** terlipressin reverses HRS-AKI more often than placebo, so choose the patient carefully for respiratory risk and monitor fluid status.
:::

## Sources {#sources}

Guideline thresholds and doses follow AASLD 2021, EASL 2018, BSG 2020 and the 2024 ICA-ADQI consensus; confirm with local protocol. Retrieved 2026-12-15.
{: .small}

::: refs
1. [Biggins SW et al. Diagnosis, evaluation and management of ascites, SBP and hepatorenal syndrome: 2021 AASLD practice guidance, Hepatology 2021](https://aasld.org/practice-guidelines/diagnosis-evaluation-and-management-ascites-spontaneous-bacterial-peritonitis)
2. [EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis, J Hepatol 2018](https://easl.eu/wp-content/uploads/2018/10/decompensated-cirrhosis-English-report.pdf)
3. [BSG guidelines on the management of ascites in cirrhosis, Gut 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7788190)
4. [Khan S, Linganna M. Diagnosis and management of ascites, SBP and hepatorenal syndrome, Cleve Clin J Med 2023](https://www.ccjm.org/content/90/4/209)
5. [Recognition and management of spontaneous bacterial peritonitis, University of Washington Hepatitis C Online](https://www.hepatitisc.uw.edu/go/management-cirrhosis-related-complications/spontaneous-bacterial-peritonitis-recognition-management/core-concept/all)
6. [Nadim MK et al. AKI in patients with cirrhosis: ADQI and ICA joint consensus, J Hepatol 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11193657)
7. [Sort P et al. Effect of intravenous albumin on renal impairment and mortality in cirrhosis and SBP, NEJM 1999](https://pubmed.ncbi.nlm.nih.gov/10432325/)
8. [Piano S et al. Empirical antibiotic treatment of nosocomial SBP, Hepatology 2016](https://pubmed.ncbi.nlm.nih.gov/26084406/)
9. [Poca M et al. Role of albumin treatment in patients with SBP, Clin Gastroenterol Hepatol 2012](https://www.pubmed.gov/22094025/)
10. [Fernández J et al. Norfloxacin in the primary prophylaxis of SBP, Gastroenterology 2007](https://clinicaltrials.gov/study/NCT00359853)
11. [Bureau C et al. TIPS with covered stents increase transplant-free survival in recurrent ascites, Gastroenterology 2017](https://pubmed.ncbi.nlm.nih.gov/27663604/)
12. [Caraceni P et al. Long-term albumin administration in decompensated cirrhosis (ANSWER), Lancet 2018](https://pubmed.ncbi.nlm.nih.gov/29861076/)
13. [PRECIOSA topline results, EASL Congress 2025 highlights, EMJ Hepatology](https://www.emjreviews.com/wp-content/uploads/2025/06/Evolving-Paradigms-in-Albumin-Therapy-For-Decompensated-Cirrhosis-Highlights-from-the-EASL-Congress-2025.pdf)
14. [China L et al. A randomized trial of albumin infusions in hospitalized patients with cirrhosis (ATTIRE), NEJM 2021](https://gi.org/journals-publications/ebgi/rich_aug2023/)
15. [Wong F et al. Terlipressin plus albumin for the treatment of type 1 hepatorenal syndrome (CONFIRM), NEJM 2021](https://experts.umn.edu/en/publications/terlipressin-plus-albumin-for-the-treatment-of-type-1-hepatorenal/)
16. [Runyon criteria for secondary peritonitis, IDCases 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9996382/table/tbl0010)
17. [Comment on the AASLD ascites guidance: beta-blocker dose reduction or discontinuation, Hepatobiliary Surg Nutr 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9944530)
18. [Terlipressin for hepatorenal syndrome in patients with early-stage acute-on-chronic liver failure, Liver Int 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12593294)
19. [Acute kidney injury and hepatorenal syndrome in patients with cirrhosis, J Clin Med 2023](https://pmc.ncbi.nlm.nih.gov/articles/pmid/38202206)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
