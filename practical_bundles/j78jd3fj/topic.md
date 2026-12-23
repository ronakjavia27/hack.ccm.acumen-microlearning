<!-- hcm-bundle: pr-mon-act | uid: j78jd3fj | rev: 2 | dialect: 1 -->
---
title: "Activated clotting time (ACT)"
h1: "Activated clotting time (ACT)"
subtitle: "Bedside whole-blood clotting time after a contact activator — fast, linear at high heparin doses; used to titrate heparin during CPB, PCI and ECMO."
system: "Point-of-Care Lab & Metabolic Monitoring"
subtopic: "Activated clotting time (ACT)"
chips: ["A2", "Point-of-Care Lab & Metabolic Monitoring"]
footer: "Values are typical adult figures; device models, reagents and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 802
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Normal 80–140 s · CPB >400–480 · PCI 250–300 · ECMO 180–220 · protamine 1 mg/100 U
:::

::: card gl2
#### Must-quote

Hattersley 1966[^1] · ISTH 2023: anti-Xa preferred for ECMO UFH[^2]
:::

::: card gl3
#### Classic trap

ACT is prolonged by hypothermia, haemodilution, low platelets and aprotinin — not just heparin
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Fresh whole blood + activator (**celite** = diatomaceous earth, or **kaolin**, or glass) activates factor XII → intrinsic/common pathway → clot.
- Clot detected **mechanically** (magnet displacement in a rotating tube — Hemochron) or by a **plunger/flag** falling slower (Medtronic HMS) or **electrochemically** (i-STAT).
- Roughly **linear with heparin at high doses** (1–6 U/mL), unlike aPTT which becomes unmeasurable.
- It is a **whole-blood** test: anything that slows clotting lengthens it, not heparin alone (anaemia, hypofibrinogenaemia, thrombocytopenia, other factor deficiencies, hypothermia, haemodilution).[^3]

::: grid flow
::: card fs hd
Fresh whole blood into a tube or cartridge with activator
:::

::: card fs
Contact activation (factor XII) → intrinsic pathway → common pathway
:::

::: card fs
Thrombin → fibrin; heparin + antithrombin slows this step
:::

::: card fs go
Detector senses the clot → seconds = ACT
:::
:::

## 2 · Components {#components toc="2 Components"}

- Analyser (Hemochron Signature, i-STAT, Medtronic ACT Plus/HMS Plus) · activator tubes or cartridges · sample syringe (no heparin flush contamination) · QC solutions.
- **Heparin dose–response (HDR)** / Hepcon HMS: protamine titration to calculate individual heparin and protamine doses.

| Part | What it does |
| --- | --- |
| Activator (celite, kaolin, glass) | Starts contact activation so the clot forms quickly and reproducibly |
| Tube or cartridge | Holds a fixed blood volume with the reagent |
| Warmed test well | Runs the reaction at 37 °C |
| Clot detector | Magnet, plunger/flag or electrochemical sensor: decides when to stop the clock |
| Quality-control solutions | Show the instrument and cartridges read correctly |
| HDR / protamine titration | Individual heparin dose before bypass and protamine dose after it |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Cardiopulmonary bypass (before, during, after protamine)
- PCI, EP ablation, vascular surgery, TAVI, IABP/Impella checks
- ECMO (bedside), CRRT circuits
- Heparin resistance detection
:::

::: card
#### Unreliable / avoid relying on

- Low-dose heparin titration (ECMO): poor correlation with anti-Xa
- Hypothermia, haemodilution, thrombocytopenia/platelet dysfunction
- Aprotinin (celite ACT prolonged → use kaolin)
- Lupus anticoagulant, factor deficiencies
:::
:::

| Use | Why ACT suits it |
| --- | --- |
| Cardiopulmonary bypass | Very high heparin levels: aPTT is unmeasurable, ACT still responds, result in minutes |
| PCI, ablation, vascular surgery | A bolus must be checked before and during instrumentation |
| ECMO and CRRT circuits | Bedside trend only; correlation with anti-Xa is poor[^3] |
| Suspected heparin resistance | Shows the expected rise did not happen |
{: .fit}

| Do not rely on it | Why |
| --- | --- |
| Low-dose heparin | The signal is small against biological noise |
| Cold, diluted or thrombocytopenic patient | Long ACT without extra heparin effect[^3] |
| Aprotinin | It lengthens ACT, and these studies found it is itself anticoagulant,[^4][^5] so a long celite ACT is not simply artefact. This questions the usual "use kaolin" advice |
| Lupus anticoagulant, factor deficiency | Long baseline, so the target no longer means the same |
{: .fit}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Setting | Target ACT (s) |
| --- | --- |
| Baseline | 80–140 (≈100–120) |
| Cardiopulmonary bypass | **>400–480** (heparin ~300–400 U/kg) |
| PCI (UFH alone) | 250–300 (200–250 with GP IIb/IIIa) |
| ECMO (bedside) | 180–220 (low-intensity ~160–180) |
| After protamine | Return to within ~10% of baseline |
{: noclass}

Protamine: 1 mg per 100 U of heparin remaining (max ~50 mg slow IV). Heparin resistance: ACT not reaching target despite >500 U/kg → antithrombin deficiency (AT concentrate/FFP), high factor VIII/fibrinogen, platelets.
{: .small}

| Setting | Why, and what published sources add |
| --- | --- |
| Baseline | Gives this patient's starting point; needed to judge protamine reversal |
| CPB | Circuit surfaces activate clotting strongly, hence the highest target; above 480 s is called reasonable, as is a maximally activated test[^6] |
| PCI | The 2011 US guideline gives 250–300 s for HemoTec and **300–350 s for Hemochron** (no GP IIb/IIIa), and 200–250 s with it[^7] |
| ECMO | 180–220 s is one centre's protocol;[^3] anti-Xa is preferred[^2] |
| Protamine | Excess protamine impairs clotting: a ratio below 2.6 mg per 100 U heparin is called reasonable[^6] |
| Protamine rate | Give slowly: no more than 50 mg in any 10-minute period[^8] |
{: .fit}

**Heparin resistance**: an adequate heparin dose does not raise the ACT to target. The causes are several, not only antithrombin deficiency.[^9] Antithrombin concentrate is recommended for antithrombin-mediated resistance immediately before bypass.[^10]

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Cause to think of | What to do |
| --- | --- | --- |
| Unexpectedly long ACT | Sample from a heparin line, hypothermia, haemodilution, low platelets, low fibrinogen, factor deficiency | Draw a fresh sample away from the line → check anti-Xa and a clotting screen |
| Short ACT despite heparin | Heparin not given (line disconnection), antithrombin deficiency, sample error | Check the pump and line, repeat, measure antithrombin |
| ACT will not reach the CPB target | Heparin resistance: antithrombin deficiency, high factor VIII/fibrinogen, platelets | More heparin; antithrombin concentrate or FFP[^9] |
| Device QC fails | Cartridge, temperature or instrument fault | Do not use results |
| Two devices disagree | Different devices give different values[^6] | Do not mix devices for one patient |
| ACT and anti-Xa disagree on ECMO | Discordance is common[^11] | Act on anti-Xa and the clinical picture, not ACT alone |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

- No direct patient harm; wrong titration → **circuit thrombosis** (under-anticoagulation) or **bleeding** (over-anticoagulation); protamine reactions (hypotension, anaphylaxis, pulmonary hypertension) when reversing.

| Phase | Problem | Prevent → manage |
| --- | --- | --- |
| == Sampling |
| Any | Heparin contamination from a flushed line | Discard dead space or use a fresh site |
| Any | Blood loss, line contamination | Sample only when the result will change the dose |
| == Acting on the result |
| Too little heparin | Circuit or catheter thrombosis | Confirm with anti-Xa on ECMO |
| Too much heparin | Bleeding | Do not chase an ACT that another cause is distorting |
| == Reversal |
| Protamine | Hypotension, pulmonary hypertension, anaphylaxis (can be fatal); prior exposure, including protamine insulin, raises risk[^12] | Slow injection, resuscitation drugs ready → stop, support the circulation |
| After bypass | Recurrent bleeding with a rising ACT | Recheck: residual heparin or another cause |
{: noclass}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Global, non-specific; poor precision at low heparin levels; device variability.
- **ISTH 2023 ECMO anticoagulation guidance**: anti-Xa (0.3–0.5 IU/mL) suggested for monitoring UFH on ECMO; ACT for bedside/high-dose settings.[^2]
- Studies on ECMO show weak correlation of ACT with anti-Xa and heparin dose.

| Study | What was done | Finding |
| --- | --- | --- |
| Nguyen 2021[^3] | 37 adults on ECMO, 129 paired samples, one centre | ACT vs anti-Xa r = 0.33 (aPTT vs anti-Xa 0.72); ACT did not track heparin dose |
| Hohlfelder 2022[^13] | 48 adults on ECMO, retrospective | Heparin dose tracked anti-Xa and aPTT better than ACT |
| Al-Jazairi 2021[^14] | 20 vs 20 adults on ECMO, pilot | Strong dose correlation most often with anti-Xa, least with ACT |
| Sun 2023 review[^11] | 26 studies, 1684 patients, mostly retrospective | Anti-Xa and aPTT better than ACT; discordance between tests common |
{: noclass}

- **On bypass**: the STS/SCA/AmSECT guideline calls an ACT above 480 s reasonable, noting it is an approximation that depends on the instrument.[^6]

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Why ACT and not aPTT during cardiopulmonary bypass?
Bypass needs very high heparin levels. The aPTT becomes unmeasurable, while the ACT still changes roughly in line with heparin, needs only whole blood and answers at the bedside in minutes.
:::

::: ask A patient on ECMO has an ACT of 210 s but the anti-Xa is low. Which do you believe?
Anti-Xa is specific for the heparin effect; ACT rises with low platelets, low fibrinogen, haemodilution or cold.[^3] ISTH suggests anti-Xa for UFH on ECMO.[^2] Note that antithrombin deficiency, haemolysis and high bilirubin can lower or disturb anti-Xa.[^3]
:::

::: ask The ACT will not rise after a full heparin dose before bypass. What do you do?
Confirm the drug reached the patient, repeat the test, give more heparin, and treat antithrombin-mediated resistance with antithrombin concentrate (FFP if it is not available).[^9][^10]
:::

::: ask How is protamine dosed and why not give extra to be safe?
About 1 mg per 100 U of heparin remaining, ideally titrated. Protamine in excess prolongs ACT and impairs platelets, so keep below 2.6 mg per 100 U.[^6]
:::

::: ask What can protamine do to the circulation?
Hypotension, severe pulmonary vasoconstriction with right heart failure, and anaphylaxis. Give it slowly and stop if the pressure falls.[^12]
:::

::: ask Celite or kaolin with aprotinin?
Aprotinin lengthens the celite ACT much more than the kaolin ACT. Kaolin is the usual teaching, but a randomised study argued the celite prolongation is real anticoagulation,[^4] and an in-vitro study agreed that aprotinin is anticoagulant.[^5]
:::

## References {#refs toc="Refs"}

::: refs
Hattersley PG. Activated coagulation time of whole blood. JAMA 1966;196:436-40. PMID 5952227. [PubMed](https://pubmed.ncbi.nlm.nih.gov/5952227/)
Helms J et al. Anticoagulation in adults on ECMO: ISTH SSC guidance. J Thromb Haemost 2023;21:373-96. PMID 36700496. [doi:10.1016/j.jtha.2022.11.014](https://doi.org/10.1016/j.jtha.2022.11.014)
Nguyen TP et al. Monitoring unfractionated heparin in adults on ECMO: ACT, APTT or anti-Xa? Crit Care Res Pract 2021;2021:5579936. PMID 34055407. [doi:10.1155/2021/5579936](https://doi.org/10.1155/2021/5579936)
Dietrich W et al. Aprotinin, heparin requirement and celite vs kaolin ACT. Anesthesiology 1995;83:679-89. PMID 7574046. [doi:10.1097/00000542-199510000-00006](https://doi.org/10.1097/00000542-199510000-00006)
Despotis GJ et al. Aprotinin prolongs whole blood clotting time in vitro. Anesth Analg 1996;82:1126-31. PMID 8638779. [doi:10.1097/00000539-199606000-00005](https://doi.org/10.1097/00000539-199606000-00005)
Shore-Lesserson L et al. STS/SCA/AmSECT guideline: anticoagulation during cardiopulmonary bypass. Ann Thorac Surg 2018;105:650-62. PMID 29362176. [doi:10.1016/j.athoracsur.2017.09.061](https://doi.org/10.1016/j.athoracsur.2017.09.061)
Kim MH et al. Unfractionated heparin in the catheterisation laboratory (quotes the 2011 ACCF/AHA/SCAI PCI targets). ASEAN Heart J 2014;22:7. PMID 26316665. [doi:10.7603/s40602-014-0007-z](https://doi.org/10.7603/s40602-014-0007-z)
Protamine sulfate injection: product monograph (Health Canada). [link](https://pdf.hres.ca/dpd_pm/00083834.PDF)
Finley A, Greenberg C. Heparin sensitivity and resistance during cardiopulmonary bypass. Anesth Analg 2013;116:1210-22. PMID 23408671. [doi:10.1213/ANE.0b013e31827e4e62](https://doi.org/10.1213/ANE.0b013e31827e4e62)
Tibi P et al. STS/SCA/AmSECT/SABM update: patient blood management. Ann Thorac Surg 2021;112:981-1004. PMID 34217505. [doi:10.1016/j.athoracsur.2021.03.033](https://doi.org/10.1016/j.athoracsur.2021.03.033)
Sun J et al. Anticoagulation monitoring strategies in adult ECMO: systematic review. Heart Lung 2023;61:72-83. PMID 37167901. [doi:10.1016/j.hrtlng.2023.05.003](https://doi.org/10.1016/j.hrtlng.2023.05.003)
Protamine sulfate injection: prescribing information, warnings. [link](https://drugs.com/pro/protamine-sulfate-injection.html)
Hohlfelder B et al. ACT correlates weakly with heparin dose in adult ECMO. Am J Ther 2022;29:e385-93. PMID 31833874. [doi:10.1097/MJT.0000000000001113](https://doi.org/10.1097/MJT.0000000000001113)
Al-Jazairi A et al. Heparin dosing protocol in adult ECMO. Ann Pharmacother 2021;55:592-604. PMID 32959678. [doi:10.1177/1060028020960409](https://doi.org/10.1177/1060028020960409)
:::
