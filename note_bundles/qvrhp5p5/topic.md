<!-- hcm-bundle: hlh-mas-icu | uid: qvrhp5p5 | rev: 0 | dialect: 1 -->
---
title: "HLH and MAS in the ICU"
h1: "Haemophagocytic Lymphohistiocytosis (HLH) and Macrophage Activation Syndrome (MAS)"
subtitle: "Primary and secondary HLH, MAS, triggers including tropical infection, HLH-2004 and its 2024 revision, HScore, the 2016 MAS criteria, trigger-directed treatment and ICU care"
system: "Immunology"
subtopic: "Hemophagocytic Syndromes"
chips: ["Three Fs", "HLH-2004: 5 of 8", "2024: 5 of 7", "HScore 169", "MAS ferritin 684", "Etoposide 50 to 100 mg/m²", "Tropical HLH"]
footer: "Sources: Histiocyte Society adult recommendations 2019 and critical care consensus 2022, revised FHL criteria 2024, HScore, EULAR/ACR points to consider 2022, HiHASC 2023, emapalumab label 2025. Retrieved 2026-12-25. · Educational summary, confirm with local protocol."
---

## Overview {#overview}

HLH is a severe hyperinflammatory syndrome driven by uncontrolled activation of cytotoxic T cells and macrophages.[^1] In the ICU it looks like sepsis with multiorgan failure, which is why it is missed.

- **Primary HLH:** inherited defects of lymphocyte cytotoxicity, mostly in infants and children, occasionally presenting in adults.
- **Secondary HLH:** triggered by infection, malignancy, autoimmune disease or drugs. It predominates in adults.
- **MAS:** HLH arising in rheumatic disease, most often Still's disease (systemic juvenile idiopathic arthritis or adult-onset) and lupus.

> [!pearl] **In 30 seconds**
> - **Suspect it** with the three Fs: fever, falling counts, raised ferritin.[^2]
> - **Diagnose it** with HLH-2004 (5 of 8) or an HScore above 169. In critically ill adults an HScore cutoff of 168 gave 100% sensitivity and 94.1% specificity.[^3]
> - **Hunt the trigger in parallel:** infection first, lymphoma always.
> - **Treat early:** corticosteroids are not delayed when organs are failing. Add anakinra for MAS and etoposide for severe or refractory disease.
> - **Exception:** tuberculosis, leishmaniasis and rickettsial HLH respond to antimicrobials; avoid the HLH-94 protocol.

## Triggers {#triggers}

::: grid g3
::: card blue
#### Infection

- EBV (leading virus), CMV, HIV, influenza, SARS-CoV-2
- Dengue, scrub typhus, leptospirosis, malaria
- Visceral leishmaniasis, enteric fever
- Tuberculosis, histoplasmosis
:::

::: card red
#### Malignancy

- Linked to 40 to 70% of adult cases
- T-cell and NK-cell lymphoma about 35%, B-cell lymphoma about 32%[^1]
- Can appear at diagnosis, at relapse or during chemotherapy
:::

::: card purple
#### Autoimmune and iatrogenic

- Still's disease, lupus, vasculitis (MAS)
- CAR-T cells, bispecific antibodies, checkpoint inhibitors
- Primary HLH genes unmasked in a young adult: PRF1, UNC13D, STX11, STXBP2, RAB27A, SH2D1A, XIAP
:::
:::

> [!info] **India:** infection is the commonest trigger found in critically ill adults with fever and bicytopenia.[^4] Scrub typhus, dengue, leishmaniasis, enteric fever, malaria and tuberculosis are treatable, so test for them on day one.

## Pathophysiology {#patho}

::: figure hlh-loop alt="Loop of failed cytotoxic killing, persistent T cell activation, interferon gamma, macrophage activation and tissue injury"
Figure 1. The self-sustaining loop of HLH.
<svg viewBox="0 0 420 430">
<defs><marker id="c1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="40" y="10" width="310" height="62" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="195" y="33" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">1  Failed cytotoxic killing</text>
<text x="195" y="53" font-size="11" fill="var(--ink)" text-anchor="middle">perforin-granzyme defect, inherited or acquired</text>
<path d="M195,72 L195,94" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c1)"/>
<rect x="40" y="96" width="310" height="62" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="195" y="119" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">2  Persistent antigen, active T cells</text>
<text x="195" y="139" font-size="11" fill="var(--ink)" text-anchor="middle">sCD25 rises</text>
<path d="M195,158 L195,180" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c1)"/>
<rect x="40" y="182" width="310" height="62" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="195" y="205" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">3  IFN-γ activates macrophages</text>
<text x="195" y="225" font-size="11" fill="var(--ink)" text-anchor="middle">haemophagocytosis, ferritin, CXCL9</text>
<path d="M195,244 L195,266" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#c1)"/>
<rect x="40" y="268" width="310" height="80" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="195" y="291" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">4  Tissue injury</text>
<text x="195" y="311" font-size="11" fill="var(--ink)" text-anchor="middle">cytopenias, low fibrinogen, hepatitis,</text>
<text x="195" y="328" font-size="11" fill="var(--ink)" text-anchor="middle">shock, CNS disease</text>
<path d="M350,308 L392,308 L392,127 L353,127" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#c1)"/>
<text x="210" y="376" font-size="11" fill="var(--muted)" text-anchor="middle">Loop persists: antigen is never cleared.</text>
<text x="210" y="394" font-size="11" fill="var(--muted)" text-anchor="middle">Etoposide deletes step 2, emapalumab blocks step 3.</text>
</svg>
:::

Each laboratory sign has a mechanism:

| Finding | Mechanism |
| --- | --- |
| Hyperferritinaemia | Release from activated macrophages and injured hepatocytes |
| Low fibrinogen | Plasminogen activator from macrophages, consumption, reduced synthesis |
| High triglycerides | TNF-α suppresses lipoprotein lipase |
| Cytopenias | Cytokine marrow suppression, haemophagocytosis, splenic pooling |
| High sCD25 | Shed from activated T cells |
| Falling ESR | Loss of fibrinogen while CRP stays high |

The cytokine signature is high IFN-γ and IL-10 with modest IL-6, the reverse of CAR-T cytokine release syndrome.[^1]

## Clinical picture {#clinical}

- Persistent high fever. Antipyretics, continuous renal replacement therapy and extracorporeal life support can mask it.[^1]
- Hepatosplenomegaly, lymphadenopathy, rash
- Encephalopathy, seizures or cranial nerve palsy, which suggest CNS HLH
- Shock, ARDS, AKI, liver failure and bleeding
- High D-dimer with low fibrinogen even when clotting times are near normal

> [!warn] **Trends beat single values.** Counts that fall from high to normal, or a fibrinogen of 2 g/L during florid inflammation, are already abnormal for that patient.

## Diagnostic criteria {#criteria toc="Criteria"}

### HLH-2004 and the 2024 revision

| Criterion | Threshold |
| --- | --- |
| Fever | 38.5 °C or more |
| Splenomegaly | Present |
| Cytopenia in 2 or more lineages | Hb below 9 g/dL, platelets below 100 × 10⁹/L, neutrophils below 1.0 × 10⁹/L |
| Hypertriglyceridaemia or hypofibrinogenaemia | Fasting triglycerides 265 mg/dL (3.0 mmol/L) or more; fibrinogen 1.5 g/L or less |
| Haemophagocytosis | Marrow, spleen, lymph node or liver |
| Low or absent NK-cell activity | Removed from the clinical criteria in 2024 |
| Ferritin | 500 µg/L or more |
| Soluble CD25 | 2400 U/mL or more |

- **HLH-2004:** 5 of 8 criteria, or a molecular diagnosis.
- **2024 revision for familial HLH:** NK-cell function moves to a separate cellular pathway, leaving 5 of 7 clinical criteria. In children this gave 99.0% accuracy, 96.2% sensitivity and 99.5% specificity.[^5]
- **Limits:** the criteria were built in children and are not validated in adults.[^1] A ferritin of 500 µg/L is common in any septic adult.
- **ICU adjustment:** raising the ferritin cutoff to 3000 µg/L and lowering the fever cutoff to 38.2 °C improved performance in critically ill adults.[^3]

### HScore

| Variable | Points |
| --- | --- |
| Known immunosuppression: no; yes | 0; 18 |
| Temperature: below 38.4; 38.4 to 39.4; above 39.4 °C | 0; 33; 49 |
| Organomegaly: none; liver or spleen; both | 0; 23; 38 |
| Cytopenias: 1; 2; 3 lineages | 0; 24; 34 |
| Ferritin: below 2000; 2000 to 6000; above 6000 ng/mL | 0; 35; 50 |
| Triglycerides: below 1.5; 1.5 to 4; above 4 mmol/L | 0; 44; 64 |
| Fibrinogen: above 2.5; 2.5 g/L or less | 0; 30 |
| AST: below 30; 30 U/L or more | 0; 19 |
| Haemophagocytosis on marrow: no; yes | 0; 35 |

A score above 169 is 93% sensitive and 86% specific for secondary HLH.[^6] It needs no sCD25 or NK-cell assay, so it can be calculated the same day.

::: formula
Example: 39.0 °C (33) + splenomegaly (23) + 2 cytopenias (24) + ferritin 8200 (50) + triglycerides 3.0 mmol/L (44) + fibrinogen 1.8 g/L (30) + AST 120 (19) = 223
:::

### How to read ferritin

| Ferritin | Meaning in an adult |
| --- | --- |
| 500 µg/L | HLH-2004 threshold; sensitive, poorly specific |
| Above 4420 ng/mL in sepsis | Macrophage activation-like syndrome |
| Above 7000 to 10 000 µg/L | Typical range of adult HLH[^1] |
| Normal | HLH is very unlikely today; repeat if suspicion persists |

sCD25 separates adult HLH better than ferritin (AUC 0.90 versus 0.78).[^1] A high sCD25 to ferritin ratio points to lymphoma.

## Macrophage activation syndrome {#mas toc="MAS"}

MAS complicates active Still's disease or lupus, or follows infection or a drug change in these patients. Baseline counts, fibrinogen and ferritin are already high in Still's disease, so a "normal" platelet count can be an early warning.

::: card purple
#### 2016 classification criteria (known or suspected systemic JIA)

- Fever and ferritin above 684 ng/mL, plus any 2 of the following 4:[^7]
- Platelets 181 × 10⁹/L or less
- AST above 48 U/L
- Triglycerides above 156 mg/dL
- Fibrinogen 360 mg/dL or less
:::

These criteria had a specificity of 0.99 and a sensitivity of 0.73.[^7] A child who misses them can still have early MAS.

| Feature | Still's flare | MAS |
| --- | --- | --- |
| Fever | Quotidian spikes | Unremitting |
| Platelets and neutrophils | High | Falling |
| Fibrinogen and ESR | High | Falling |
| Ferritin | High | Very high and climbing |
| AST, LDH, D-dimer | Mildly raised | Markedly raised |

**Treatment ladder:** methylprednisolone 1 g daily for 3 to 5 days, then anakinra, then ciclosporin. Emapalumab is licensed in the US for MAS in Still's disease that fails or cannot tolerate glucocorticoids: 6 mg/kg, then 3 mg/kg every 3 days for 5 doses, then 3 mg/kg twice weekly.[^8] In its trial, 13 of 14 glucocorticoid-refractory patients were in remission by week 8.[^9]

## Work-up {#workup}

::: grid g2
::: card teal
#### Confirm HLH

- Ferritin, triglycerides, fibrinogen, D-dimer, AST, LDH, full count and smear
- sCD25 if available; do not wait for it
- Marrow aspirate and biopsy with cultures; repeat or sample another site if negative
- Perforin expression and CD107a degranulation in primary disease
- Genetics: consanguinity, family history, relapse, young male with EBV, no trigger found
:::

::: card orange
#### Find the trigger

- EBV and CMV PCR, HIV, hepatitis viruses
- Dengue, scrub typhus, leptospira, malaria, leishmania tests, blood cultures
- Tuberculosis work-up on sputum, marrow and tissue
- PET-CT and biopsy of nodes, liver, skin or marrow for lymphoma
- ANA, dsDNA, complement; drug history
:::
:::

> [!warn] **Haemophagocytosis is neither necessary nor sufficient.** It is often absent early and is seen in sepsis and after transfusion. A negative marrow never excludes HLH.

Send EBV serology and autoantibodies before giving IVIG, because pooled immunoglobulin causes false positives.[^12]

## Differential diagnosis {#ddx toc="Mimics"}

| Condition | How it differs |
| --- | --- |
| Sepsis with DIC | Prolonged PT, fibrinogen often high early, ferritin rarely extreme, improves with source control |
| CAR-T CRS and IEC-HS | Timing after infusion; IL-6 dominant CRS first, HLH-like picture as it resolves |
| TTP or HUS | Schistocytes, normal fibrinogen and coagulation |
| Acute liver failure | Ferritin from hepatocyte necrosis, INR out of proportion, no marrow disease |
| DRESS | Eosinophilia, drug latency, facial oedema |
| Severe dengue or scrub typhus | Can cause true secondary HLH; recalculate the HScore if cytopenia and fever persist beyond the expected course |

## Treatment {#tx}

**Principle:** treat the trigger, stop the immune storm and support organs, all on the same day. High-dose glucocorticoid, anakinra and IVIG are the empirical options while the cause is still being sought.[^12]

::: algo
- **Infection: tuberculosis, leishmaniasis, rickettsia** => **Antimicrobial first**Quadruple anti-TB therapy, liposomal amphotericin B, or doxycycline. Avoid HLH-94 immunosuppression.
- **EBV** => **Corticosteroid plus etoposide**Add rituximab 375 mg/m² weekly for 2 to 4 doses; follow EBV DNA.
- **Lymphoma** => **Steroid, short etoposide, then chemotherapy**Biopsy before steroid when the patient can wait.
- **MAS** => **Methylprednisolone and anakinra**Then ciclosporin or emapalumab.
- **CAR-T related** => **Anakinra with or without steroid**Then ruxolitinib.
- **Primary HLH or no trigger** => **Dexamethasone plus etoposide**Genetics, donor search, transplant.
:::

| Agent | Adult dose | Role |
| --- | --- | --- |
| Dexamethasone | 10 mg/m² daily, tapered over weeks | Backbone; crosses into the CNS |
| Methylprednisolone | 1 g daily for 3 to 5 days | First line in MAS |
| Anakinra | 2 to 6 mg/kg daily, up to 10 mg/kg daily in divided doses[^1] | MAS; early undifferentiated HLH |
| IVIG | Up to 1.6 g/kg over 2 to 3 days[^1] | Adjunct, mainly infection-associated |
| Etoposide | 50 to 100 mg/m² once weekly[^1] | Severe or refractory HLH, EBV-HLH, primary HLH |
| Ciclosporin | 2 to 7 mg/kg daily[^1] | MAS with an incomplete response |
| Rituximab | 375 mg/m² weekly, 2 to 4 doses | EBV-HLH, with T-cell directed therapy |
| Ruxolitinib | Specialist dosing | Salvage |
| Emapalumab | Label dosing | Refractory primary HLH; MAS in Still's disease |

### Using etoposide safely

- HLH-94 used 150 mg/m² twice weekly in children. Adults get 50 to 100 mg/m² once weekly, reassessed before every dose.
- **Reduce the dose for renal impairment.** No reduction is recommended for isolated hyperbilirubinaemia or raised transaminases, because the liver injury is caused by the HLH.[^1]
- Keep the cumulative dose below 2 to 3 g/m² to limit secondary leukaemia.[^1]
- Expect the neutrophil nadir 1 to 2 weeks after a dose; persistent cytopenia may be HLH, not the drug.

> [!pearl] **Cytopenia is not a reason to withhold etoposide in HLH.** The marrow recovers when the storm is controlled.

**CNS disease:** MRI and lumbar puncture in any patient with neurological signs. Intrathecal therapy is considered when signs progress or the CSF has not improved after 2 weeks of systemic treatment.[^1]

## ICU care {#icu toc="ICU care"}

- **Do not delay corticosteroids** when organ dysfunction is present.[^10]
- **Reassess at least every 12 hours** to decide whether HLH-directed therapy starts or escalates.[^1]
- **Bleeding risk:** cryoprecipitate for fibrinogen, platelets for bleeding or procedures. Avoid intramuscular injections and unplanned liver biopsy.
- **Shock:** noradrenaline, with adrenal cover already supplied by the corticosteroid.
- **AKI:** renal replacement therapy as usual; adjust etoposide and anakinra.
- **Infection prophylaxis:** Pneumocystis, antifungal and antiviral cover during intensive therapy.
- **Monitor daily:** counts, fibrinogen, ferritin, AST and D-dimer. EBV DNA weekly in EBV-HLH.

| Ferritin and counts after 48 to 72 hours | Action |
| --- | --- |
| Falling ferritin, rising fibrinogen and platelets | Continue, plan a slow taper |
| Plateau | Recheck trigger and infection, add a second agent |
| Rising ferritin or new organ failure | Escalate to etoposide or a targeted blocker, repeat biopsy |

**Prognosis:** adult mortality ranges from 20 to 88%, and malignancy-associated HLH does worst.[^1] In an Indian ICU series of tropical HLH with multiorgan dysfunction, ICU mortality was 70%.[^11]

## Key evidence {#evidence toc="Evidence"}

::: trial
tag neutral: Guideline
t: Adult HLH recommendations (Histiocyte Society)
meta: La Rosée et al. · Blood 2019
row: Corticosteroid first, dose-reduced weekly etoposide, trigger-specific therapy, reassessment every 12 hours in the ICU[^1]
take: **Take-home:** the reference for adult management.
:::

::: trial
tag neutral: Consensus
t: HLH in critically ill children and adults
meta: Hines et al. · Crit Care Med 2022 · endorsed by the Society of Critical Care Medicine
row: Test early in any disproportionate inflammatory response; corticosteroids without delay if organs are failing; IL-1 inhibition and/or ciclosporin for MAS that responds poorly[^10]
take: **Take-home:** HLH-2004, 5 of 8, remains the ICU diagnostic tool.
:::

::: trial
tag benefit: Validation cohort
t: HLH-2004 and HScore in critically ill adults
meta: Knaak et al. · Crit Care 2020
row: HScore cutoff 168: sensitivity 100%, specificity 94.1%[^3]
take: **Take-home:** HScore works in the ICU at almost its original cutoff.
:::

::: trial
tag benefit: Case-control study
t: Revised criteria for familial HLH
meta: Henter et al. · Blood 2024 · 366 cases, children under 16 years
row: HLH-2004 without NK-cell function (5 of 7): accuracy 99.0%[^5]
take: **Take-home:** NK-cell activity is no longer counted among the clinical criteria.
:::

## One-liners {#oneliners toc="One-liners"}

- Sepsis that worsens on the right antibiotics deserves a ferritin.
- Falling ESR with a high CRP is fibrinogen consumption: think HLH.
- Every adult with HLH has lymphoma until imaging and tissue say otherwise.
- Scrub typhus HLH is treated with doxycycline, not etoposide.
- Taper slowly; HLH reactivates when treatment stops too fast.

## Sources {#refs}

::: refs
1. [La Rosée P et al. Recommendations for the management of hemophagocytic lymphohistiocytosis in adults. Blood 2019;133:2465-2477](https://www.thebloodproject.com/wp-content/uploads/2021/10/HLH_BLOOD.pdf)
2. [HiHASC consensus guideline. Diagnosis and investigation of suspected haemophagocytic lymphohistiocytosis in adults. Lancet Rheumatol 2024;6:e51-e62](https://pubmed.ncbi.nlm.nih.gov/38258680/)
3. [Knaak C et al. Hemophagocytic lymphohistiocytosis in critically ill patients: diagnostic reliability of HLH-2004 criteria and HScore. Crit Care 2020;24:244](https://doi.org/10.1186/s13054-020-02941-3)
4. [Clinical profile, treatment and outcome of patients with secondary HLH in critically ill adults: prospective study, AIIMS New Delhi](https://researcher.manipal.edu/en/publications/clinical-profile-treatment-and-outcome-of-patients-with-secondary/)
5. [Henter JI et al. Diagnostic guidelines for familial hemophagocytic lymphohistiocytosis revisited. Blood 2024;144:2308-2318](https://doi.org/10.1182/blood.2024025077)
6. [Fardet L et al. HScore for reactive hemophagocytic syndrome (points and performance table)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112095/table/t1-2425-1-21694-1-10-20210331)
7. [Ravelli A et al. 2016 classification criteria for macrophage activation syndrome complicating systemic JIA. Ann Rheum Dis 2016;75:481-489](https://doi.org/10.1136/annrheumdis-2015-208982)
8. [Emapalumab (Gamifant) US prescribing information, revised June 2025](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a865e0ef-8685-4f69-8838-648c4f3bab47)
9. [De Benedetti F et al. Efficacy and safety of emapalumab in macrophage activation syndrome. Ann Rheum Dis 2023;82:857-865](https://doi.org/10.1136/ard-2022-223739)
10. [Hines MR et al. Consensus-based guidelines for HLH in critically ill children and adults. Crit Care Med 2022;50:860-872](https://doi.org/10.1097/CCM.0000000000005361)
11. [Severe HLH with multiorgan dysfunction in tropical infection: ICU case series](https://pmc.ncbi.nlm.nih.gov/articles/PMC3610451)
12. [2022 EULAR/ACR points to consider at the early stages of suspected HLH/MAS. Ann Rheum Dis 2023;82:1271-1285](https://doi.org/10.1136/ard-2023-224123)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
