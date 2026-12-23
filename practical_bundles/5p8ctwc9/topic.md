<!-- hcm-bundle: pr-haemo-pocus | uid: 5p8ctwc9 | rev: 1 | dialect: 1 -->
---
title: "POCUS probes — phased array, curvilinear, linear"
h1: "POCUS probes — phased array, curvilinear, linear"
subtitle: "Piezoelectric transducers convert electricity ↔ sound; frequency trades penetration against resolution — choose the probe for the depth of the target."
system: "Tissue Oxygenation & Ultrasound"
subtopic: "POCUS probes — phased array, curvilinear, linear"
chips: ["C2", "Tissue Oxygenation & Ultrasound"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1302
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Phased 1–5 · curvilinear 2–5 · linear 5–15 MHz · 1540 m/s · LVOT VTI 18–22 cm · PLR rise ≥10% · IVC cut-off 2.1 cm and 50% collapse
:::

::: card gl2
#### Must-quote

Echocardiography is the first-line imaging to identify the type of shock.[^1]
:::

::: card gl3
#### Classic trap

"Linear for lung" is half an answer: pleural line = linear; B-lines, effusion and consolidation = curvilinear or phased.
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Piezoelectric effect**: crystals vibrate when voltage applied (transmit) and generate voltage when hit by echoes (receive) — **pulse-echo**: depth = (speed × time)/2; speed in soft tissue **1540 m/s**.
- **λ = c/f** → higher frequency = shorter wavelength = **better resolution, less penetration** (attenuation ↑ with frequency).
- Resolution: axial (½ spatial pulse length — better with high f), lateral (beam width — best at focal zone).
- Modes: **B** (2D), **M** (motion vs time — TAPSE, lung sliding "seashore/barcode"), **Doppler**: colour, pulsed-wave (site-specific, aliasing above Nyquist limit), continuous-wave (high velocities, no depth info), tissue Doppler.
- Impedance mismatch → strong reflection: air (lung, bowel) and bone → artefacts used diagnostically (A-lines, B-lines).

## 2 · Components & probe comparison {#components-probe-comparison toc="2 Components"}

| Feature | Phased array | Curvilinear (convex) | Linear |
| --- | --- | --- | --- |
| Frequency | **1–5 MHz** | **2–5 MHz** | **5–15 MHz** |
| Footprint | Small, flat (fits rib spaces) | Large, curved | Flat, rectangular |
| Image shape | Sector — narrow near field, fans out (electronic beam steering) | Wide sector, wide near field | Rectangular |
| Depth | Deep (up to ~25–30 cm) | Deep (up to ~25–30 cm) | Shallow (≤6–8 cm) |
| Resolution | Lower | Lower, better near field than phased | **Highest** |
| Main ICU uses | **Echo** (FoCUS, VTI, TAPSE), lung B-lines, TCD, abdomen in thin | **FAST/eFAST**, IVC, VExUS, ascites/paracentesis, pleural effusion, bladder, lung (consolidation) | **Vascular access** (CVC, arterial, PICC), **DVT** compression, **pleural sliding/pneumothorax**, airway (CTM, trachea), **ONSD**, nerve blocks, soft tissue/abscess |
| Doppler | PW, CW, TDI (cardiac) | PW/colour | PW/colour |
{: noclass}

Machine controls: power, presets, **depth, gain, TGC**, focus, frequency (harmonics), freeze/measure, Doppler scale/baseline, M-mode, calipers, storage. Orientation: probe marker = screen marker (left of screen in general/abdominal convention; **cardiac convention marker on the right**). Other probes: microconvex, TEE (multiplane).
{: .small}

::: figure probes alt="Probe footprints and image shapes: phased sector, wide curved sector, shallow rectangle"
Footprint and image shape: the curve of the face sets the field of view.
<svg viewBox="0 0 420 215">
<path d="M58,30 L18,140 Q70,165 122,140 L82,30 Z" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="2"/>
<rect x="56" y="14" width="28" height="16" rx="3" fill="var(--muted)"/>
<path d="M178,26 Q210,42 242,26 L276,128 Q210,172 144,128 Z" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="2"/>
<path d="M178,26 L178,14 L242,14 L242,26 Q210,42 178,26 Z" fill="var(--muted)"/>
<rect x="314" y="30" width="92" height="66" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="2"/>
<rect x="314" y="14" width="92" height="16" rx="3" fill="var(--muted)"/>
<text x="70" y="180" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">Phased</text>
<text x="70" y="200" text-anchor="middle" font-size="13" fill="var(--muted)">deep, rib windows</text>
<text x="210" y="180" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">Curvilinear</text>
<text x="210" y="200" text-anchor="middle" font-size="13" fill="var(--muted)">deep, wide</text>
<text x="360" y="180" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">Linear</text>
<text x="360" y="200" text-anchor="middle" font-size="13" fill="var(--muted)">shallow, fine</text>
</svg>
:::

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications (ICU)

- **Shock typing** (RUSH: pump–tank–pipes) — ESICM 2025: echo first-line for shock type
- Fluid responsiveness (VTI with PLR/mini-challenge), venous congestion (**VExUS**)
- Dyspnoea/hypoxaemia: BLUE protocol, pneumothorax, effusion, consolidation, B-lines
- Trauma (eFAST), cardiac arrest (pauses <10 s; tamponade, RV dilatation)
- Procedural guidance: CVC, arterial, thoracocentesis, paracentesis, PDT, FONA marking
- DVT, ONSD, gastric volume, diaphragm (weaning)
:::

::: card
#### Contraindications

- None absolute for surface POCUS
- Relative: open wounds/burns at site (use sterile cover), patient refusal; TEE: oesophageal pathology, unprotected airway
- **Never delay CPR or definitive care** for imaging
:::
:::

**Why**: surface scanning has no radiation; TEE limits exist because the probe can injure.[^2]

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Measurement | Normal / cut-off |
| --- | --- |
| LVEF (visual) | ≥50–55% normal; <30% severe |
| **LVOT VTI** | 18–22 cm; <14 cm low SV; ↑ ≥10% after PLR = responsive |
| TAPSE / RV S' | ≥17 mm / ≥9.5 cm/s |
| RV:LV basal diameter | <0.6 normal; >1 severe dilatation (PE, ARDS cor pulmonale) |
| E/e' (average) | >14 → raised LV filling pressure |
| IVC (ASE) | ≤2.1 cm + >50% collapse → RAP ~3 · >2.1 cm + <50% → RAP ~15 |
| **VExUS** | 0: IVC <2 cm · 1: IVC ≥2 cm, mild/normal patterns · 2: one severe pattern · 3: ≥2 severe (hepatic S-reversal, portal pulsatility ≥50%, intrarenal monophasic) |
| Lung | A-lines + sliding = normal · ≥3 B-lines/space = interstitial syndrome · lung point = pneumothorax (specific) |
| ONSD (3 mm behind globe) | >~5–5.8 mm suggests raised ICP |
| DVT | Non-compressible vein (2-point: CFV + popliteal) |
{: noclass}

**Cut-offs with their evidence**

- **Passive leg raise**: a rise in cardiac output of about 10% predicted fluid responsiveness (sensitivity 0.85, specificity 0.91, 21 studies).[^3]
- **Mini-fluid challenge**: ΔVTI ≥10% after 100 mL, sensitivity 95%, specificity 78% (39 patients).[^4]
- **ONSD**: cut-offs of 5.6 to 6.3 mm were more specific than 4.9 to 5.5 mm (0.93 vs 0.78);[^5] >5.0 mm against CT: sensitivity 99%, specificity 73%.[^6]
- **VExUS** grade 3 (IVC ≥2 cm plus two severe patterns) after cardiac surgery: specificity 96% but sensitivity only 27%.[^7]
- ASE revised right-heart[^8] and diastolic[^9] guidance in 2025: check current TAPSE, S′, IVC and E/e′ cut-offs.

## 5 · Troubleshooting & artefacts {#troubleshooting-artefacts toc="5 Troubleshooting"}

| Problem | Cause | Fix |
| --- | --- | --- |
| Can't see deep structure | Frequency too high or depth too shallow | ↓ frequency / switch to phased or curvilinear, ↑ depth, harmonic imaging |
| Image too dark/bright | Gain or TGC | Adjust gain/TGC (not too high — fills in vessels/effusions) |
| Poor cardiac windows | Ventilated, obese, dressings | Subcostal view, left lateral position, end-expiration hold; TEE |
| Aliasing on PW Doppler | Velocity above the Nyquist limit | ↑ scale, move baseline, ↓ depth, use CW |
| Needle not visible | Beam not along the needle, steep angle | In-plane approach, align beam, shallower angle, hydrolocation, echogenic needle |
| Vessel collapses on pressure | Vein, or too much pressure | Use colour/PW to differentiate artery |
| Misleading venous Doppler | TR alters hepatic flow; athletes may have a pulsatile portal vein[^7] | Read the patterns together |
{: .fit}

Artefacts: reverberation (A-lines), comet tail/B-lines, mirror image (above diaphragm), acoustic shadowing (bone, stones), posterior enhancement (fluid), side-lobe, anisotropy (tendons/nerves). Anchoring bias — integrate with clinical picture.
{: .small}

## 6 · Complications {#complications toc="6 Complications"}

| Risk | Prevent → manage |
| --- | --- |
| == Infection |
| Cross-infection (probe/gel) | Low-level disinfection for intact skin, **sterile sheath + sterile gel** for procedures; high-level disinfection for TEE/endocavitary (Spaulding semicritical) |
| Gel outbreaks: *Burkholderia* from sachets meant for inside probe covers[^10] and from bottles[^11] | Single-use sterile gel; a cluster → suspect the gel, withdraw, report |
| == Interpretation |
| Misinterpretation/false reassurance, delays | State what was and was not seen → repeat, escalate to formal imaging |
| == Physical |
| Thermal/mechanical bioeffects negligible at diagnostic settings (ALARA; MI/TI) | Shortest scan that answers the question |
| TEE: oesophageal injury (also oropharynx and stomach)[^2] | Screen for contraindications, never force the probe → stop, investigate |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Operator-dependent; intermittent; patient habitus/ventilation/dressings; limited quantitative accuracy for novices; need for structured training and image archiving.

| Evidence | Finding → take-home |
| --- | --- |
| **ESICM 2025** | Echocardiography first-line to determine shock type;[^1] serial echo even when CO monitored |
| **SCCM 2024** focused update | Suggests ultrasound to guide septic shock, cardiogenic shock, acute dyspnoea/respiratory failure and volume management; data insufficient in cardiac arrest[^12] |
| **SHoC-ED (2018)**, RCT in hypotensive ED patients | No survival benefit from a scanning protocol: a better diagnosis is not automatically a better outcome[^13] |
| **SSC 2026 (paediatric)** | Conditional suggestion for POCUS to guide resuscitation[^14] |
| **Cochrane (Brass 2015)** | USG-guided IJ ↓ complications and failures;[^15] subclavian: fewer arterial punctures and haematomas, not fewer total complications[^16] |
| **Radial artery**, 7 trials, 546 patients | USG radial ↑ first-pass success (RR 1.55), ↓ haematoma; trials at high risk of bias[^17] |
| **Lichtenstein BLUE protocol (Chest 2008)** | ~90% diagnostic accuracy for acute respiratory failure (90.5% of 260, uncertain and rare diagnoses left out)[^18] |
| **Bernardi (JAMA 2008)** | 2-point compression ≈ whole-leg for DVT, as **serial** scans plus D-dimer in symptomatic **outpatients**[^19] |
| **VExUS (Beaubien-Souligny 2020)** | Grade 3 congestion predicts AKI after cardiac surgery[^7] |
{: .fit}

**Outside cardiac surgery VExUS is unsettled**: VExUS ≥2 and AKI, OR 2.63 in one meta-analysis,[^20] 1.45 (not significant) in a larger one.[^21]

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - "Which probe for lung?" → depends on question: **linear** for pleural line/pneumothorax, **curvilinear/phased** for B-lines, effusion, consolidation.
> - "Why phased array for heart?" → small footprint fits between ribs; electronic steering creates a sector from a small window; low frequency penetrates.
> - "Why is linear best for line insertion?" → highest resolution of superficial structures, accurate needle tracking.

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask How would you use ultrasound in undifferentiated shock?
RUSH: pump (function, tamponade), tank (IVC, lungs, free fluid), pipes (aorta, leg veins). Echo is first-line to type the shock;[^1] an ED trial showed no survival gain from scanning.[^13]
:::

::: ask How do you diagnose a pneumothorax?
Linear probe at the highest point of the chest: no sliding and no B-lines raise suspicion; a lung point confirms. In BLUE that profile was 81% sensitive and 100% specific, from only 9 cases.[^18]
:::

::: ask What is VExUS and how much do you trust it?
A congestion grade from IVC size and hepatic, portal and intrarenal Doppler. Built after cardiac surgery, where it predicts AKI;[^7] in general ICU the evidence conflicts,[^21] so it supports a fluid decision and does not make it.
:::

::: ask Is a two-point compression scan enough to exclude DVT in ICU?
The trial supporting it repeated the scan and added D-dimer, in symptomatic outpatients.[^19] A single ICU scan is weaker: repeat if suspicion persists, and look further for calf, iliac or upper-limb and line-related thrombosis.
:::

::: ask Why read a passive leg raise with VTI, not blood pressure?
The question is whether output rises; pulse pressure change was far less sensitive (0.56).[^3]
:::

::: ask What infection precautions do you take for an ultrasound-guided line?
Sterile full-length cover, single-use sterile gel inside and outside as the kit allows, probe disinfection before and after. Contaminated gel meant for use inside the cover has caused bacteraemia.[^10]
:::

## References {#refs toc="Refs"}

::: refs
Monnet X et al. ESICM guidelines on circulatory shock and hemodynamic monitoring 2025. Intensive Care Med 2025;51:1971-2012. PMID 41236566. [doi:10.1007/s00134-025-08137-z](https://doi.org/10.1007/s00134-025-08137-z)
Hilberath JN et al. Safety of transesophageal echocardiography. J Am Soc Echocardiogr 2010;23:1115-27. PMID 20864313. [doi:10.1016/j.echo.2010.08.013](https://doi.org/10.1016/j.echo.2010.08.013)
Monnet X, Marik P, Teboul JL. Passive leg raising for predicting fluid responsiveness: meta-analysis. Intensive Care Med 2016;42:1935-47. PMID 26825952. [doi:10.1007/s00134-015-4134-1](https://doi.org/10.1007/s00134-015-4134-1)
Muller L et al. The mini-fluid challenge study. Anesthesiology 2011;115:541-7. PMID 21792056. [doi:10.1097/ALN.0b013e318229a500](https://doi.org/10.1097/ALN.0b013e318229a500)
Berhanu D et al. Optic nerve sheath ultrasonography in increased intracranial pressure: meta-analysis. J Neurol Sci 2023;454:120853. PMID 37925899. [doi:10.1016/j.jns.2023.120853](https://doi.org/10.1016/j.jns.2023.120853)
Kim SE et al. Ultrasonographic optic nerve sheath diameter and increased intracranial pressure in adults: meta-analysis. Acta Radiol 2019;60:221-9. PMID 29768927. [doi:10.1177/0284185118776501](https://doi.org/10.1177/0284185118776501)
Beaubien-Souligny W et al. Quantifying systemic congestion with point-of-care ultrasound: the VExUS grading system. Ultrasound J 2020;12:16. PMID 32270297. [doi:10.1186/s13089-020-00163-w](https://doi.org/10.1186/s13089-020-00163-w)
Mukherjee M et al. ASE guidelines for the echocardiographic assessment of the right heart in adults. J Am Soc Echocardiogr 2025;38:141-86. PMID 40044341. [doi:10.1016/j.echo.2025.01.006](https://doi.org/10.1016/j.echo.2025.01.006)
Nagueh SF et al. ASE recommendations for the evaluation of LV diastolic function: an update. J Am Soc Echocardiogr 2025;38:537-69. PMID 40617625. [doi:10.1016/j.echo.2025.03.011](https://doi.org/10.1016/j.echo.2025.03.011)
Shaban RZ et al. Burkholderia cenocepacia outbreak from contaminated gel used under ultrasound guidance. Am J Infect Control 2017;45:954-8. PMID 28757084. [doi:10.1016/j.ajic.2017.06.025](https://doi.org/10.1016/j.ajic.2017.06.025)
Vithiya G, Mangayarkarasi V. Burkholderia cepacia bacteraemia from contaminated ultrasound gel. Indian J Med Microbiol 2026;59:101033. PMID 41319866. [doi:10.1016/j.ijmmb.2025.101033](https://doi.org/10.1016/j.ijmmb.2025.101033)
Díaz-Gómez JL et al. SCCM guidelines on adult critical care ultrasonography: focused update 2024. Crit Care Med 2025;53:e447-58. PMID 39982182. [doi:10.1097/CCM.0000000000006530](https://doi.org/10.1097/CCM.0000000000006530)
Atkinson PR et al. Point-of-care ultrasonography in undifferentiated hypotension (SHoC-ED). Ann Emerg Med 2018;72:478-89. PMID 29866583. [doi:10.1016/j.annemergmed.2018.04.002](https://doi.org/10.1016/j.annemergmed.2018.04.002)
Weiss SL et al. Surviving Sepsis Campaign guidelines for sepsis and septic shock in children 2026. Pediatr Crit Care Med 2026;27:379-434. PMID 41869844. [doi:10.1097/PCC.0000000000003927](https://doi.org/10.1097/PCC.0000000000003927)
Brass P et al. Ultrasound guidance versus landmarks for internal jugular vein catheterization. Cochrane Database Syst Rev 2015;1:CD006962. PMID 25575244. [doi:10.1002/14651858.CD006962.pub2](https://doi.org/10.1002/14651858.CD006962.pub2)
Brass P et al. Ultrasound guidance versus landmarks for subclavian or femoral vein catheterization. Cochrane Database Syst Rev 2015;1:CD011447. PMID 25575245. [doi:10.1002/14651858.CD011447](https://doi.org/10.1002/14651858.CD011447)
Gu WJ et al. Ultrasound-guided radial artery catheterization: meta-analysis. Crit Care 2014;18:R93. PMID 24887241. [doi:10.1186/cc13862](https://doi.org/10.1186/cc13862)
Lichtenstein DA, Mezière GA. Lung ultrasound in acute respiratory failure: the BLUE protocol. Chest 2008;134:117-25. PMID 18403664. [doi:10.1378/chest.07-2800](https://doi.org/10.1378/chest.07-2800)
Bernardi E et al. Serial 2-point ultrasonography plus D-dimer vs whole-leg ultrasonography for suspected DVT. JAMA 2008;300:1653-9. PMID 18840838. [doi:10.1001/jama.300.14.1653](https://doi.org/10.1001/jama.300.14.1653)
Melo RH et al. VExUS score and acute kidney injury in critically ill patients: meta-analysis. Ultrasound J 2025;17:16. PMID 40029471. [doi:10.1186/s13089-025-00413-9](https://doi.org/10.1186/s13089-025-00413-9)
Klompmaker P et al. Diagnostic and prognostic value of VExUS: meta-analysis. Crit Care Med 2026;54:2419-29. PMID 42262338. [doi:10.1097/CCM.0000000000007219](https://doi.org/10.1097/CCM.0000000000007219)
:::
