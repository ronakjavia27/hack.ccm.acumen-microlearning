<!-- hcm-bundle: cytokine-storm-icu | uid: a83jmmwf | rev: 0 | dialect: 1 -->
---
title: "Cytokine Storm in Critical Care"
h1: "Cytokine Storm in Critical Care"
subtitle: "Definition, immunobiology, triggers, bedside recognition, CAR-T toxicities (CRS, ICANS, IEC-HS), MALS in sepsis, COVID-19 hyperinflammation, targeted drugs and the trials"
system: "Immunology"
subtopic: "Cytokine Storm Syndromes"
chips: ["Fajgenbaum-June definition", "ASTCT CRS grade", "ICE score", "IEC-HS", "MALS ferritin 4420", "Tocilizumab 8 mg/kg", "ImmunoSep"]
footer: "Sources: Fajgenbaum and June NEJM 2020, ASTCT consensus grading 2019, IEC-HS consensus 2023, NHS CAR-T toxicity tables, RECOVERY trials, MALS cohorts, ImmunoSep JAMA 2026. Retrieved 2026-12-25. · Educational summary, confirm with local protocol."
---

## Definition {#overview toc="Definition"}

Cytokine storm is an umbrella term for disorders of immune dysregulation that produce constitutional symptoms, systemic inflammation and multiorgan dysfunction, progressing to multiorgan failure if untreated.[^1]

Three elements define it:[^1]

- Raised circulating cytokine levels
- Acute systemic inflammatory symptoms
- Secondary organ dysfunction beyond what a normal response to a pathogen would cause, if a pathogen is present

> [!pearl] **In 30 seconds**
> - **Name the driver first:** therapy (CAR-T, bispecific antibody), pathogen, cancer, autoimmune disease or a monogenic disorder.
> - **CRS** is graded by fever plus the worse of hypotension or hypoxia. Tocilizumab 8 mg/kg starts at grade 2.
> - **ICANS** is graded by the ICE score and treated with corticosteroids, not tocilizumab.
> - **Sepsis with ferritin above 4420 ng/mL** is macrophage activation-like syndrome (MALS), an IL-1 driven phenotype.
> - **COVID-19:** immunomodulate only the hypoxaemic patient.

The names overlap. Haemophagocytic lymphohistiocytosis (HLH), macrophage activation syndrome (MAS), CRS and hyperferritinaemic sepsis can all describe the same bedside picture, so the label matters less than the trigger, the dominant cytokine and the organs failing.

## Immunobiology {#biology}

| Mediator | Main source | What it does at the bedside |
| --- | --- | --- |
| IL-6 | Macrophages, endothelium | Fever, CRP synthesis, capillary leak, myocardial depression |
| IL-1β | Macrophages (inflammasome) | Fever, vasodilation, upstream amplifier of IL-6 |
| IFN-γ | T cells, NK cells | Macrophage activation, haemophagocytosis, cytopenias, ferritin release |
| TNF-α | Macrophages, T cells | Vasodilation, vascular leak, cachexia |
| IL-18 | Macrophages | Drives IFN-γ; very high in Still's disease with MAS |
| IL-10 | Regulatory cells, macrophages | Counter-regulation; high levels mark severity |

**Classic versus trans-signalling.** IL-6 binds its membrane receptor on hepatocytes and leucocytes (classic signalling). Bound to the soluble receptor it can also activate cells that lack the membrane receptor, including endothelium (trans-signalling), which explains the capillary leak. Tocilizumab blocks both forms of the receptor; siltuximab binds IL-6 itself.

::: figure storm-cascade alt="Flow from trigger to T cell and macrophage activation, cytokine release, endothelial injury and organ failure"
Figure 1. From trigger to organ failure, with the drug that blocks each step.
<svg viewBox="0 0 420 470">
<defs><marker id="a1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="60" y="10" width="300" height="50" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="31" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Trigger</text>
<text x="210" y="48" font-size="11" fill="var(--ink)" text-anchor="middle">CAR-T, infection, cancer, autoimmunity</text>
<path d="M210,60 L210,84" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<rect x="14" y="86" width="186" height="66" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="107" y="108" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">T cell activation</text>
<text x="107" y="126" font-size="11" fill="var(--ink)" text-anchor="middle">releases IFN-γ</text>
<text x="107" y="142" font-size="11" fill="var(--ink)" text-anchor="middle">block: emapalumab</text>
<rect x="220" y="86" width="186" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="313" y="108" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Macrophage activation</text>
<text x="313" y="126" font-size="11" fill="var(--ink)" text-anchor="middle">releases IL-1β, IL-6, ferritin</text>
<text x="313" y="142" font-size="11" fill="var(--ink)" text-anchor="middle">block: anakinra (IL-1)</text>
<path d="M200,112 L217,112" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<path d="M107,152 L170,184" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<path d="M313,152 L250,184" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<rect x="60" y="186" width="300" height="66" rx="9" fill="var(--amber-l)" stroke="var(--amber)" stroke-width="1.5"/>
<text x="210" y="208" font-size="13" font-weight="700" fill="var(--amber)" text-anchor="middle">IL-6 surge</text>
<text x="210" y="226" font-size="11" fill="var(--ink)" text-anchor="middle">fever, CRP, trans-signalling on endothelium</text>
<text x="210" y="242" font-size="11" fill="var(--ink)" text-anchor="middle">block: tocilizumab, siltuximab</text>
<path d="M210,252 L210,278" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<rect x="60" y="280" width="300" height="66" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="302" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Endothelial injury</text>
<text x="210" y="320" font-size="11" fill="var(--ink)" text-anchor="middle">glycocalyx loss, vascular leak,</text>
<text x="210" y="336" font-size="11" fill="var(--ink)" text-anchor="middle">microthrombosis and DIC</text>
<path d="M210,346 L210,372" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<rect x="60" y="374" width="300" height="66" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="396" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Organ failure</text>
<text x="210" y="414" font-size="11" fill="var(--ink)" text-anchor="middle">distributive shock, ARDS, AKI,</text>
<text x="210" y="430" font-size="11" fill="var(--ink)" text-anchor="middle">liver injury, encephalopathy</text>
</svg>
:::

> [!warn] **CRP stops being a guide after IL-6 blockade.** Tocilizumab switches off hepatic CRP synthesis, so a low CRP after the drug does not exclude new infection. Follow cultures, haemodynamics, ferritin and imaging.

## Triggers {#causes}

| Group | Examples |
| --- | --- |
| Iatrogenic | CAR-T cells, bispecific T-cell engagers (blinatumomab, teclistamab), checkpoint inhibitors |
| Infectious | Bacterial sepsis, COVID-19, influenza, dengue, EBV, CMV, scrub typhus, leptospirosis, malaria |
| Haemophagocytic syndromes | Primary and secondary HLH, MAS in Still's disease and lupus |
| Neoplastic | T-cell and NK-cell lymphoma, multicentric Castleman disease including TAFRO |
| Monogenic | Perforin and degranulation defects, inflammasomopathies |

The five groups are therapies, pathogens, cancers, autoimmune conditions and monogenic disorders.[^1]

## Recognition and work-up {#clinical toc="Recognition"}

::: grid g2
::: card orange
#### Clinical clues

- High persistent fever, rigors, myalgia, headache
- Tachycardia, vasodilated shock, oedema from capillary leak
- Rising oxygen need, ARDS
- Confusion, aphasia, tremor, seizures
- Hepatosplenomegaly, rash, lymphadenopathy
:::

::: card blue
#### First-line tests

- Full count with smear, coagulation, fibrinogen, D-dimer
- Ferritin, CRP, triglycerides, LDH, liver enzymes
- Lactate, troponin, creatinine, blood gas
- Cultures, viral PCR (EBV, CMV), tropical fever panel
- Where available: sCD25, IL-6, CXCL9
:::
:::

**Three goals of the evaluation:** find the underlying disorder, exclude mimics, and grade severity to choose immunomodulation.[^1]

::: algo
- **Fever and shock within 2 weeks of CAR-T or a bispecific** => **CRS**Grade with ASTCT; treat as neutropenic sepsis at the same time.
- **Confusion or word-finding difficulty after CAR-T** => **ICANS**ICE score at least twice daily, EEG, imaging, corticosteroids.
- **Ferritin climbing and fibrinogen falling as CRS settles** => **IEC-HS**Anakinra with or without corticosteroids.
- **Sepsis with ferritin above 4420, or DIC plus hepatobiliary dysfunction** => **MALS**Source control, HScore, IL-1 blockade with specialist input.
- **Cytopenias, splenomegaly, very high ferritin, no sepsis source** => **HLH or MAS**HLH-2004 criteria, HScore, marrow, trigger hunt.
:::

## Differential diagnosis {#ddx toc="Mimics"}

| Condition | What separates it |
| --- | --- |
| Bacterial sepsis | Source, positive cultures, response to antibiotics and drainage; ferritin rarely extreme |
| CAR-T CRS | Onset usually 2 to 7 days after infusion[^2] |
| HLH or MAS | Ferritin often in the thousands, cytopenias, low fibrinogen, high triglycerides, splenomegaly |
| DRESS | Drug started 2 to 8 weeks earlier, rash, eosinophilia, hepatitis |
| TTP and complement-mediated HUS | Schistocytes, normal coagulation, ADAMTS13 result |
| Adrenal crisis, thyroid storm | Endocrine history, cortisol, thyroid function |
| Serotonin syndrome, NMS | Drug history, clonus in the former, lead-pipe rigidity in the latter |

> [!warn] **Never treat CRS as CRS alone.** Fever after CAR-T in a neutropenic patient gets cultures and broad-spectrum antibiotics immediately, alongside CRS therapy.

## Cytokine release syndrome {#crs toc="CRS"}

CRS is the commonest immune toxicity of CAR-T therapy, reported in 57 to 93% of recipients.[^2] The ASTCT grade needs fever of 38 °C or more plus the worse of two organ parameters.[^3]

| Grade | Hypotension | Hypoxia |
| --- | --- | --- |
| 1 | None | None |
| 2 | Not needing a vasopressor | Low-flow nasal cannula, 6 L/min or less, or blow-by |
| 3 | One vasopressor, with or without vasopressin | High-flow nasal cannula, face mask, non-rebreather or Venturi mask |
| 4 | Multiple vasopressors, not counting vasopressin | Positive pressure: CPAP, BiPAP or invasive ventilation |

- Fever is no longer required for grading once antipyretics, anti-cytokine therapy or corticosteroids have been given; hypotension and hypoxia then drive the grade.[^3]
- Vasopressin does not count as a second vasopressor. Noradrenaline plus vasopressin is grade 3; noradrenaline plus adrenaline is grade 4.[^3]
- Neurotoxicity is captured on its own scale and never raises the CRS grade.[^3]

### Treatment by grade

| Grade | Management |
| --- | --- |
| 1 | Cultures, antibiotics as for neutropenic sepsis, antipyretics; tocilizumab if fever persists more than 3 days[^4] |
| 2 | Tocilizumab 8 mg/kg IV over 1 hour (maximum 800 mg); repeat after at least 8 hours if no improvement; fluids and oxygen; dexamethasone 10 mg if it persists[^4][^5] |
| 3 | ICU; tocilizumab plus dexamethasone 10 mg IV every 6 hours; vasopressor and oxygen support; anakinra if no response in 24 hours[^4] |
| 4 | ICU; tocilizumab plus methylprednisolone 500 mg twice daily or 1 g daily; ventilation and vasopressors; anakinra for refractory disease[^5] |

> [!info] **Tocilizumab ceiling:** no more than 3 doses in 24 hours and 4 doses in total.[^4] If two doses have not worked, change class rather than repeating the drug.

::: figure crs-ladder alt="Escalation ladder for CRS from supportive care to tocilizumab, dexamethasone, methylprednisolone and anakinra"
Figure 2. CRS escalation ladder by ASTCT grade.[^4]
<svg viewBox="0 0 420 330">
<defs><marker id="b1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="10" width="380" height="58" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="33" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">Grade 1: fever only</text>
<text x="210" y="53" font-size="11" fill="var(--ink)" text-anchor="middle">cultures, antibiotics, antipyretics</text>
<path d="M210,68 L210,88" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#b1)"/>
<rect x="20" y="90" width="380" height="58" rx="9" fill="var(--amber-l)" stroke="var(--amber)" stroke-width="1.5"/>
<text x="210" y="113" font-size="13" font-weight="700" fill="var(--amber)" text-anchor="middle">Grade 2: fluids or low-flow oxygen</text>
<text x="210" y="133" font-size="11" fill="var(--ink)" text-anchor="middle">add tocilizumab 8 mg/kg, max 800 mg</text>
<path d="M210,148 L210,168" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#b1)"/>
<rect x="20" y="170" width="380" height="58" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="193" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Grade 3: one vasopressor or high-flow</text>
<text x="210" y="213" font-size="11" fill="var(--ink)" text-anchor="middle">add dexamethasone 10 mg every 6 hours</text>
<path d="M210,228 L210,248" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#b1)"/>
<rect x="20" y="250" width="380" height="66" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="272" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Grade 4: multiple pressors or PPV</text>
<text x="210" y="290" font-size="11" fill="var(--ink)" text-anchor="middle">methylprednisolone 1 g daily</text>
<text x="210" y="307" font-size="11" fill="var(--ink)" text-anchor="middle">anakinra if refractory</text>
</svg>
:::

## Neurotoxicity: ICANS {#icans toc="ICANS"}

ICANS can appear with CRS, after it settles, or without it. Early signs are word-finding difficulty, tremor and deteriorating handwriting.

| ICE domain | Points |
| --- | --- |
| Orientation: year, month, city, hospital | 4 |
| Naming three objects | 3 |
| Following a simple command | 1 |
| Writing a standard sentence | 1 |
| Attention: counting back from 100 by 10 | 1 |

| ICANS grade | ICE score | Other defining features |
| --- | --- | --- |
| 1 | 7 to 9 | Awakens spontaneously |
| 2 | 3 to 6 | Awakens to voice |
| 3 | 0 to 2 | Awakens only to touch; any seizure that resolves rapidly; focal oedema on imaging |
| 4 | 0, unrousable | Seizure longer than 5 minutes or repetitive without recovery; hemiparesis or paraparesis; diffuse cerebral oedema |

The grade is set by the most severe domain, and intracranial haemorrhage is excluded from ICANS grading.[^3]

- **Treatment:** dexamethasone 10 mg IV every 6 hours for grade 2 to 3; high-dose methylprednisolone for grade 4.[^6]
- **Tocilizumab** has no role in isolated ICANS. It crosses the blood-brain barrier poorly and can raise circulating IL-6. Give it only for coexisting CRS.
- **Supportive care:** EEG, MRI or CT, levetiracetam, airway protection, head-up positioning and osmotherapy for raised intracranial pressure.

**Monitoring window:** US labelling now asks for at least 2 weeks of monitoring after infusion, including daily monitoring for at least the first week, and for no driving for 2 weeks.[^7]

## HLH-like toxicity after CAR-T: IEC-HS {#iechs toc="IEC-HS"}

Immune effector cell-associated HLH-like syndrome (IEC-HS) is a hyperinflammatory state separate from CRS and ICANS that usually declares itself as CRS is resolving.[^8]

::: kv
- Ferritin above 2 × ULN or rapidly rising (required)
- Transaminases above 5 × ULN
- Fibrinogen below 150 mg/dL
- New or worsening cytopenias
- Haemophagocytosis on tissue
:::

- **Exclude** infection, disease progression and persisting CRS before accepting the label.
- **First line:** anakinra 100 to 200 mg IV or SC every 6 to 12 hours, with or without dexamethasone 10 to 40 mg daily.[^8]
- **Second line:** ruxolitinib. Allow about 48 hours to judge each step before adding another agent.[^8]
- **Supportive targets:** fibrinogen above 100 mg/dL without bleeding and above 150 mg/dL with bleeding; platelets 50 × 10⁹/L or more if bleeding or coagulopathic.[^8]

## Hyperinflammation in sepsis: MALS {#sepsis toc="Sepsis and MALS"}

MALS is a positive HScore, or co-existing hepatobiliary dysfunction and DIC, in a patient with sepsis.[^9]

- **Frequency:** 3.7% and 4.3% in two large cohorts, with an independent association with death by day 10.[^9]
- **Ferritin above 4420 ng/mL** carries 97.1% specificity and a 98% negative predictive value for MALS.[^10]
- **Opposite phenotype:** sepsis-induced immunoparalysis, with low monocyte HLA-DR expression. It needs immune stimulation, not suppression.

| Phenotype | Marker | Targeted drug in ImmunoSep |
| --- | --- | --- |
| MALS | Ferritin above 4420 ng/mL | Anakinra IV |
| Immunoparalysis | Ferritin 4420 ng/mL or less with fewer than 5000 HLA-DR receptors per monocyte | Interferon gamma SC |

- **Unselected sepsis:** anakinra did not improve survival.
- **Selected sepsis:** in patients with hepatobiliary dysfunction plus DIC, a reanalysis found 28-day survival of 65.4% with anakinra versus 35.3% with placebo.[^11]
- **ImmunoSep** then tested biomarker-matched therapy prospectively and improved organ dysfunction, without a significant mortality difference.[^12]

> [!pearl] **Ferritin is the cheapest immunophenotyping test in the ICU.** Send it in any septic patient with DIC and jaundice or rising transaminases, and repeat it if the patient worsens.

## COVID-19 hyperinflammation {#covid toc="COVID-19"}

| Therapy | Who benefits | 28-day mortality |
| --- | --- | --- |
| Dexamethasone 6 mg daily for up to 10 days | On oxygen or ventilated | 22.9% versus 25.7% overall; 29.3% versus 41.4% if ventilated; 23.3% versus 26.2% on oxygen[^13] |
| Tocilizumab 400 to 800 mg by weight, second dose if needed | Hypoxia with CRP 75 mg/L or more | 31% versus 35%[^14] |
| Baricitinib 4 mg daily for up to 10 days | Hospitalised, 95% on corticosteroids | 12% versus 14%[^15] |

> [!warn] **No oxygen, no dexamethasone.** Patients without respiratory support had 28-day mortality of 17.8% with dexamethasone versus 14.0% with usual care.[^13]

Before IL-6 or JAK blockade, screen for tuberculosis, hepatitis B and strongyloides. In endemic areas give ivermectin empirically when corticosteroids cannot wait for serology.

## Drug toolbox {#drugs toc="Drugs"}

| Agent | Target | Dose | Watch for |
| --- | --- | --- | --- |
| Dexamethasone | Broad | 6 mg daily (COVID-19); 10 mg every 6 hours (CRS grade 3, ICANS) | Hyperglycaemia, infection, delirium |
| Methylprednisolone | Broad | 500 mg twice daily or 1 g daily (grade 4 CRS or ICANS) | Keep the pulse short |
| Tocilizumab | IL-6 receptor | 8 mg/kg IV, maximum 800 mg | Masked CRP and fever, transaminitis, neutropenia, bowel perforation |
| Siltuximab | IL-6 | 11 mg/kg IV[^6] | Castleman disease; alternative in CRS |
| Anakinra | IL-1 receptor | 100 to 200 mg every 6 to 12 hours (IEC-HS) | Renally cleared; short half-life allows fast titration |
| Ruxolitinib | JAK1 and JAK2 | Specialist dosing | Cytopenias, viral reactivation; azoles raise levels |
| Emapalumab | IFN-γ | 6 mg/kg, then 3 mg/kg (MAS in Still's disease)[^16] | Mycobacterial, herpes and Histoplasma infection |

- **Anakinra is the safest first blocker when infection is unresolved:** it wears off within hours and adds little immunosuppression.
- **Corticosteroids before a tissue diagnosis** can hide lymphoma. Take marrow or node samples first when the patient can wait.

## Key trials {#evidence toc="Trials"}

::: trial
tag benefit: Randomised trial
t: ImmunoSep: biomarker-guided immunotherapy in sepsis
meta: Giamarellos-Bourboulis et al. · JAMA 2026 · 276 patients, 6 countries
row: **Population:** sepsis with MALS (ferritin above 4420 ng/mL) or immunoparalysis
row: **Intervention:** anakinra for MALS or interferon gamma for immunoparalysis, versus placebo
row: **Result:** SOFA fell by at least 1.4 points by day 9 in 35.1% versus 17.9%; 28-day mortality was not significantly different[^12]
take: **Take-home:** matching the drug to the immune phenotype improves organ function; a survival benefit is unproven.
:::

::: trial
tag benefit: Randomised trial
t: RECOVERY dexamethasone
meta: NEJM 2021 · 2104 versus 4321 patients hospitalised with COVID-19
row: **Intervention:** dexamethasone 6 mg daily for up to 10 days versus usual care
row: **Result:** 28-day mortality 22.9% versus 25.7%, with the largest effect in ventilated patients[^13]
take: **Take-home:** corticosteroid for COVID-19 with an oxygen requirement only.
:::

::: trial
tag benefit: Randomised trial
t: RECOVERY tocilizumab
meta: Lancet 2021 · 4116 adults, 82% on corticosteroids
row: **Population:** hypoxia with CRP 75 mg/L or more
row: **Result:** 28-day mortality 31% versus 35% (rate ratio 0.85)[^14]
take: **Take-home:** add IL-6 blockade to corticosteroid in inflamed, hypoxaemic patients.
:::

::: trial
tag benefit: Randomised trial
t: RECOVERY baricitinib
meta: Lancet 2022 · 8156 patients
row: **Result:** 28-day mortality 12% versus 14% (rate ratio 0.87)[^15]
take: **Take-home:** JAK inhibition adds a small benefit on top of corticosteroids.
:::

## One-liners {#oneliners toc="One-liners"}

- Fever after CAR-T is sepsis and CRS until each is excluded.
- Grade CRS by the worst of blood pressure or oxygen, never by the height of the fever.
- Tocilizumab for CRS, corticosteroid for ICANS, anakinra for IEC-HS and MALS.
- Ferritin that rises while CRS improves means IEC-HS.
- A normal CRP after tocilizumab means nothing.
- Low fibrinogen in a "septic" patient should prompt a ferritin.

## Sources {#refs}

::: refs
1. [Fajgenbaum DC, June CH. Cytokine storm. N Engl J Med 2020;383:2255-2273](https://pmc.ncbi.nlm.nih.gov/articles/PMC7727315/)
2. [University of Illinois Drug Information Group. Management of immune-related adverse events after CAR-T therapy (2022)](https://dig.pharmacy.uic.edu/faqs/2022-2/april-2022-faqs/what-drug-therapy-is-recommended-for-management-of-immune-related-adverse-events-in-patients-treated-with-chimeric-antigen-receptor-t-cell-therapy/)
3. [Lee DW et al. ASTCT consensus grading for cytokine release syndrome and neurologic toxicity. Biol Blood Marrow Transplant 2019;25:625-638](https://doi.org/10.1016/j.bbmt.2018.12.758)
4. [NHS Specialist Pharmacy Service. CAR-T toxicity treatment tables: CRS (2026)](https://sps.nhs.uk/wp-content/uploads/2026/10/CAR-T-toxicity-final-treatment-tables-CRS.pdf)
5. [Management of CRS and ICANS: tocilizumab and corticosteroid dosing (review table)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11375260/table/tbl2)
6. [Clinical management recommendations for CAR-T related encephalopathy (review table)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978889/table/tb004)
7. [FDA. Elimination of REMS for autologous CAR-T cell immunotherapies, safety communication, June 2025](https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/fda-eliminates-risk-evaluation-and-mitigation-strategies-rems-autologous-chimeric-antigen-receptor)
8. [Hines MR et al. Immune effector cell-associated hemophagocytic lymphohistiocytosis-like syndrome. Transplant Cell Ther 2023;29:438.e1-438.e16](https://doi.org/10.1016/j.jtct.2023.03.006)
9. [Kyriazopoulou E et al. Macrophage activation-like syndrome in sepsis. BMC Med 2017;15:172](https://doi.org/10.1186/s12916-017-0930-5)
10. [Karakike E, Giamarellos-Bourboulis EJ. Macrophage activation-like syndrome: a distinct entity leading to early death in sepsis. Front Immunol 2019;10:55](https://pmc.ncbi.nlm.nih.gov/articles/PMC6365431)
11. [Shakoory B et al. IL-1 receptor blockade in sepsis with features of macrophage activation syndrome: reanalysis of a phase III trial. Crit Care Med 2016;44:275-281](https://pmc.ncbi.nlm.nih.gov/articles/PMC5378312)
12. [Precision immunotherapy to improve sepsis outcomes: the ImmunoSep randomized clinical trial. JAMA 2026;335:775-786](https://doi.org/10.1001/jama.2025.24175)
13. [RECOVERY Collaborative Group. Dexamethasone in hospitalized patients with Covid-19. N Engl J Med 2021;384:693-704](https://pmc.ncbi.nlm.nih.gov/articles/PMC7383595)
14. [RECOVERY Collaborative Group. Tocilizumab in patients admitted to hospital with COVID-19. Lancet 2021;397:1637-1645](https://spiral.imperial.ac.uk/entities/publication/8ceb0113-e2f6-43c0-b8e1-993c32ff1cd6)
15. [RECOVERY Collaborative Group. Baricitinib in patients admitted to hospital with COVID-19. Lancet 2022;400:359-368](https://pmc.ncbi.nlm.nih.gov/articles/PMC9333998)
16. [Emapalumab (Gamifant) US prescribing information, revised June 2025](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a865e0ef-8685-4f69-8838-648c4f3bab47)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
