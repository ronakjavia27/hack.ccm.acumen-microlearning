<!-- hcm-bundle: clabsi-icu | uid: dqhdsbax | rev: 0 | dialect: 1 -->
---
title: "CLABSI in the ICU — surveillance definition, burden, prevention bundles and management"
h1: "🩸 Central Line-Associated Bloodstream Infection (CLABSI) in the ICU"
subtitle: "Critical care · NHSN surveillance definition, CLABSI versus CRBSI, Indian ICU burden, insertion and maintenance bundles, trial evidence, empiric therapy and line removal"
system: "Infectious Diseases"
subtopic: "Healthcare-Associated Infections"
chips: ["NHSN definition", "CLABSI vs CRBSI", "Insertion bundle", "Maintenance bundle", "Chlorhexidine", "3SITES", "CLEAN", "Indian HAI network"]
footer: "Sources: CDC/NHSN Patient Safety Component Manual (January 2026), SHEA/IDSA/APIC 2022 CLABSI update, IDSA 2009 catheter-related infection guideline, 3SITES, CLEAN, Dressing Study, Keystone ICU project, Climo 2013 and Indian HAI network surveillance; retrieved 2026-12-15 · Educational summary, confirm with local protocol."
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** CLABSI is a *surveillance* label: a laboratory-confirmed bloodstream infection with an eligible central line in place on the date of event or the day before, and no other site that explains the organism. Prevent it with an insertion bundle (checklist, ultrasound, maximal sterile barrier, alcoholic chlorhexidine, subclavian site preferred in the ICU) and a maintenance bundle (daily chlorhexidine bathing, chlorhexidine dressing, hub disinfection, daily review of need). For a suspected line infection, take cultures first, start vancomycin plus Gram-negative cover chosen from your local antibiogram, and remove the line when the organism or the patient demands it.[^1][^2][^3]

A central venous catheter (CVC) is a lifeline in the ICU and also its commonest intravascular source of healthcare-associated bloodstream infection. The infection is largely preventable: ICUs that applied a short evidence-based checklist cut their rates sharply and held the gain.[^5]

::: grid g2
::: card teal
#### Why the ICU is the high-risk place

- Multilumen lines accessed many times a day
- Emergency insertions, femoral and jugular sites
- Long line duration and parenteral nutrition
- Immunosuppression, shock and multi-organ failure
- Heavy exposure to broad-spectrum antibiotics and resistant flora
:::

::: card blue
#### What this note covers

- The NHSN definition and how cases are counted
- CLABSI versus catheter-related bloodstream infection (CRBSI)
- Indian ICU rates and organisms
- Insertion and maintenance bundles with the trials behind them
- Empiric therapy, line removal and duration
:::
:::

## NHSN definition of CLABSI {#nhsn toc="NHSN definition"}

The CDC National Healthcare Safety Network (NHSN) definition is used for surveillance and benchmarking. It does not need a catheter culture or proof that the catheter is the source.[^1][^13]

| Event | Organism | Clinical element | Other rules |
| --- | --- | --- | --- |
| ! LCBI-1 | Recognised bacterial or fungal pathogen (not a common commensal) in one or more blood cultures | None needed | Not related to an infection at another site |
| ! LCBI-2 | Same common commensal in two or more blood specimens collected on separate occasions | Fever (>38.0°C), chills or hypotension | Not related to an infection at another site |
| ! LCBI-3 (age 1 year or less) | Same common commensal in two or more separate blood specimens | Fever (>38.0°C), hypothermia (<36.0°C), apnoea or bradycardia | Not related to an infection at another site |
| ! MBI-LCBI | Only mucosal barrier injury organisms (for example viridans streptococci) | As LCBI-1, -2 or -3 | Allogeneic stem-cell transplant criteria, or neutropenia |

Neutropenia for MBI-LCBI means an absolute neutrophil count or white cell count below 500 cells/mm³ on two separate days within the 7-day window around the positive specimen.[^1]
{: .small}

### How a case is timed

::: steps
- **Line eligibility**A central line becomes eligible once it has been accessed in an inpatient location for more than two consecutive calendar days (eligible from line day 3). It stays eligible until the day after removal or discharge.
- **Infection window period**Seven days: the date of the first positive blood specimen, the 3 calendar days before and the 3 calendar days after.
- **Date of event**For LCBI-1, the collection date of the first positive specimen. For LCBI-2 and LCBI-3, the first day any criterion element occurs inside the window.
- **CLABSI**An LCBI with an eligible organism where an eligible central line is present on the date of event or the day before.
- **Repeat infection timeframe**Fourteen days, with the date of event as day 1. Later positives in this period join the same event instead of counting as new.
:::

A blood organism is called *secondary* (and is not a CLABSI) only when it matches an organism from a qualifying site-specific infection, such as pneumonia or a urinary infection, or is itself an element of that infection. The secondary attribution period is the infection window plus the repeat infection timeframe, usually 14 to 17 days.[^1]

> [!warn] **Excluded from the CLABSI count:** ECMO in place for more than 2 days, a ventricular assist device or total artificial heart (same timing rule), documented patient injection into the line ("observed injecting" or "suspected of injecting"), epidermolysis bullosa, Munchausen syndrome by proxy, and pus at a non-central vascular access site with a matching blood organism. Picking at or biting the line does not count as patient injection.[^1]

## CLABSI versus CRBSI {#vs toc="CLABSI vs CRBSI"}

| Feature | CLABSI | CRBSI |
| --- | --- | --- |
| Purpose | Surveillance, benchmarking, reporting | Clinical diagnosis |
| Proves the catheter is the source | No | Yes |
| Catheter culture needed | No | Yes: paired cultures or tip culture |
| Typical numbers | Higher, because other sources are not proved or excluded by culture | Lower |
| Diagnostic tests | None beyond blood cultures | Differential time to positivity of 2 h or more; hub-to-peripheral colony count ratio of 3:1 or more; tip above 15 CFU (roll-plate) with the same organism |
| Used by | Infection control team, NHSN, quality dashboards | Treating team deciding on line removal and duration |

A CLABSI can be a true CRBSI, a bloodstream infection from another source that was not recognised, or contamination. The bedside job is to work out which.[^3][^13]

## Burden: global and Indian ICU data {#burden toc="Burden"}

CLABSI is linked to excess mortality and a longer hospital stay in adult patients, in both CLABSI and CRBSI studies.[^15] AHRQ's national CLABSI project modelled its savings on a 12 to 25 percent mortality assumption per infection.[^12]

### Indian HAI surveillance network (2017–2024)

The All-India Institute of Medical Sciences network pooled data from around 200 adult, paediatric and neonatal ICUs in 54 hospitals: 8629 laboratory-confirmed CLABSI events over 977 052 central line-days.[^9]

::: dist
- Neonatal ICU | 100 | 13.86 per 1000 central line-days
- Adult ICU | 63 | 8.68 per 1000 central line-days
- Paediatric ICU | 48 | 6.71 per 1000 central line-days
:::

- Pooled CLABSI rate **8.83 per 1000 central line-days**; pooled central line utilisation ratio 0.32 (adult ICUs 0.38).[^9]
- 89.4% of pathogens were bacterial and 10.6% fungal. *Klebsiella pneumoniae* (22.8%) and *Acinetobacter baumannii* (20.4%) were the commonest in every ICU type.[^9]
- Carbapenem resistance: 87.1% of *A. baumannii* and 77.7% of *K. pneumoniae* isolates tested.[^9]
- An earlier network report found carbapenem resistance in 72% of *Klebsiella* bloodstream infections and neonatal ICU CLABSI rates above 20 per 1000 central line days.[^10]
- During the COVID-19 pandemic, central line-associated candidaemia ran at 4.53 per 1000 central line days in COVID-19 ICUs versus 1.73 in non-COVID ICUs; mortality with candidaemia was 61% versus 41%.[^11]

> [!info] **Reading the Indian numbers:** the pooled adult ICU rate is 8.68 per 1000 central line-days.[^9] The Keystone ICUs started with a mean of 7.7 per 1000 catheter-days and fell to a mean of 1.4 at 16 to 18 months with a checklist-based bundle; the two surveillance definitions differ slightly.[^5]

## Pathogenesis, risk factors and organisms {#patho toc="Pathogenesis"}

| Route | Where the organism comes from | When it dominates |
| --- | --- | --- |
| Extraluminal | Skin at the insertion site tracks along the outside of the catheter | Short-term CVCs (under 15 to 20 days) |
| Intraluminal | Contaminated hub and connector, then the lumen | Long-term catheters |
| Other | Haematogenous seeding from a distant site; contaminated infusate | Less common |

Short-term CVCs are colonised mainly from the skin puncture site; long-term CVCs from a contaminated hub.[^13]

### Risk factors

- Prolonged hospitalisation before catheterisation and prolonged duration of catheterisation
- Heavy microbial colonisation of the insertion site or of the catheter hub
- Multilumen catheters
- Femoral or internal jugular insertion rather than subclavian[^4]
- Insertion during an emergency such as cardiac arrest or trauma, when full asepsis is hard[^16]
- Parenteral nutrition, neutropenia and immunosuppression[^14]

### Common organisms

Coagulase-negative staphylococci, *Staphylococcus aureus*, *Enterococcus* species, *Candida* species and Gram-negative bacilli cause most infections.[^14] In Indian ICUs Gram-negative organisms lead the list, and carbapenem resistance in them is the main driver of empiric choices.[^9]

## Bundle across the line's life {#bundle toc="Bundle"}

::: figure bundle-flow wide alt="Flow of CLABSI prevention across a central line: decide, insert, maintain, review daily and remove"
Figure 1. The four-stage CLABSI bundle, from the decision to insert to removal.[^2]
<svg viewBox="0 0 420 372">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="20" y="10" width="380" height="68" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="31" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">1  Decide</text>
<text x="210" y="50" font-size="11" fill="var(--ink)" text-anchor="middle">Evidence-based list of indications</text>
<text x="210" y="66" font-size="11" fill="var(--ink)" text-anchor="middle">Trained, competency-assessed operator</text>
<path d="M210,78 L210,96" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="96" width="380" height="84" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="117" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">2  Insert</text>
<text x="210" y="136" font-size="11" fill="var(--ink)" text-anchor="middle">Checklist, hand hygiene, cart or kit</text>
<text x="210" y="152" font-size="11" fill="var(--ink)" text-anchor="middle">Ultrasound guidance, maximal sterile barrier</text>
<text x="210" y="168" font-size="11" fill="var(--ink)" text-anchor="middle">Alcoholic chlorhexidine, subclavian site in the ICU</text>
<path d="M210,180 L210,198" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="198" width="380" height="84" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="219" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">3  Maintain</text>
<text x="210" y="238" font-size="11" fill="var(--ink)" text-anchor="middle">Daily chlorhexidine bathing, chlorhexidine dressing</text>
<text x="210" y="254" font-size="11" fill="var(--ink)" text-anchor="middle">Disinfect hubs before every access</text>
<text x="210" y="270" font-size="11" fill="var(--ink)" text-anchor="middle">Transparent dressing every 7 days, gauze every 2 days</text>
<path d="M210,282 L210,300" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="20" y="300" width="380" height="62" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="321" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">4  Review daily and remove</text>
<text x="210" y="340" font-size="11" fill="var(--ink)" text-anchor="middle">Remove nonessential catheters</text>
<text x="210" y="355" font-size="11" fill="var(--ink)" text-anchor="middle">Surveillance with feedback to the unit</text>
</svg>
:::

### Essential practices (SHEA/IDSA/APIC 2022)

| Practice | Evidence quality |
| --- | --- |
| == Before insertion |
| Easy access to an evidence-based list of indications for CVC use | Low |
| Education and competency assessment of staff on CLABSI prevention | Moderate |
| Daily chlorhexidine bathing of ICU patients older than 2 months | High |
| == At insertion |
| Checklist or similar process to ensure adherence to infection prevention practices | Moderate |
| Hand hygiene before insertion or manipulation | Moderate |
| Subclavian site preferred when the catheter is placed in the ICU | High |
| All-inclusive catheter cart or kit | Moderate |
| Ultrasound guidance for insertion | High |
| Maximum sterile barrier precautions | Moderate |
| Alcoholic chlorhexidine (2% gluconate or more) for skin preparation | High |
| == After insertion |
| Appropriate nurse-to-patient ratio, with float nurses limited in ICUs | High |
| Chlorhexidine-containing dressings for patients older than 2 months | High |
| Transparent dressing and site care with chlorhexidine at least every 7 days; gauze every 2 days; sooner if soiled, loose or damp | Moderate |
| Disinfect catheter hubs, needleless connectors and injection ports before accessing the catheter | Moderate |
| Remove nonessential catheters | Moderate |
| Replace administration sets not used for blood, blood products or lipids at intervals up to 7 days | High |
| CLABSI surveillance in ICU and non-ICU settings | High |
{: noclass}

## Insertion in detail {#insertion toc="Insertion"}

### Choice of site

The 3SITES trial randomised 3471 ICU catheters to subclavian, jugular or femoral insertion. The composite of catheter-related bloodstream infection and symptomatic deep-vein thrombosis occurred at 1.5, 3.6 and 4.6 per 1000 catheter-days respectively. The subclavian route carried a higher pneumothorax risk (1.5% versus 0.5% for the jugular route).[^4]

- Subclavian is preferred in the ICU when it is suitable and the operator is skilled.
- Choose jugular with ultrasound where a pneumothorax is not acceptable (severe hypoxaemia, coagulopathy that cannot be corrected).
- Avoid femoral insertion for long-term use. Dialysis patients may need individual assessment of the subclavian route because of venous stenosis.[^2]

### Skin antisepsis

Use chlorhexidine in alcohol at 2% or more. In the CLEAN trial 2% chlorhexidine in 70% isopropyl alcohol cut catheter-related infection to 0.28 versus 1.77 per 1000 catheter-days with povidone iodine in alcohol, and scrubbing the skin with detergent first did not add benefit. Severe skin reactions were more frequent with chlorhexidine (2.6% versus 0.7%).[^6]

### Barrier and process

- Cap, mask, sterile gown, sterile gloves and a full-body drape for the patient, whatever the site
- A checklist read aloud, with authority for any team member to stop the procedure if a step is skipped
- An all-inclusive cart or kit so nothing is fetched mid-procedure
- Ultrasound guidance with a sterile probe cover

> [!warn] **Emergency lines:** insertion during an emergency raises the infection risk.[^16] Replace a line placed without full asepsis (cardiac arrest, trauma, transport) with a properly placed line once the patient is stable.

## Maintenance in detail {#maint toc="Maintenance"}

### Daily chlorhexidine bathing

In a cluster-randomised crossover trial across nine ICUs and bone-marrow transplant units, daily 2% chlorhexidine-impregnated washcloths lowered hospital-acquired bloodstream infection to 4.78 versus 6.60 per 1000 patient-days (28% lower) and multidrug-resistant organism acquisition to 5.10 versus 6.60 (23% lower).[^8]

### Dressings and site care

- Change a transparent dressing with a chlorhexidine-based antiseptic at least every 7 days, and change gauze every 2 days; replace any dressing that is soiled, loose or damp.[^2]
- A chlorhexidine-impregnated sponge dressing cut major catheter-related infection from 1.4 to 0.6 per 1000 catheter-days; 7-day changes were as safe as 3-day changes.[^7]
- Watch for contact dermatitis under chlorhexidine dressings; severe cases occurred in 5.3 per 1000 catheters.[^7]

### Hubs, connectors and administration sets

- Disinfect hubs, needleless connectors and injection ports before every access.[^2]
- Replace administration sets not used for blood, blood products or lipids at intervals up to 7 days (the earlier interval was 4 days).[^2]
- Limit the number of lumens and the number of times the system is opened.

### Daily review and removal

- Ask on every round: is this line needed today? Remove nonessential catheters.
- Do not replace CVCs or arterial catheters on a schedule; routine replacement is not recommended.[^2]
- Keep a stable nursing team: a good nurse-to-patient ratio with few float nurses is an essential practice in the ICU.[^2]

### Additional approaches when rates stay high

Use these only when CLABSI persists despite full adherence to the essential practices.[^2]

- Antiseptic- or antimicrobial-impregnated CVCs (adults)
- Antimicrobial lock therapy for long-term CVCs
- Recombinant tPA once weekly after haemodialysis through a CVC
- Infusion or vascular access teams
- Antimicrobial ointment at haemodialysis catheter sites (mupirocin is advised against)
- Antiseptic-containing hub or connector caps and port protectors

> [!warn] **Not recommended:** antimicrobial prophylaxis for short-term or tunnelled catheters while they are in place, and routine replacement of CVCs or arterial catheters.[^2]

## Key trials {#evidence toc="Trials"}

::: trial
tag benefit: Quality improvement cohort
t: Keystone ICU project: five-item checklist across Michigan ICUs
meta: Pronovost et al. · NEJM 2006 · 103 ICUs reporting, 375 757 catheter-days
row: **Result:** the median catheter-related bloodstream infection rate fell from 2.7 per 1000 catheter-days at baseline to 0 at 3 months. The mean rate fell from 7.7 to 1.4 at 16 to 18 months, an incidence-rate ratio of 0.34 (95% CI 0.23 to 0.50).[^5]
take: **Take-home:** a short checklist plus a culture where any team member may stop the procedure produces a large, sustained fall in infections.
:::

::: trial
tag benefit: Randomised trial
t: 3SITES: subclavian versus jugular versus femoral
meta: Parienti et al. · NEJM 2015 · 3471 catheters in 3027 ICU patients
row: **Result:** bloodstream infection or symptomatic deep-vein thrombosis occurred at 1.5 (subclavian), 3.6 (jugular) and 4.6 (femoral) per 1000 catheter-days. The hazard ratio was 3.5 (95% CI 1.5 to 7.8) for femoral versus subclavian and 2.1 (95% CI 1.0 to 4.3) for jugular versus subclavian. Pneumothorax needing a chest tube followed 13 subclavian insertions (1.5%) and 4 jugular insertions (0.5%).[^4]
take: **Take-home:** subclavian insertion lowers infection and thrombosis; its price is pneumothorax risk, so operator skill matters.
:::

::: trial
tag benefit: Randomised trial
t: CLEAN: chlorhexidine-alcohol versus povidone iodine-alcohol
meta: Mimoz et al. · Lancet 2015 · 2349 patients from 11 French ICUs
row: **Result:** catheter-related infection 0.28 versus 1.77 per 1000 catheter-days (hazard ratio 0.15, 95% CI 0.05 to 0.41). Catheter-related bloodstream infection hazard ratio 0.21 (95% CI 0.07 to 0.59). Severe skin reactions 27 patients (2.6%) versus 7 (0.7%). Detersion before antisepsis changed nothing (hazard ratio 1.03).[^6]
take: **Take-home:** use 2% chlorhexidine in alcohol for skin preparation; skip the detergent scrub.
:::

::: trial
tag benefit: Randomised trial
t: Dressing Study: chlorhexidine sponge and dressing interval
meta: Timsit et al. · JAMA 2009 · 1636 evaluable ICU patients, 28 931 catheter-days
row: **Result:** the chlorhexidine-impregnated sponge lowered major catheter-related infection (0.6 versus 1.4 per 1000 catheter-days, hazard ratio 0.39, 95% CI 0.17 to 0.93) and catheter-related bloodstream infection (0.40 versus 1.3, hazard ratio 0.24, 95% CI 0.09 to 0.65). One infection was prevented per 117 catheters. Dressing changes every 7 days were non-inferior to every 3 days for colonisation (7.8% versus 8.6%).[^7]
take: **Take-home:** chlorhexidine dressings work even when background rates are low, and fewer dressing changes are safe.
:::

::: trial
tag benefit: Cluster-randomised crossover trial
t: Daily chlorhexidine bathing in ICUs and transplant units
meta: Climo et al. · NEJM 2013 · 7727 patients, nine units in six hospitals
row: **Result:** hospital-acquired bloodstream infection 4.78 versus 6.60 per 1000 patient-days (28% lower, P=0.007); acquisition of multidrug-resistant organisms 5.10 versus 6.60 (23% lower, P=0.03).[^8]
take: **Take-home:** bathe every ICU patient daily with chlorhexidine; the gain extends beyond the line itself to resistant-organism carriage.
:::

## Suspected CLABSI at the bedside {#suspect toc="Suspected CLABSI"}

Fever or hypotension in a patient with a CVC is a CLABSI until another source is proved. Look at the exit site and tunnel, and also at the lungs, urine, abdomen, wounds and other devices before blaming the line.

::: algo
- **1 · Culture first**Peripheral venepuncture and a sample from the catheter hub (each lumen), both before antibiotics. => **Why**Paired cultures let you apply differential time to positivity of 2 h or more or a ratio of 3:1 or more.
- **2 · Empiric cover**Vancomycin where MRSA prevalence is high; add Gram-negative cover from local data for severe illness, neutropenia or a femoral line. => **Avoid**Do not use linezolid for empiric therapy.
- **3 · Antifungal**Add an echinocandin for sepsis with parenteral nutrition, a femoral catheter, immunosuppression or prolonged broad-spectrum antibiotics. => **Reason**Candida is among the commonest causes of line infection.
- **4 · Decide on the line**Remove for the organisms and situations in the list below; otherwise reassess at 48 to 72 h. => **Rule**Never guidewire-exchange a line suspected to be infected; resite.
- **5 · Repeat cultures**Take them at 48 to 72 h on therapy. => **Clock**Day 1 of antibiotic duration is the first day with negative blood cultures.
:::

### Remove a short-term CVC when

- The organism is *S. aureus*, an enterococcus, a Gram-negative bacillus, a fungus or a mycobacterium.[^3]
- The patient has severe sepsis or shock attributed to the line.
- There is a tunnel or pocket infection, suppurative thrombophlebitis or endocarditis.
- Bacteraemia persists 72 h into effective therapy.

### Empiric Gram-negative choice in resistant settings

IDSA advises choosing Gram-negative cover from local susceptibility data and the severity of illness (a fourth-generation cephalosporin, a carbapenem or a β-lactam/β-lactamase inhibitor, with or without an aminoglycoside), and a combination for multidrug-resistant bacilli such as *Pseudomonas aeruginosa* where they are likely.[^3] Where carbapenem resistance in *Klebsiella* reaches 77.7%, as in the Indian network, the unit antibiogram, not a textbook default, sets the first-line agent.[^9]

## Definitive therapy and duration {#mgmt toc="Therapy"}

| Organism | Catheter | Duration if uncomplicated | Extras |
| --- | --- | --- | --- |
| Coagulase-negative staphylococci | Remove or salvage a long-term line | 5 to 7 days if removed; 10 to 14 days with lock therapy if retained | One positive set is often contamination |
| *S. aureus* | Remove | 4 to 6 weeks; 14 days only if the line is removed, there is no diabetes, immunosuppression or prosthesis, transoesophageal echo is negative and fever and bacteraemia clear within 72 h | Echo, repeat cultures, ID consultation; no lock salvage |
| *Enterococcus* | Remove | 7 to 14 days | Echo if bacteraemia persists |
| Gram-negative bacilli | Remove short-term lines | 7 to 14 days | Narrow to susceptibility |
| *Candida* | Remove | 14 days after the first negative blood culture and resolution of symptoms | Echinocandin first; dilated eye examination |

Complicated infection (bacteraemia beyond 72 h, endocarditis, suppurative thrombophlebitis or osteomyelitis) needs 4 to 6 weeks, with echo and imaging for metastatic foci.[^3]

Antibiotic lock therapy with systemic treatment can salvage a long-term catheter infected with a coagulase-negative staphylococcus or a Gram-negative bacillus when the line is hard to replace. A short-term ICU line is simply removed.[^3]

## Special ICU situations {#special toc="Special situations"}

- **Haemodialysis catheters:** the SHEA update lists antimicrobial lock therapy, weekly recombinant tPA after dialysis and antimicrobial ointment at the exit site as additional approaches; mupirocin is advised against.[^2]
- **Neutropenia and stem-cell transplant:** gut mucosal injury lets viridans streptococci into the blood; NHSN classes these as a separate subset, MBI-LCBI. They are still treated as real infections.[^1]
- **ECMO and ventricular assist devices:** excluded from the NHSN count when in place for more than 2 days, but the patient still needs the same bundle and the same alertness.[^1]
- **Candidaemia:** central line-associated candidaemia rose sharply in Indian COVID-19 ICUs, so keep the empiric antifungal threshold low in a long-stay patient with a line, parenteral nutrition and broad-spectrum antibiotics.[^11]

## Surveillance and unit metrics {#surveil toc="Surveillance"}

::: formula
CLABSI rate = CLABSIs ÷ central line days × 1000
:::

::: formula
Device utilisation ratio (DUR) = central line days ÷ patient days
:::

::: formula
Standardised infection ratio (SIR) = observed CLABSIs ÷ predicted CLABSIs
:::

The SIR is calculated only when the predicted number of events is 1 or more. The standardised utilisation ratio (SUR) is observed central line days divided by predicted central line days from the NHSN baseline.[^1]

- Report rate and utilisation together: a falling rate with a rising DUR may only reflect more line days in the denominator.
- Audit each insertion with the checklist and each shift with a maintenance checklist; feed the results back to the unit.
- Review every CLABSI as a case: organism, site, line day, inserter, adherence to each bundle item.
- CLABSI surveillance in ICU and non-ICU settings is an essential practice.[^2]

## Pitfalls {#pitfalls}

> [!warn] **Pitfall:** a single positive blood culture with a common skin commensal is usually contamination. LCBI-2 requires the same organism in two or more specimens drawn on separate occasions plus a clinical element.[^1]

> [!warn] **Pitfall:** blaming the line while another source is active. A blood organism that matches pneumonia, a urinary infection or an abdominal infection is a secondary bloodstream infection, not a CLABSI.[^1]

> [!warn] **Pitfall:** starting antibiotics before cultures, which removes the chance to apply differential time to positivity or the colony-count ratio.

> [!warn] **Pitfall:** exchanging an infected line over a guidewire. Resite instead.

> [!pearl] **Pearl:** the checklist works only when any member of the team may stop the procedure. The Keystone ICUs paired the checklist with that authority.[^5]

> [!pearl] **Pearl:** a CLABSI rate without the line-day denominator tells you nothing. Always read it next to the device utilisation ratio.[^1]

## Sources {#sources}

Definitions follow the January 2026 NHSN manual; prevention practices and evidence grades follow the 2022 SHEA/IDSA/APIC update; management follows the 2009 IDSA guideline. Antibiotic choice must follow the unit antibiogram. Confirm with local protocol. Retrieved 2026-12-15.
{: .small}

::: refs
1. [CDC/NHSN Patient Safety Component Manual, Chapter 4: Bloodstream Infection Event (BSI/CLABSI), January 2026](https://www.cdc.gov/nhsn/pdfs/pscmanual/4psc_clabscurrent.pdf)
2. [Buetti N, Marschall J, et al. Strategies to prevent central line-associated bloodstream infections in acute-care hospitals: 2022 update. Infect Control Hosp Epidemiol 2022;43:553-569](https://pmc.ncbi.nlm.nih.gov/articles/PMC9096710/)
3. [Mermel LA, Allon M, Bouza E, et al. Clinical practice guidelines for the diagnosis and management of intravascular catheter-related infection: 2009 update by IDSA. Clin Infect Dis 2009;49:1-45](https://pmc.ncbi.nlm.nih.gov/articles/PMC4039170)
4. [Parienti JJ, Mongardon N, Mégarbane B, et al. Intravascular complications of central venous catheterization by insertion site (3SITES). N Engl J Med 2015;373:1220-1229](https://pubmed.ncbi.nlm.nih.gov/26398070/)
5. [Pronovost P, Needham D, Berenholtz S, et al. An intervention to decrease catheter-related bloodstream infections in the ICU. N Engl J Med 2006;355:2725-2732](https://pubmed.ncbi.nlm.nih.gov/17192537/)
6. [Mimoz O, Lucet JC, Kerforne T, et al. Chlorhexidine-alcohol versus povidone iodine-alcohol antisepsis for catheter-related infection prevention (CLEAN). Lancet 2015;386:2069-2077; trial abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC4796470/)
7. [Timsit JF, Schwebel C, Bouadma L, et al. Chlorhexidine-impregnated sponges and less frequent dressing changes for prevention of catheter-related infections in critically ill adults. JAMA 2009;301:1231-1241](https://pubmed.ncbi.nlm.nih.gov/19318651/)
8. [Climo MW, Yokoe DS, Warren DK, et al. Effect of daily chlorhexidine bathing on hospital-acquired infection. N Engl J Med 2013;368:533-542](https://pubmed.ncbi.nlm.nih.gov/23388005/)
9. [Profile of central line-associated bloodstream infections in adult, paediatric and neonatal ICUs of an Indian HAI surveillance network: a 7-year multicentric study. Lancet Glob Health 2025;13:e1564-e1573](https://pubmed.ncbi.nlm.nih.gov/40845882/)
10. [Health-care-associated bloodstream and urinary tract infections in a network of hospitals in India. Lancet Glob Health 2022;10:e1317-e1325](https://pubmed.ncbi.nlm.nih.gov/35961355/)
11. [Candidaemia and central line-associated candidaemia in a network of Indian ICUs: impact of the COVID-19 pandemic. Mycoses 2024;67:e13790](https://pubmed.ncbi.nlm.nih.gov/39278818/)
12. [AHRQ CUSP CLABSI project: infections avoided, excess costs averted and changes in mortality rate](https://www.ahrq.gov/hai/cusp/clabsi-final-companion/clabsicomp4c.html)
13. [Pathogenesis and diagnosis of catheter-related bloodstream infection (review)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3170570)
14. [Catheter-related bloodstream infection, Interna Szczeklika (McMaster Textbook of Internal Medicine)](https://empendium.com/mcmtextbook/chapter/B31.II.18.8.)
15. [Impact of central-line-associated and catheter-related bloodstream infections: a systematic review and meta-analysis. J Hosp Infect 2024](https://doi.org/10.1016/j.jhin.2024.08.002)
16. [Clinical impacts and risk factors for central line-associated bloodstream infection: a systematic review. Cureus 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10368959/)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
