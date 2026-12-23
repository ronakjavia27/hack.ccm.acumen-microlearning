<!-- hcm-bundle: pr-mon-abg | uid: sdt6vxra | rev: 2 | dialect: 1 -->
---
title: "Blood gas analyser (with co-oximetry, electrolytes, metabolites)"
h1: "Blood gas analyser (with co-oximetry, electrolytes, metabolites)"
subtitle: "Electrochemical sensors measure pH, PCO₂, PO₂ and electrolytes in whole blood at 37 °C; spectrophotometry measures haemoglobin species; the rest is calculated."
system: "Point-of-Care Lab & Metabolic Monitoring"
subtopic: "Blood gas analyser (with co-oximetry, electrolytes, metabolites)"
chips: ["A3", "Point-of-Care Lab & Metabolic Monitoring"]
footer: "Values are typical adult figures; device models, reagents and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 803
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

pH 7.35–7.45 · PaCO₂ 35–45 · HCO₃⁻ 22–26 · BE ±2 · lactate <2 · AG 8–12 · analyse <15–30 min
:::

::: card gl2
#### Must-quote

Clark (PO₂)[^1] · Severinghaus (PCO₂)[^2] · glass pH electrode · Henderson–Hasselbalch
:::

::: card gl3
#### Classic trap

Air bubble → PO₂ drifts towards ~150, PCO₂ falls. Excess liquid heparin → PCO₂ and HCO₃⁻ fall
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

| Parameter | Sensor | Principle |
| --- | --- | --- |
| **pH** | Glass electrode + reference (Ag/AgCl or calomel) | H⁺-sensitive glass generates potential (Nernst equation: ~61.5 mV per pH unit at 37 °C) — potentiometric |
| **PCO₂** | **Severinghaus** electrode | CO₂ diffuses through a membrane into bicarbonate solution → changes pH measured by glass electrode (log relationship) |
| **PO₂** | **Clark** polarographic electrode | Platinum cathode at −0.6 V reduces O₂; current ∝ PO₂ (amperometric) |
| Na⁺, K⁺, Ca²⁺, Cl⁻ | Ion-selective electrodes (direct ISE) | Selective membranes (e.g., valinomycin for K⁺) |
| Glucose, lactate | Enzymatic amperometric | Oxidase → H₂O₂ measured |
| Hb species | **Co-oximetry** | Multi-wavelength spectrophotometry: HbO₂, HHb, COHb, MetHb → measured SaO₂, total Hb |
| Calculated | Software | HCO₃⁻ (Henderson–Hasselbalch), base excess, calculated SaO₂, anion gap, P/F, A–a gradient |
{: noclass}

**Measured or calculated?** pH, PCO₂ and PO₂ come from electrodes; HCO₃⁻ and base excess are worked out from them. A calculated value inherits every error in the measured ones.

::: grid flow
::: card fs hd
Heparinised whole blood enters the cartridge at 37 °C
:::

::: card fs
Electrodes: pH, PCO₂, PO₂, ions, glucose, lactate
:::

::: card fs
Light absorption at many wavelengths: haemoglobin species
:::

::: card fs go
Software calculates HCO₃⁻, base excess, gaps and ratios
:::
:::

## 2 · Components {#components toc="2 Components"}

- Analyser with measuring cartridge/electrode module at 37 °C, calibration gases/solutions (2-point calibration), QC material, printer/LIS link.
- **Sample syringe**: pre-filled **dry balanced (electrolyte-balanced) lithium heparin**, cap to exclude air; arterial line sampling with dead-space discard (≥2–3× dead space).

| Part | What it does |
| --- | --- |
| Dry balanced heparin syringe | Stops clotting without diluting the sample or binding much calcium[^3] |
| Cap | Keeps room air out |
| Heated measuring chamber | Holds the sample at 37 °C, so results refer to that temperature[^3] |
| Calibration solutions and gases | Set the zero and slope of each sensor |
| Quality-control material | Shows drift before it reaches a patient |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Oxygenation/ventilation assessment, acid–base disorders, shock (lactate), electrolyte emergencies (K⁺, Ca²⁺, Na⁺)
- CO/cyanide/methaemoglobin poisoning (co-oximetry)
- Ventilator titration, ECMO (pre/post-oxygenator gases), DKA monitoring
- ScvO₂, Pv–aCO₂ gap (venous + arterial pair)
:::

::: card
#### Contraindications (arterial puncture)

- Abnormal modified Allen test/poor collateral (radial), AV fistula limb, local infection
- Coagulopathy (relative, use compressible site)
- Venous gas acceptable for pH, HCO₃⁻, lactate, electrolytes (not PO₂)
:::
:::

**Why each matters**: a gas answers within minutes and changes what you do next: ventilator settings, potassium, calcium, fluids or an antidote. Arterial puncture is avoided where a clot or spasm would cost a hand (poor collateral, fistula) or where bleeding cannot be pressed.

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| Parameter | Normal | Parameter | Normal |
| --- | --- | --- | --- |
| pH | 7.35–7.45 | Lactate | <2 mmol/L |
| PaCO₂ | 35–45 mmHg | COHb | <2% (smokers <10%) |
| PaO₂ | 80–100 mmHg (falls with age) | MetHb | <1.5% |
| HCO₃⁻ | 22–26 mmol/L | iCa²⁺ | 1.1–1.3 mmol/L |
| Base excess | −2 to +2 | Anion gap (Na − Cl − HCO₃) | 8–12 (correct +2.5 per 10 g/L albumin fall) |
{: noclass}

#### Acid–base in 5 steps

::: grid flow
::: card fs
\1. pH: acidaemia (<7.35) or alkalaemia (>7.45)?
:::

::: card fs
\2. Primary process: PaCO₂ (respiratory) or HCO₃⁻ (metabolic) moving in the direction of the pH change?
:::

::: card fs
\3. Compensation: metabolic acidosis → **Winter's** expected PaCO₂ = 1.5 × HCO₃⁻ + 8 (±2)[^4] · metabolic alkalosis → PaCO₂ ≈ 0.7 × HCO₃⁻ + 21
:::

::: card fs
\4. Anion gap (albumin-corrected):[^5] high → MUDPILES / lactate / ketones / toxic alcohols (osmolar gap)
:::

::: card fs go
\5. Delta ratio (ΔAG/ΔHCO₃⁻): <1 → coexisting normal-AG acidosis · 1–2 → pure HAGMA · >2 → coexisting metabolic alkalosis
:::
:::

Measured at 37 °C. In hypothermia: **alpha-stat** (uncorrected values, preserves autoregulation — adults) vs **pH-stat** (temperature-corrected, adds CO₂ — paediatric cardiac surgery).
{: .small}

| Setting or value | Why |
| --- | --- |
| Albumin correction of the anion gap | Albumin is the main unmeasured anion: each 10 g/L fall hides about 2.5 mmol/L of gap[^5] |
| Wait after a ventilator change | At least 30 min for a new steady state[^3] |
| Analyse within 15 min if PO₂ or SO₂ matters, otherwise 30 min | Blood cells keep using oxygen in the syringe[^3] |
| Record FiO₂ and temperature | PO₂ means nothing without FiO₂; a cold patient's true PO₂ and PCO₂ are lower and pH higher than reported[^3] |
{: noclass}

**Alpha-stat or pH-stat**: in a randomised trial in infants having deep hypothermic bypass, neither was consistently linked to better or worse early neurodevelopment.[^6] Piglet work favoured pH-stat.[^7]

## 5 · Troubleshooting — pre-analytical errors {#troubleshooting-pre-analytical-errors toc="5 Troubleshooting"}

| Error | Effect | Prevent |
| --- | --- | --- |
| **Air bubble** | PO₂ → ~150 mmHg (falsely ↑ if low, ↓ if very high), PCO₂ ↓, pH ↑ | Expel air immediately, cap |
| **Delay** at room temp | Cell metabolism: PO₂ ↓, PCO₂ ↑, pH ↓, lactate ↑, glucose ↓ (leukocyte larceny with very high WBC) | Analyse <15–30 min (ice only for glass syringes) |
| **Excess liquid heparin**/saline dilution | PCO₂ ↓, HCO₃⁻ ↓, iCa ↓ (heparin binds Ca), electrolytes diluted | Pre-heparinised dry syringes; discard dead space |
| Haemolysis | K⁺ ↑ | Gentle sampling, no shaking |
| Venous sample | Low PO₂, SaO₂ mismatch with SpO₂ | Pulsatile flash, check line |
| Calculated vs measured SaO₂ | Calculated SaO₂ falsely normal in CO poisoning/MetHb | Use co-oximetry |
{: noclass}

**Direct vs indirect ISE**: blood gas (direct, whole blood) Na⁺ is unaffected by lipids/protein; lab (indirect, diluted) shows **pseudohyponatraemia** in hyperlipidaemia/hyperproteinaemia, and differences in hypoalbuminaemia.
{: .small}

| What you see | Think of | What to do |
| --- | --- | --- |
| Result does not fit the patient | Air, delay, venous sample, wrong patient | Repeat with a fresh sample before treating |
| PO₂ or SaO₂ odd after a dye or antidote | Methylene blue or hydroxocobalamin disturbing co-oximetry[^3] | Tell the laboratory; do not rely on the saturation |
| SpO₂ normal, patient poisoned | CO or methaemoglobin | Co-oximetry, not calculated SaO₂ |
| Sodium differs from the laboratory's | Indirect method with low or high plasma protein | Trust the direct (blood gas) value |
| QC or calibration fails | Sensor or cartridge fault | Take the channel out of use |
{: noclass}

In one tertiary hospital, direct and indirect sodium were predicted to differ by 4 mmol/L or more in **1 in 4 ICU samples**, almost always with low protein, the indirect value reading higher.[^8]

## 6 · Complications (sampling) {#complications-sampling toc="6 Complications (samplin"}

| Phase · problem | Prevent → manage |
| --- | --- |
| == Arterial puncture or line insertion |
| Haematoma, pseudoaneurysm | Single careful pass, ultrasound if difficult → press, image if pulsatile |
| Arterial spasm/thrombosis, ischaemia | Check collateral flow, small cannula → remove, escalate if the hand is pale |
| Nerve injury | Know the anatomy (median nerve beside brachial artery) → stop if paraesthesia |
| == In use |
| Iatrogenic anaemia from repeated sampling[^3] | Sample only when it changes care; small volumes, closed sampling system |
| Infection/contamination of arterial lines | Asepsis at the sampling port → remove the line if infected |
| == The sampler |
| Needlestick injury | Safety syringe, no recapping by hand → report and follow exposure policy |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Snapshot; calculated values (HCO₃⁻, BE, SaO₂) carry assumptions; point-of-care glucose/lactate can differ from lab; regular QC needed.
- Venous vs arterial agreement: pH (~0.03 lower), HCO₃⁻ similar, lactate similar; PCO₂ variable — venous gas acceptable for screening in many settings (meta-analyses, Byrne 2014).[^9][^10]
- Lactate-guided resuscitation (Jansen, AJRCCM 2010)[^11] and CRT vs lactate (ANDROMEDA-SHOCK 2019)[^12] — SSC 2026 suggests serial lactate.[^13]

| Study | Finding |
| --- | --- |
| Byrne 2014, meta-analysis[^9] | Venous pH 0.03 lower; venous−arterial PCO₂ agreement too wide to swap; PO₂ not comparable |
| Bloom 2014, meta-analysis[^10] | Average gaps small (HCO₃⁻ 1.0 mmol/L, lactate 0.25 mmol/L) but limits of agreement wide (HCO₃⁻ −7.1 to 10; lactate −2.0 to 2.3); a normal venous lactate or PCO₂ is a useful screen |
| Jansen 2010, 348 ICU patients with high lactate[^11] | Lactate-guided care: hospital mortality 33.9% vs 43.5% (p = 0.067; adjusted HR 0.61) |
| ANDROMEDA-SHOCK 2019, 424 patients with septic shock[^12] | CRT-guided vs lactate-guided: 28-day mortality 34.9% vs 43.4% (p = 0.06) |
| ANDROMEDA-SHOCK-2 2025, 1467 analysed[^14] | Personalised CRT protocol vs usual care (not vs lactate): better hierarchical composite (win ratio 1.16), mainly shorter organ support |
{: noclass}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Which values does a blood gas analyser measure and which does it calculate?
Measured: pH, PCO₂, PO₂, electrolytes, glucose, lactate and, with a co-oximeter, the haemoglobin species. Calculated: HCO₃⁻, base excess, anion gap, ratios, and SaO₂ when there is no co-oximeter.
:::

::: ask Name the electrodes and how they work.
Glass pH electrode: a voltage across H⁺-sensitive glass. Severinghaus[^2]: CO₂ crosses a membrane and changes the pH of a bicarbonate solution. Clark[^1]: oxygen is reduced at a platinum cathode and the current is proportional to PO₂.
:::

::: ask What does an air bubble do, and what does delay do?
Air pulls PO₂ towards about 150 mmHg and lowers PCO₂, raising pH. Delay lets cells use oxygen and make CO₂: PO₂ and pH fall, PCO₂ and lactate rise.[^3]
:::

::: ask A patient has albumin 20 g/L and a measured anion gap of 10. Interpret.
Albumin is 20 g/L below a usual 40 g/L, so add about 5: the corrected gap is about 15, which is raised.[^5]
:::

::: ask Can a venous gas replace an arterial one?
For pH, yes. HCO₃⁻ agrees on average, but individual values can differ widely. Not for PO₂, and PCO₂ only as a screen: a normal venous value is reassuring, a raised one needs an arterial sample.[^9][^10]
:::

::: ask Direct or indirect ion-selective electrode: why does it matter?
Indirect methods dilute plasma first and assume a normal water fraction. Abnormal protein or lipid breaks the assumption; a direct method in whole blood does not dilute. In ICU samples the disagreement is mostly from low protein.[^8]
:::

## References {#refs toc="Refs"}

::: refs
Clark LC et al. Continuous recording of blood oxygen tensions by polarography. J Appl Physiol 1953;6:189-93. PMID 13096460. [doi:10.1152/jappl.1953.6.3.189](https://doi.org/10.1152/jappl.1953.6.3.189)
Severinghaus JW, Bradley AF. Electrodes for blood pO2 and pCO2 determination. J Appl Physiol 1958;13:515-20. PMID 13587443. [doi:10.1152/jappl.1958.13.3.515](https://doi.org/10.1152/jappl.1958.13.3.515)
Baird G. Preanalytical considerations in blood gas analysis. Biochem Med (Zagreb) 2013;23:19-27. PMID 23457763. [doi:10.11613/bm.2013.005](https://doi.org/10.11613/bm.2013.005)
Albert MS, Dell RB, Winters RW. Displacement of acid-base equilibrium in metabolic acidosis. Ann Intern Med 1967;66:312-22. PMID 6016545. [doi:10.7326/0003-4819-66-2-312](https://doi.org/10.7326/0003-4819-66-2-312)
Figge J et al. Anion gap and hypoalbuminemia. Crit Care Med 1998;26:1807-10. PMID 9824071. [doi:10.1097/00003246-199811000-00019](https://doi.org/10.1097/00003246-199811000-00019)
Bellinger DC et al. Alpha-stat vs pH-stat in infant deep hypothermic bypass (randomised). J Thorac Cardiovasc Surg 2001;121:374-83. PMID 11174744. [doi:10.1067/mtc.2001.111206](https://doi.org/10.1067/mtc.2001.111206)
Priestley MA et al. Alpha-stat vs pH-stat in newborn pigs. J Thorac Cardiovasc Surg 2001;121:336-43. PMID 11174740. [doi:10.1067/mtc.2001.112338](https://doi.org/10.1067/mtc.2001.112338)
Dimeski G et al. Disagreement between direct and indirect ISE sodium. J Crit Care 2012;27:326.e9-16. PMID 22227082. [doi:10.1016/j.jcrc.2011.11.003](https://doi.org/10.1016/j.jcrc.2011.11.003)
Byrne AL et al. Peripheral venous vs arterial blood gas: meta-analysis. Respirology 2014;19:168-75. PMID 24383789. [doi:10.1111/resp.12225](https://doi.org/10.1111/resp.12225)
Bloom BM et al. Venous blood gas in the emergency department: meta-analysis. Eur J Emerg Med 2014;21:81-8. PMID 23903783. [doi:10.1097/MEJ.0b013e32836437cf](https://doi.org/10.1097/MEJ.0b013e32836437cf)
Jansen TC et al. Early lactate-guided therapy in ICU. Am J Respir Crit Care Med 2010;182:752-61. PMID 20463176. [doi:10.1164/rccm.200912-1918OC](https://doi.org/10.1164/rccm.200912-1918OC)
Hernández G et al. ANDROMEDA-SHOCK. JAMA 2019;321:654-64. PMID 30772908. [doi:10.1001/jama.2019.0071](https://doi.org/10.1001/jama.2019.0071)
Prescott HC et al. Surviving Sepsis Campaign adult guidelines 2026. Crit Care Med 2026;54:725-812. PMID 41869847. [doi:10.1097/CCM.0000000000007075](https://doi.org/10.1097/CCM.0000000000007075)
ANDROMEDA-SHOCK-2 Investigators. Personalised resuscitation targeting capillary refill time in early septic shock. JAMA 2025;334:1988-99. PMID 41159835. [doi:10.1001/jama.2025.20402](https://doi.org/10.1001/jama.2025.20402)
:::
