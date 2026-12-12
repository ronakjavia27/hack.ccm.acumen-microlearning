<!-- hcm-bundle: teg-vs-rotem | uid: ngtr28c4 | rev: 0 | dialect: 1 -->
---
title: "TEG versus ROTEM — viscoelastic testing modes, parameters and bleeding algorithms"
h1: "🩸 TEG versus ROTEM"
subtitle: "Viscoelastic haemostatic assays · principle, parameters, assay modes, clinical use and pitfalls"
system: "Hematology"
subtopic: "Viscoelastic Testing"
chips: ["Principle", "Parameter crosswalk", "TEG modes", "ROTEM modes", "Bleeding algorithm"]
footer: "Sources: repository theory note; European trauma guideline 2023; ITACTIC (2021); Gonzalez (Ann Surg 2016) · Educational summary, verify against current local protocols."
template: "v1"
date_added: "2026-12-09"
---

## Core principle {#core toc="Principle"}

TEG (thromboelastography) and ROTEM (rotational thromboelastometry) are whole-blood **viscoelastic haemostatic assays (VHAs)**. They give a dynamic bedside picture of clot initiation, propagation, strength and breakdown. They are conceptually similar but **not numerically interchangeable**: mechanics, activators, reagents, algorithms and reference ranges differ.

About 300 µL of citrated or fresh whole blood is analysed at 37 °C under low shear. A pin and cup oscillate relative to each other; as the platelet-fibrin clot strengthens, motion is transmitted to the sensor and drawn as a time-amplitude trace. Later amplitude loss reflects clot retraction or fibrinolysis.

| Phase | Biology | Determinants | Question |
| --- | --- | --- | --- |
| Initiation | Initial thrombin and fibrin formation | Factor activity, heparin, DOACs, severe hypothermia or acidosis | Delayed enzymatic initiation? |
| Propagation | Thrombin burst, fibrin polymerisation, platelet recruitment | Fibrinogen, platelets, factor XIII | Does the clot build promptly? |
| Maximum strength | Stable platelet-fibrin clot | Platelets plus fibrinogen; factor XIII | Is the clot strong enough? |
| Lysis | Clot breakdown | Plasmin, activators and inhibitors, retraction | Pathological fibrinolysis? |

> [!warn] **Nuance:** amplitude is an ex vivo mechanical signal, not a measure of any single factor or of in vivo haemostasis. It misses shear-dependent primary haemostasis and vWF function.

### Mechanical difference

::: grid g2
::: card teal
#### TEG

- Cup oscillates, pin stationary.
- Torque passes from cup through the clot to the pin.
:::

::: card blue
#### ROTEM

- Pin oscillates, cup stationary.
- Pin meets increasing resistance as the clot firms.
:::
:::

## Parameter crosswalk {#param toc="Parameters"}

| Domain | TEG | ROTEM | Meaning |
| --- | --- | --- | --- |
| Initiation | R time (rapid TEG: ACT) | CT | Time to 2 mm amplitude |
| Early propagation | K time | CFT | Time from 2 to 20 mm; shorter is faster |
| Propagation rate | Alpha angle | Alpha angle | Slope of clot growth |
| Clot strength | MA | MCF | Maximum strength, mostly platelet-fibrin |
| Early strength | Early amplitudes (newer systems) | A5, A10, A20 | Faster treatment decisions |
| Fibrinolysis | LY30, CL30 | LI30, ML, CLI | Amplitude loss after maximum |

### Interpretation key

- **Long R or CT:** factor deficiency, anticoagulant, dilution, residual heparin.
- **Long K or CFT, low alpha:** slow propagation, especially low functional fibrinogen; thrombocytopenia may contribute.
- **Low MA or MCF:** weak clot from low fibrinogen, platelets, or both.
- **High LY30 or ML:** hyperfibrinolysis.
- **Short R/CT, steep alpha, high MA/MCF:** hypercoagulable phenotype; do not start antithrombotics from this alone.

> [!warn] **Never** apply a ROTEM threshold to TEG, or the reverse. Validate cut-offs locally for the exact platform, reagent and context.

## Assay modes {#modes}

### TEG

| Mode | Principle | Use |
| --- | --- | --- |
| Kaolin TEG | Contact (intrinsic) activation | Global baseline; post-cardiac surgery bleeding |
| Rapid TEG | Tissue factor plus kaolin | Fast result in trauma and massive haemorrhage |
| Heparinase TEG | Heparinase neutralises heparin | Is a long R due to residual heparin? Post-CPB, ECMO |
| Functional fibrinogen | GPIIb/IIIa inhibition isolates fibrin | Fibrinogen versus platelet deficit |
| Platelet Mapping | AA and ADP channels | Aspirin or P2Y12 inhibition; not a stand-alone bleeding predictor |

### ROTEM

| Mode | Principle | Use |
| --- | --- | --- |
| EXTEM | Tissue factor | First-line bleeding screen: trauma, obstetrics, liver transplant, cardiac surgery |
| INTEM | Ellagic acid contact activation | Intrinsic pathway; compare with HEPTEM |
| HEPTEM | INTEM plus heparinase | Residual heparin after CPB |
| FIBTEM | EXTEM plus cytochalasin D (platelet inhibition) | Functional fibrinogen; early hypofibrinogenaemia |
| APTEM | EXTEM plus aprotinin | Confirms suppressible hyperfibrinolysis |
| NATEM | Minimal activation | Slower, less standardised; not for urgent haemorrhage |

### High-yield ROTEM patterns

| Pattern | Meaning |
| --- | --- |
| EXTEM CT long, HEPTEM CT normal | Heparin effect; not factor deficiency |
| EXTEM and FIBTEM A5/MCF both low | Functional fibrinogen deficit: replace fibrinogen |
| EXTEM MCF low, FIBTEM preserved | Platelet deficit or dysfunction |
| EXTEM ML high, APTEM corrects | Hyperfibrinolysis |
| EXTEM CT long, FIBTEM adequate | Factor deficiency or anticoagulant effect |

> [!pearl] **Pearl:** first decide if the problem is initiation, fibrinogen, platelets or lysis. FFP for every abnormal trace risks overload, dilution and needless exposure.

## TEG versus ROTEM {#compare toc="Compare"}

| Domain | TEG | ROTEM |
| --- | --- | --- |
| Measurement | Whole-blood viscoelastic clot dynamics | Same |
| Initiation panels | Kaolin, rapid TEG, heparinase | EXTEM, INTEM, HEPTEM |
| Fibrinogen isolation | Functional fibrinogen | FIBTEM |
| Antifibrinolysis check | Lysis indices | APTEM vs EXTEM |
| Platelet pharmacology | Platelet Mapping | Separate testing by system |
| Early amplitude | Newer systems | A5, A10 embedded in algorithms |
| Evidence | Strongest in cardiac surgery, liver transplantation and trauma for both {colspan="2"} |

Pick one platform based on local expertise and a validated protocol; neither is universally superior.

## Clinical uses {#use toc="Clinical use"}

::: grid g2
::: card red
#### Major trauma

- Run a rapid VHA early with Hb, platelets, PT/INR, Clauss fibrinogen, ionised calcium, temperature and acid-base.
- Control bleeding and correct physiology first (warming, calcium, perfusion).
- Give TXA promptly; do not wait for VHA.
- Fibrinogen concentrate or cryoprecipitate for functional deficit, or Clauss fibrinogen ≤1.5 g/L with major bleeding.
- Prolonged initiation: look for warfarin, DOAC, heparin; use PCC, plasma or specific reversal by cause.
- Low global strength with preserved fibrin: consider platelets.
:::

::: card purple
#### Cardiac surgery and CPB

- Residual heparin, dilution, consumption, platelet dysfunction, hypofibrinogenaemia coexist.
- Pair INTEM with HEPTEM, or kaolin TEG with heparinase TEG.
- VHA-guided algorithms reduce transfusion in bleeding patients; routine testing to predict bleeding is not recommended.
:::

::: card green
#### Liver disease and transplant

- Useful for low fibrinogen and hyperfibrinolysis in transplant or procedural bleeding.
- Cirrhosis has rebalanced haemostasis: abnormal INR or VHA alone does not mean bleeding risk.
:::

::: card orange
#### Obstetric haemorrhage and ECMO

- FIBTEM or functional fibrinogen finds fibrinogen deficit faster than lab assays; use in active severe bleeding.
- ECMO: not the sole heparin monitor; combine with anti-Xa or aPTT/ACT, platelets, fibrinogen.
:::
:::

::: grid g2
::: trial
tag neutral: Neutral
t: ITACTIC
meta: Baksaas-Aasen et al. · Intensive Care Med 2021 · trauma
row: VHA-guided vs conventional-test-guided resuscitation: no difference in the primary outcome.
take: VHA works only inside a good algorithm.
:::

::: trial
tag benefit: Benefit
t: Gonzalez trauma trial
meta: Ann Surg 2016 · single centre
row: TEG-guided vs conventional massive transfusion: better survival with TEG guidance.
take: Small single-centre study; verify details.
:::
:::

## Advantages and limitations {#lim toc="Limits"}

::: grid g2
::: card green
#### Advantages

- Whole blood includes platelet-fibrin interaction, unlike PT/INR and aPTT.
- Shows initiation, propagation, strength and lysis.
- Rapid point-of-care results; early amplitudes within minutes.
- Separates fibrinogen from platelet deficit and detects hyperfibrinolysis.
- Can reduce transfusion in cardiac surgery pathways.
:::

::: card red
#### Limitations

- Low shear: misses vWF-dependent adhesion, vWD and qualitative platelet defects.
- Standard MA/MCF poorly reflects aspirin or P2Y12 effect.
- Not a thrombin generation assay.
- Varies with device, reagent, delay, temperature; needs QA and trained staff.
- High MA or MCF alone is not an indication for anticoagulation.
- Surgical bleeding stays surgical.
:::
:::

> [!warn] **Platelet function trap:** the 2023 European trauma guideline advises against routine point-of-care platelet function monitoring in trauma with suspected platelet dysfunction or prior antiplatelet exposure.

> [!warn] **Biggest trap:** a test without a time-critical, multidisciplinary protocol adds delay and inappropriate products.

## Bedside algorithm {#algo toc="Algorithm"}

In an actively bleeding patient run a VHA with platelet count, Clauss fibrinogen and PT/INR/aPTT, then:

| Finding | Action |
| --- | --- |
| Delayed initiation (R or CT long) | Check heparin, DOAC, warfarin, dilution, consumption; use the paired heparinase test. |
| Weak fibrin signal (functional fibrinogen or FIBTEM low) | Fibrinogen concentrate or cryoprecipitate per protocol. |
| Low global strength, fibrin preserved | Platelet deficit or dysfunction likely; check count and context. |
| Excess lysis (LY30 or ML high) | Treat hyperfibrinolysis; integrate TXA timing and cause. |
| Near-normal VHA, ongoing bleeding | Look for a mechanical source; consider drugs, vWD, platelet dysfunction, hypothermia, acidosis. |

> [!info] **Added:** published ROTEM algorithms commonly trigger fibrinogen replacement at about FIBTEM A5 ≤8–10 mm. Treat this as an example and use your local validated threshold.

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::

