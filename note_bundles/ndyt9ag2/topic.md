<!-- hcm-bundle: trauma-induced-coagulopathy | uid: ndyt9ag2 | rev: 0 | dialect: 1 -->
---
title: "Trauma-Induced Coagulopathy (TIC)"
h1: "🩸 Trauma-Induced Coagulopathy"
subtitle: "Causes, pathways, phenotypes, monitoring, goal-directed treatment, guidelines and bedside troubleshooting"
system: "Trauma"
subtopic: "Trauma Coagulopathy"
chips: ["Endotheliopathy", "Fibrinogen first", "TXA within 3 h", "ROTEM / TEG", "Calcium", "Damage control", "TAP 2026"]
footer: "Sources: European trauma bleeding guideline (6th edition, 2023), ACS Transfusion in Trauma guideline (2026, headline points from published summaries), CRASH-2, CRASH-3, PATCH-Trauma, ITACTIC, RETIC, PROPPR, PAMPer, CRYOSTAT-2, PROCOAG, TAP, SWiFT, TOWAR and UK-REBOA. Retrieved 2026-12-17. · Educational summary, confirm with local protocol."
---

## What TIC is {#overview toc="Overview"}

> [!pearl] **In 30 seconds:** Trauma-induced coagulopathy is a failure of haemostasis that starts **at the time of injury**, before any fluid is given, and is then made worse by dilution, cold, acid and low calcium. Stop the bleeding, resuscitate with blood products, give **tranexamic acid within 3 h**, replace **fibrinogen** early, keep **calcium** normal, and steer further therapy with laboratory or viscoelastic results. Once bleeding stops, the same patient swings to clotting and needs thromboprophylaxis.[^1][^2]

- TIC is an abnormal haemostatic response to injury driven by the combination of tissue damage and shock.[^2][^3]
- It affects about one quarter of severely injured patients and carries a high mortality.[^2]
- In the landmark series, 24.4% of trauma patients had significant coagulopathy on arrival; their mortality was 46.0% against 10.9% without it, and coagulopathy was not explained by the volume of fluid given.[^4]
- TIC has two faces: **early TIC** is a bleeding phenotype; **late TIC** is a hypercoagulable, thrombotic phenotype linked to venous thromboembolism and multiple organ failure.[^3]

## Aetiology and risk factors {#etiology toc="Causes"}

TIC is one syndrome with two groups of causes that act together.

::: grid g2
::: card red
#### Endogenous (acute traumatic coagulopathy)

- Tissue injury plus hypoperfusion
- Endothelial damage and glycocalyx shedding
- Dysregulated fibrinolysis
- Platelet dysfunction
- Fibrinogen consumption and breakdown
:::

::: card orange
#### Secondary (iatrogenic and environmental)

- Dilution by crystalloid, colloid or red cells alone
- Hypothermia
- Acidosis
- Hypocalcaemia from citrate
- Ongoing consumption from uncontrolled bleeding
:::
:::

The **lethal diamond** is hypothermia, acidosis, coagulopathy and hypocalcaemia: each one worsens the others.

| Contributor | What it does to clotting | Bedside fix |
| --- | --- | --- |
| Hypothermia | Slows coagulation enzymes and impairs platelet function; tissue factor driven factor VIIa activity is 20% lower at 33 °C than at 37 °C[^5] | Warm every fluid and the patient; core 36 to 37 °C |
| Acidosis | A fall in pH from 7.4 to 7.0 cuts factor VIIa activity by over 90% and the tissue factor complex by over 60%[^5] | Restore perfusion and stop bleeding |
| Hypocalcaemia | Calcium is needed to assemble coagulation complexes; citrate in blood products binds it | Measure ionised calcium repeatedly and replace |
| Dilution | Lowers factors, fibrinogen and platelets | Restrict crystalloid; give balanced products |
| Shock | Drives the endothelial and fibrinolytic injury | Haemorrhage control first |

**Who is at risk:** severe tissue injury with shock, massive transfusion, traumatic brain injury, pre-injury anticoagulant or antiplatelet therapy, and liver disease.[^2]

## Pathogenesis and pathways {#pathways toc="Pathways"}

Haemostasis runs on the cell-based model: **initiation** on tissue factor bearing cells, **amplification** on platelets, and **propagation** as a thrombin burst that converts fibrinogen to fibrin. Trauma damages every step.

### 1. Endotheliopathy

Hypoperfusion, catecholamines and acidosis strip the endothelial glycocalyx, releasing syndecan-1 and heparan sulfate, and release ultra-large von Willebrand factor while ADAMTS-13 activity falls.[^2]

### 2. Protein C and thrombomodulin

Thrombin bound to endothelial thrombomodulin activates protein C. Activated protein C inactivates factors Va and VIIIa and can release fibrinolysis by consuming plasminogen activator inhibitor-1 (PAI-1). How large a part this pathway plays in human TIC is debated; it is one contributor and not the whole explanation.[^2]

### 3. Fibrinolysis

The shocked endothelium releases tissue plasminogen activator (tPA), and plasmin then digests fibrin and fibrinogen. Later, a rise in PAI-1 can switch fibrinolysis off.[^2]

### 4. Fibrinogen

Fibrinogen is typically the first factor to fall to a critical level, through consumption, breakdown by plasmin, loss and dilution.[^2]

### 5. Platelets

Platelets show a qualitative defect with poor aggregation to ADP, arachidonic acid and collagen, which appears early even when the count is normal.[^2]

### 6. Thrombin generation

Thrombin generation is usually preserved or raised early and falls later with acidosis, dilution and sustained shock.[^2] This explains why blindly adding thrombin potential can do harm.

::: figure tic-paths alt="Flowchart from tissue injury and shock to endothelial injury, fibrinogen loss, fibrinolysis and platelet failure, ending in bleeding"
Figure 1. From injury to bleeding: the interacting pathways of TIC.[^2]
<svg viewBox="0 0 420 430">
<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="70" y="10" width="280" height="46" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="38" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Tissue injury + shock</text>
<path d="M210,56 L210,76" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a)"/>
<rect x="40" y="78" width="340" height="56" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="101" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Endothelial injury</text>
<text x="210" y="120" font-size="11" fill="var(--ink)" text-anchor="middle">glycocalyx shed, tPA released</text>
<path d="M110,134 L110,156" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a)"/>
<path d="M310,134 L310,156" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a)"/>
<rect x="14" y="158" width="190" height="62" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="109" y="182" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Protein C activation</text>
<text x="109" y="202" font-size="11" fill="var(--ink)" text-anchor="middle">Va and VIIIa inactivated</text>
<rect x="216" y="158" width="190" height="62" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="311" y="182" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Hyperfibrinolysis</text>
<text x="311" y="202" font-size="11" fill="var(--ink)" text-anchor="middle">plasmin digests clot</text>
<rect x="14" y="232" width="190" height="62" rx="9" fill="var(--amber-l)" stroke="var(--amber)" stroke-width="1.5"/>
<text x="109" y="256" font-size="12" font-weight="700" fill="var(--amber)" text-anchor="middle">Fibrinogen falls</text>
<text x="109" y="276" font-size="11" fill="var(--ink)" text-anchor="middle">first factor to run out</text>
<rect x="216" y="232" width="190" height="62" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="311" y="256" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Platelet dysfunction</text>
<text x="311" y="276" font-size="11" fill="var(--ink)" text-anchor="middle">poor aggregation</text>
<path d="M210,296 L210,316" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a)"/>
<rect x="40" y="318" width="340" height="40" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="343" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Bleeding, more shock</text>
<rect x="40" y="372" width="340" height="46" rx="9" fill="var(--grey-l)" stroke="var(--line)" stroke-width="1.5"/>
<text x="210" y="392" font-size="11" fill="var(--ink)" text-anchor="middle">Amplifiers: cold, acidosis,</text>
<text x="210" y="408" font-size="11" fill="var(--ink)" text-anchor="middle">low calcium, dilution</text>
</svg>
:::

## Fibrinolysis phenotypes {#fibrinolysis toc="Phenotypes"}

Fibrinolysis after trauma is a spectrum, and death is U-shaped across it. In 180 patients with Injury Severity Score 15 or more, TEG lysis at 30 minutes (LY30) separated three groups.[^6]

| Phenotype | LY30 | Share of patients | Mortality |
| --- | --- | --- | --- |
| Shutdown | 0 to 0.8% | 64% | 17% |
| Physiologic | 0.81 to 2.9% | 18% | 3% |
| Hyperfibrinolysis | 3% or more | 18% | 44% |

::: dist
- Hyperfibrinolysis | 44 | 44% mortality {b bg=red}
- Shutdown | 17 | 17% mortality {b bg=amber}
- Physiologic | 3 | 3% mortality {b bg=green}
:::

- **Hyperfibrinolysis** bleeds: it is the clearest target for tranexamic acid.
- **Shutdown** is common after severe injury and links to organ failure and thrombosis, which is why late or repeated empirical antifibrinolytic is unsafe.[^6][^7]
- Standard viscoelastic lysis parameters miss much clinically significant fibrinolysis, so a normal LY30 is not a reason to withhold early tranexamic acid.[^2]

## Progression over time {#progression toc="Progression"}

| Phase | Typical timing | Biology | Main danger | Priority |
| --- | --- | --- | --- | --- |
| Early hypocoagulable | Minutes to first hours | Endotheliopathy, fibrinolysis, low fibrinogen, platelet failure | Exsanguination | Haemorrhage control and haemostatic resuscitation |
| Transition | After haemostasis, hours | Balance returns; fibrinolysis may shut down | Over-correction | Stop empirical products; test before giving |
| Late hypercoagulable | Hours after injury, may be delayed for days | High fibrinogen, rising platelets, low fibrinolysis, inflammation | VTE and organ failure | Thromboprophylaxis |

Severe tissue injury without shock can produce a hypercoagulable state from the start.[^3]

::: figure tic-time alt="Timeline of TIC moving from a bleeding phase through transition to a clotting phase"
Figure 2. TIC swings from bleeding to clotting.[^3]
<svg viewBox="0 0 420 270">
<defs><marker id="b" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="10" width="380" height="62" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="34" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Early: bleeding</text>
<text x="210" y="55" font-size="11" fill="var(--ink)" text-anchor="middle">control source, replace, antifibrinolytic</text>
<path d="M210,72 L210,96" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#b)"/>
<rect x="20" y="100" width="380" height="62" rx="9" fill="var(--amber-l)" stroke="var(--amber)" stroke-width="1.5"/>
<text x="210" y="124" font-size="13" font-weight="700" fill="var(--amber)" text-anchor="middle">Haemostasis achieved</text>
<text x="210" y="145" font-size="11" fill="var(--ink)" text-anchor="middle">retest, stand down the protocol</text>
<path d="M210,162 L210,186" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#b)"/>
<rect x="20" y="190" width="380" height="62" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="214" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Late: clotting</text>
<text x="210" y="235" font-size="11" fill="var(--ink)" text-anchor="middle">VTE prophylaxis within 24 h of control</text>
</svg>
:::

### After bleeding is controlled

- Start intermittent pneumatic compression early, and add pharmacological prophylaxis within 24 h of bleeding control.[^1]
- Avoid graduated compression stockings and routine inferior vena cava filters.[^1]
- In traumatic brain injury, start low-molecular-weight heparin once repeat imaging shows a stable haemorrhage.[^2]

## Diagnosis and monitoring {#monitoring toc="Monitoring"}

Start coagulation monitoring on admission and repeat it.[^1] Do not delay treatment of a bleeding patient while waiting for a result.

### Clinical recognition

- Shock index and pulse pressure estimate the degree of hypovolaemic shock.[^1]
- FAST and early whole-body contrast CT find the source.[^1]
- A normal first haemoglobin does not exclude bleeding; repeat it.[^1]
- Lactate, or base deficit, tracks hypoperfusion.[^1]
- Diffuse oozing from cut surfaces and line sites points to coagulopathy; a single brisk source points to surgery or embolisation.

### Conventional tests

- PT ratio above 1.2 indicates coagulopathy and above 1.5 indicates severe coagulopathy.[^1]
- Clauss fibrinogen of 1.5 g/L or less is hypofibrinogenaemia that needs replacement.[^1]
- PT and aPTT measure only the start of clotting; they say little about clot strength, platelet function or lysis.[^2]

### Viscoelastic testing (ROTEM and TEG)

| What is wrong | ROTEM trigger | TEG trigger | Conventional trigger | Treatment |
| --- | --- | --- | --- | --- |
| Low fibrinogen | FIBTEM CA5 <10 mm | Functional fibrinogen MA <20 mm | Fibrinogen <2 g/L | 4 g fibrinogen equivalent |
| Low platelet contribution | EXTEM CA5 minus FIBTEM CA5 <30 mm | Rapid TEG MA minus FF MA <45 mm | Platelets <100 × 10⁹/L | 1 pool of platelets |
| Slow initiation | EXTEM CT >80 s with EXTEM CA5 ≥40 mm | Rapid TEG ACT >120 s with MA >65 mm | INR >1.2 with fibrinogen ≥2 g/L | 4 units of plasma |
| Hyperfibrinolysis | EXTEM LI30 <85% | LY30 >10% | No reliable routine test | Tranexamic acid 1 g |

These are the trigger points of the ITACTIC algorithm, repeated at baseline and after every 4 red cell units until haemostasis.[^8][^9] Thresholds differ between devices and centres, so confirm with local protocol.

::: figure tic-algo alt="Goal-directed algorithm: check lysis, then fibrinogen, then platelets, then thrombin initiation, then retest"
Figure 3. A working sequence for a ROTEM result, using ITACTIC triggers.[^8]
<svg viewBox="0 0 420 470">
<defs><marker id="c" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="30" y="10" width="360" height="56" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="33" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">1. Lysis: LI30 &lt;85%?</text>
<text x="210" y="53" font-size="11" fill="var(--ink)" text-anchor="middle">tranexamic acid 1 g</text>
<path d="M210,66 L210,86" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c)"/>
<rect x="30" y="90" width="360" height="56" rx="9" fill="var(--amber-l)" stroke="var(--amber)" stroke-width="1.5"/>
<text x="210" y="113" font-size="13" font-weight="700" fill="var(--amber)" text-anchor="middle">2. FIBTEM CA5 &lt;10 mm?</text>
<text x="210" y="133" font-size="11" fill="var(--ink)" text-anchor="middle">4 g fibrinogen equivalent</text>
<path d="M210,146 L210,166" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c)"/>
<rect x="30" y="170" width="360" height="56" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="193" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">3. EXTEM minus FIBTEM &lt;30 mm?</text>
<text x="210" y="213" font-size="11" fill="var(--ink)" text-anchor="middle">platelets, 1 pool</text>
<path d="M210,226 L210,246" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c)"/>
<rect x="30" y="250" width="360" height="56" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="273" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">4. CT &gt;80 s, CA5 ≥40 mm?</text>
<text x="210" y="293" font-size="11" fill="var(--ink)" text-anchor="middle">plasma, 4 units</text>
<path d="M210,306 L210,326" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c)"/>
<rect x="30" y="330" width="360" height="56" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="353" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Always alongside</text>
<text x="210" y="373" font-size="11" fill="var(--ink)" text-anchor="middle">calcium, warmth, source control</text>
<path d="M210,386 L210,406" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c)"/>
<rect x="30" y="410" width="360" height="48" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="439" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Retest after every 4 red cell units</text>
</svg>
:::

### Targets during active bleeding

| Variable | Target | How often |
| --- | --- | --- |
| Systolic BP | 80 to 90 mmHg (MAP 50 to 60) without brain injury | Continuous |
| MAP in severe TBI (GCS ≤8) | 80 mmHg or more | Continuous |
| Haemoglobin | 7 to 9 g/dL | Every 30 to 60 min |
| Fibrinogen | Above 1.5 g/L | Every 30 to 60 min |
| Platelets | Above 50 × 10⁹/L, above 100 × 10⁹/L in TBI | Every 30 to 60 min |
| Ionised calcium | 1.1 to 1.3 mmol/L | Every 30 to 60 min |
| Core temperature | 36 to 37 °C | Continuous |
| pH, lactate, potassium | Trending to normal | Every 30 to 60 min |

Targets follow the European guideline; the sampling interval is a practical bedside schedule.[^1]

## Treatment: damage control resuscitation {#treatment toc="Treatment"}

::: steps
- **Stop the bleeding** Tourniquet, pelvic binder, direct pressure, damage control surgery or angioembolisation, with the shortest possible time to control.
- **Permissive hypotension** SBP 80 to 90 mmHg until major bleeding stops; keep MAP 80 mmHg or more in severe TBI.
- **Restrict clear fluid** Use blood products early; add noradrenaline if the pressure target is not reached.
- **Tranexamic acid** 1 g over 10 min then 1 g over 8 h, started within 3 h of injury.
- **Balanced products** Plasma, platelets and fibrinogen with red cells from the first round.
- **Calcium and warmth** Replace calcium with every few units and warm everything.
- **Switch to goal-directed therapy** As soon as results are available, give what is missing.
:::

### Blood products and ratios

| Product | Adult dose | Key points |
| --- | --- | --- |
| Red cells | Titrate to Hb 7 to 9 g/dL | Carry oxygen; no clotting factors |
| Plasma | FFP to red cells at least 1:2 early; then give for PT or aPTT above 1.5 times normal | A poor way to replace fibrinogen |
| Platelets | 4 to 8 single donor units or 1 apheresis pack | Keep above 50, or 100 in TBI |
| Fibrinogen concentrate | 3 to 4 g first dose | No thawing, quick to give |
| Cryoprecipitate | 15 to 20 single donor units (about the same 3 to 4 g) | Supplies fibrinogen, factor VIII, vWF and factor XIII |
| Low titre group O whole blood | Where available | Simplifies logistics; not superior to components in prehospital trials |

The European guideline accepts two starting strategies: fibrinogen (concentrate or cryoprecipitate) with red cells, or plasma with red cells at a ratio of at least 1:2, with a high platelet to red cell ratio.[^1] PROPPR found 1:1:1 safe, with more patients achieving haemostasis and fewer exsanguinating than with 1:1:2, though mortality at 24 h and 30 days did not differ significantly.[^10]

### Tranexamic acid

Tranexamic acid blocks the lysine binding sites on plasminogen and so protects formed clot. Give it as soon as possible, before viscoelastic results, and within 3 h of injury.[^1] In CRASH-2, bleeding death fell when it was given within 1 h (relative risk 0.68) or at 1 to 3 h (0.79), and rose when it was given after 3 h (1.44).[^7]

### Fibrinogen

Replace fibrinogen when bleeding is accompanied by a viscoelastic deficit or a Clauss level of 1.5 g/L or less, then repeat by result.[^1] Early **empirical** fibrinogen replacement for all has not lowered mortality.[^11][^12]

### Calcium

Give calcium chloride to keep ionised calcium normal; a level below 0.9 mmol/L needs prompt correction.[^1] Calcium chloride 1 g or calcium gluconate 2 g after every 2 units of blood or plasma is a practical schedule.[^13]

### Prothrombin complex concentrate

> [!warn] Do **not** give 4-factor PCC empirically to a bleeding trauma patient who is not on an anticoagulant. In TAP (868 patients), mortality at 6 h was 7.2% with PCC and 4.1% with placebo, with more acute kidney injury needing renal replacement. PROCOAG (324 patients) found no reduction in blood use and more thromboembolism (35% against 24%).[^14][^15]

The remaining uses are anticoagulant reversal and, selectively, a demonstrated delay in clot initiation on viscoelastic testing once fibrinogen is adequate.[^1]

### Other agents

- **Recombinant factor VIIa:** not first line; rescue only when everything else has failed, and only after correcting acidosis, fibrinogen, platelets and calcium.[^1]
- **Factor XIII:** replace a demonstrated functional deficiency.[^1]
- **REBOA:** a selected bridge for non-compressible torso bleeding; in UK-REBOA, 90 day mortality was 54% with a REBOA strategy against 42% without.[^16]

## Pre-injury antithrombotics {#reversal toc="Reversal"}

| Drug | Reversal | Note |
| --- | --- | --- |
| Warfarin or other vitamin K antagonist | 4-factor PCC 25 to 50 U/kg by INR plus vitamin K 5 to 10 mg IV | PCC 25 U/kg for INR 2 to 4, 35 U/kg for 4 to 6, 50 U/kg above 6 |
| Apixaban, rivaroxaban | 4-factor PCC 25 to 50 U/kg; andexanet alfa where available | Measure drug-specific anti-Xa level; andexanet was withdrawn from the US market in 2025 |
| Edoxaban | 4-factor PCC 25 to 50 U/kg | PT can be normal despite drug effect |
| Dabigatran | Idarucizumab 5 g IV (two 2.5 g vials) | Check thrombin time |
| Unfractionated heparin | Protamine 1 mg per 100 units given in the last 2 to 3 h, maximum 50 mg | HEPTEM shows heparin effect |
| Enoxaparin | Protamine 1 mg per 1 mg within 8 h, 0.5 mg per 1 mg at 8 to 12 h | Reversal is partial |
| Aspirin, clopidogrel and others | No specific antidote | Avoid routine platelet transfusion |

Doses follow the European guideline and current review tables.[^1][^2]

## Guidelines compared {#guidelines toc="Guidelines"}

| Question | European guideline 2023[^1] | ACS guideline 2026[^13][^17][^18] |
| --- | --- | --- |
| Blood strategy | Fibrinogen with red cells, or FFP to red cells at least 1:2 | Equal ratio from the first round, or low titre O whole blood |
| Tranexamic acid | 1 g then 1 g over 8 h, within 3 h | 2 g single IV bolus for adults |
| Fibrinogen trigger | 1.5 g/L or less, or viscoelastic deficit | Below 1.5 g/L while bleeding, below 1 g/L after haemostasis |
| Calcium | Keep ionised calcium normal; calcium chloride | 1 g chloride or 2 g gluconate after every 2 units; iCa 1.0 to 1.3 |
| Pressure target | SBP 80 to 90; MAP 80 in severe TBI | SBP 90; SBP 110 in TBI |
| Monitoring | Laboratory and or viscoelastic, goal-directed | Laboratory or viscoelastic guided replacement |

Both agree on early haemorrhage control, blood-based resuscitation, early tranexamic acid, targeted fibrinogen, calcium replacement and normothermia.

## Trials that shape practice {#trials toc="Trials"}

::: grid g2
::: trial
tag benefit: Benefit
t: CRASH-2 (2010, Lancet 2011 timing analysis)
meta: 20,211 trauma patients
row: Tranexamic acid 1 g plus 1 g over 8 h vs placebo
row: Fewer deaths; benefit only when given within 3 h
take: Early or not at all.[^7]
:::
::: trial
tag neutral: Mixed
t: PATCH-Trauma (2023)
meta: Prehospital, advanced trauma systems
row: 24 h mortality 9.7% vs 14.1% with tranexamic acid
row: Favourable functional outcome at 6 months not improved
take: Saves early lives; function unchanged.[^19]
:::
::: trial
tag neutral: Signal
t: CRASH-3 (2019)
meta: 12,737 patients with TBI
row: Head injury death 18.5% vs 19.8% within 3 h (RR 0.94)
row: Mild to moderate TBI RR 0.78
take: Give early in mild to moderate TBI.[^20]
:::
::: trial
tag benefit: Haemostasis
t: PROPPR (2015)
meta: 680 patients, 1:1:1 vs 1:1:2
row: 24 h death 12.7% vs 17.0%; 30 day 22.4% vs 26.1%
row: Exsanguination 9.2% vs 14.6%
take: Balanced ratios control bleeding better.[^10]
:::
::: trial
tag neutral: Neutral
t: ITACTIC (2021)
meta: 396 patients, viscoelastic vs conventional
row: Alive without massive transfusion 67% vs 64%
row: 28 day mortality 25% vs 28%
take: No outcome difference inside a protocol with early empirical therapy.[^9]
:::
::: trial
tag benefit: Small trial
t: RETIC (2017)
meta: 100 patients, factor concentrates vs FFP
row: Rescue therapy 4% vs 52%; massive transfusion 12% vs 30%
row: Stopped early; organ failure 50% vs 66% (not significant)
take: Concentrates needed far less rescue therapy.[^21]
:::
::: trial
tag neutral: Neutral
t: CRYOSTAT-2 (2023)
meta: 1,604 patients
row: Early empirical high dose cryoprecipitate vs standard care
row: 28 day mortality 25.3% vs 26.1%
take: Do not give fibrinogen to everyone.[^11]
:::
::: trial
tag harm: Harm
t: TAP (2026)
meta: 868 patients predicted to need large transfusion
row: PCC 2000 IU under 75 kg, 3000 IU from 75 kg, vs placebo
row: 6 h mortality 7.2% vs 4.1%
row: Stopped early; probability of any mortality benefit 3.1%
take: No empirical PCC.[^14]
:::
::: trial
tag benefit: Benefit
t: PAMPer (2018)
meta: 501 patients, air medical transport
row: Prehospital thawed plasma vs standard care
row: 30 day mortality 23.2% vs 33.0%
take: Early plasma helps when transport is long.[^22]
:::
::: trial
tag neutral: Neutral
t: SWiFT and TOWAR (2026)
meta: Prehospital whole blood vs components
row: SWiFT death or massive transfusion 48.7% vs 47.7%
row: TOWAR 30 day mortality 25.9% vs 20.5% (not significant)
take: Whole blood is not superior before hospital.[^23]
:::
:::

## Troubleshooting ongoing bleeding {#troubleshoot toc="Troubleshooting"}

When the patient still bleeds despite products, work through the list before asking for more of the same.

::: algo
- One brisk source or rising drain output => Surgery or angioembolisation now; products cannot close a vessel
- Core temperature below 36 °C => Forced-air warming, fluid warmer, warm lavage and theatre
- pH falling or lactate rising => Perfusion is inadequate: recheck for missed source, tamponade, tension pneumothorax
- Ionised calcium below 1.1 mmol/L => Calcium chloride through a good line, then recheck
- FIBTEM low or fibrinogen 1.5 g/L or less => Fibrinogen concentrate or cryoprecipitate
- Low platelet contribution => Platelets
- Lysis on viscoelastic test => Confirm that the first tranexamic acid dose and infusion were actually given
- Anticoagulant history or unexplained long clotting time => Drug level, HEPTEM or thrombin time, then specific reversal
- Hypotension with little visible loss => Look for neurogenic shock, cardiac injury, pneumothorax, transfusion reaction
:::

### When the numbers mislead

| Problem | Why it happens | What to do |
| --- | --- | --- |
| Normal ROTEM or TEG but oozing | Test runs at 37 °C and barely sees antiplatelet drugs or von Willebrand defects | Take temperature and drug history into account |
| Normal PT with a factor Xa inhibitor | PT is insensitive to some agents | Measure anti-Xa level |
| Grossly abnormal result out of keeping with the patient | Underfilled tube or sample drawn above a heparinised or fluid line | Repeat from a clean venepuncture |
| Haemoglobin looks reassuring | Sample taken before plasma refill and dilution | Trend it with lactate |
| Hyperkalaemia and hypotension during rapid transfusion | Stored red cell potassium and citrate | Calcium, insulin and glucose; slow and review |
| New hypoxaemia during resuscitation | Circulatory overload or transfusion-related lung injury | Stop that unit, assess and report |

### Stand down

Stop the massive transfusion protocol once bleeding is controlled and the patient is stable, return unused units, retest, and change from empirical packs to targeted replacement.

## Clinical scenarios {#scenarios toc="Scenarios"}

### A. Blunt polytrauma, 40 minutes after injury

SBP 76 mmHg, heart rate 132, positive FAST, unstable pelvis. Apply a pelvic binder, activate the massive haemorrhage protocol, give tranexamic acid 1 g, start balanced products, give calcium, warm, and move to haemorrhage control. Send fibrinogen and viscoelastic tests but do not wait.

### B. Still oozing after 8 units of red cells

FIBTEM CA5 6 mm, platelet contribution 38 mm, core 34.5 °C, ionised calcium 0.8 mmol/L. The deficits are fibrinogen, temperature and calcium: give 4 g fibrinogen equivalent, warm, give calcium chloride and retest. Platelets are above the trigger.

### C. Older patient on warfarin with a head injury

INR 3.1 after a fall. Give 4-factor PCC 25 U/kg with vitamin K, repeat INR, and image early. The TAP result does not apply to anticoagulant reversal.

### D. Arrival 5 hours after injury, haemodynamically stable

Do not start empirical tranexamic acid. Run viscoelastic tests, treat only a demonstrated deficit, watch for bleeding and plan thromboprophylaxis.

## References {#refs toc="Sources"}

::: refs
[Rossaint R, et al. The European guideline on management of major bleeding and coagulopathy following trauma: sixth edition. Crit Care 2023;27:80](https://pmc.ncbi.nlm.nih.gov/articles/PMC9977110/)
[Meister R, et al. Trauma-induced coagulopathy: from endotheliopathy and fibrinolysis phenotypes to viscoelastic-guided resuscitation. Eur J Haematol 2026](https://doi.org/10.1111/ejh.70315)
[Duque P, et al. Pathophysiology of trauma-induced coagulopathy. Transfus Med Rev 2021;35:80-86](https://doi.org/10.1016/j.tmrv.2021.07.004)
[Brohi K, et al. Acute traumatic coagulopathy. J Trauma 2003;54:1127-30](https://pubmed.ncbi.nlm.nih.gov/12813333/)
[Meng ZH, et al. Effect of temperature and pH on the activity of factor VIIa. J Trauma 2003;55:886-91](https://pubmed.ncbi.nlm.nih.gov/14608161/)
[Moore HB, et al. Hyperfibrinolysis, physiologic fibrinolysis and fibrinolysis shutdown. J Trauma Acute Care Surg 2014;77:811-7](https://pubmed.ncbi.nlm.nih.gov/25051384/)
[CRASH-2 collaborators. The importance of early treatment with tranexamic acid. Lancet 2011;377:1096-101](https://pubmed.ncbi.nlm.nih.gov/21439633/)
[ITACTIC trial algorithm summary, Critical Care Reviews](https://criticalcarereviews.com/foundational-trials/itactic)
[Baksaas-Aasen K, et al. ITACTIC randomised controlled trial. Intensive Care Med 2021;47:49-59](https://doi.org/10.1007/s00134-020-06266-1)
[Holcomb JB, et al. PROPPR randomised clinical trial. JAMA 2015;313:471-82](https://pmc.ncbi.nlm.nih.gov/articles/PMC4374744)
[Davenport R, et al. CRYOSTAT-2 randomised clinical trial. JAMA 2023;330:1882-91](https://pmc.ncbi.nlm.nih.gov/articles/PMC10570921/)
[Burt T, et al. Early fibrinogen replacement in traumatic haemorrhage: systematic review and meta-analysis. Crit Care 2025;29:49](https://doi.org/10.1186/s13054-025-05269-y)
[PulmCCM. New massive transfusion guidelines (commentary on the 2026 ACS guideline)](https://www.pulmccm.org/p/new-massive-transfusion-guidelines)
[Jansen JO, et al. TAP: early empiric 4-factor PCC in trauma. J Trauma Acute Care Surg 2026](https://doi.org/10.1097/TA.0000000000005259)
[Bouzat P, et al. PROCOAG randomised clinical trial. JAMA 2023;329:1367-75](https://pubmed.ncbi.nlm.nih.gov/36942533/)
[Jansen JO, et al. UK-REBOA randomised clinical trial. JAMA 2023;330:1862-71](https://doi.org/10.1001/jama.2023.20850)
[American College of Surgeons. Release notice: Best Practices Guidelines for Transfusion in Trauma, November 2026](https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/november-17-2026-issue/acs-releases-new-best-practices-guidelines-for-transfusion-in-trauma/)
[Guideline Central. Key points of the 2026 ACS transfusion in trauma guideline](https://www.guidelinecentral.com/insights/nov-2026-acs-transfusionintrauma-guideline-video/)
[PATCH-Trauma Investigators. Prehospital tranexamic acid for severe trauma. N Engl J Med 2023;389:127-36](https://doi.org/10.1056/NEJMoa2215457)
[CRASH-3 trial collaborators. Tranexamic acid in traumatic brain injury. Lancet 2019;394:1713-23](https://pubmed.ncbi.nlm.nih.gov/31623894/)
[Innerhofer P, et al. RETIC randomised trial. Lancet Haematol 2017;4:e258-71](https://pubmed.ncbi.nlm.nih.gov/28457980/)
[Sperry JL, et al. PAMPer: prehospital plasma. N Engl J Med 2018;379:315-26](https://doi.org/10.1056/NEJMoa1802345)
[Prehospital whole blood after SWiFT and TOWAR: not superior, not settled. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13368435/)
:::

## Flashcards {#flashcards toc="Flashcards"}

::: flashcards from=items
:::
