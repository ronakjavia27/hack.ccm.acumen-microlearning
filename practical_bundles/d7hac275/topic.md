<!-- hcm-bundle: pr-ecmo-impella | uid: d7hac275 | rev: 2 | dialect: 1 -->
---
title: "Impella (microaxial flow pump)"
h1: "Impella (microaxial flow pump)"
subtitle: "Catheter-mounted Archimedes-screw pump across the aortic valve, pulling blood from LV and ejecting into the ascending aorta — active LV unloading."
system: "ECMO & Mechanical Circulatory Support"
subtopic: "Impella (microaxial flow pump)"
chips: ["A3", "ECMO & Mechanical Circulatory Support"]
footer: "Settings and ranges are typical adult values; device models, software and local protocols differ — check the machine in hand and your unit's protocol. For revision only."
kind: "practical"
order: 1403
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

CP: 14 Fr, about 3.5 to 4.3 L/min · inlet about 3.5 cm below the annulus · never below P2 in the patient · DanGer 45.8% vs 58.5% 180-day death
:::

::: card gl2
#### Must-quote

Benefit is shown in selected STEMI with cardiogenic shock, with more device complications (composite 24.0% vs 6.2%) and more renal replacement.[^1]
:::

::: card gl3
#### Classic trap

Stretching DanGer to high-risk PCI or to STEMI without shock: both newer trials were negative.[^2][^3]
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- Continuous, non-pulsatile, **antegrade flow LV → aorta**, independent of native rhythm (in series with LV).
- **Unloads LV**: ↓ LVEDP and wall stress → ↓ myocardial O₂ consumption; ↑ MAP, CO, coronary perfusion → shifts PV loop left (triangular loop).
- Flow depends on **pump speed (P-level)** and the **pressure difference** between aorta and LV (afterload, preload).
- **Impella RP**: right-side version (IVC → PA) for RV failure.

**Why it helps a failing LV**: blood leaves the ventricle without the ventricle doing the work, so filling pressure and oxygen demand fall while aortic flow rises. It gives no gas exchange and cannot fill itself: the right ventricle and lungs must deliver blood to the left side.

::: figure impella narrow alt="Impella catheter crossing the aortic valve with inlet in the left ventricle and outlet in the aorta"
The pump sits across the aortic valve: inlet in the LV, outlet in the aorta.
<svg viewBox="0 0 420 320">
<defs><marker id="im-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--red)"/></marker></defs>
<path d="M130,165 Q90,225 130,285 Q170,325 225,275 Q260,230 240,165 Z" fill="var(--red-l)" stroke="var(--line)" stroke-width="3"/>
<path d="M160,165 L160,75 Q160,25 220,25 Q285,25 285,95 L285,300" fill="none" stroke="var(--line)" stroke-width="3"/>
<path d="M215,165 L215,85 Q215,70 230,70 Q243,70 243,90 L243,300" fill="none" stroke="var(--line)" stroke-width="3"/>
<line x1="135" y1="165" x2="165" y2="165" stroke="var(--ink)" stroke-width="4"/>
<line x1="210" y1="165" x2="238" y2="165" stroke="var(--ink)" stroke-width="4"/>
<path d="M264,300 L264,95 Q262,48 222,48 Q190,52 188,90 L188,235 Q188,262 208,258 Q222,250 212,240" fill="none" stroke="var(--muted)" stroke-width="5"/>
<line x1="188" y1="120" x2="188" y2="225" stroke="var(--teal)" stroke-width="12" stroke-linecap="round"/>
<circle cx="188" cy="225" r="9" fill="var(--amber)"/>
<circle cx="188" cy="118" r="9" fill="var(--green)"/>
<path d="M174,114 L174,86" stroke="var(--red)" stroke-width="3" marker-end="url(#im-a)"/>
<path d="M158,204 L177,219" stroke="var(--red)" stroke-width="3" marker-end="url(#im-a)"/>
<line x1="112" y1="66" x2="180" y2="115" stroke="var(--line)" stroke-width="1"/>
<text x="20" y="62" font-size="13" font-weight="700" fill="var(--ink)">outlet (aorta)</text>
<text x="10" y="170" font-size="13" fill="var(--muted)">aortic valve</text>
<text x="10" y="232" font-size="13" font-weight="700" fill="var(--ink)">inlet (LV)</text>
<line x1="80" y1="228" x2="176" y2="226" stroke="var(--line)" stroke-width="1"/>
<text x="96" y="265" font-size="13" fill="var(--muted)">pigtail</text>
<line x1="145" y1="261" x2="200" y2="256" stroke="var(--line)" stroke-width="1"/>
<text x="295" y="200" font-size="13" fill="var(--muted)">catheter</text>
</svg>
:::

## 2 · Components {#components toc="2 Components"}

| Device | Size / access | Max flow |
| --- | --- | --- |
| Impella 2.5 | 12 Fr pump, femoral | ~2.5 L/min |
| **Impella CP** (SmartAssist) | 14 Fr pump, femoral (axillary) | ~3.5–4.3 L/min |
| Impella 5.0 / **5.5** | 21 Fr, surgical axillary (5.5) | 5.0–6.2 L/min |
| Impella RP Flex | 22 Fr, femoral/IJ vein → PA | >4 L/min |
{: noclass}

- Catheter parts: **pigtail** (stabilises in LV), **inlet area** (in LV), cannula, **outlet area** (in aorta), **microaxial motor**, pressure/optical sensor, catheter shaft, repositioning sheath with sterile sleeve.
- **Purge system**: continuous purge (dextrose 5% with heparin 25–50 U/mL, or bicarbonate-based purge as heparin-free option) at high pressure prevents blood entering the motor.
- **Automated Impella Controller (AIC)**: P-levels (P0–P9), placement signal, motor current, flow estimate, purge pressure/flow, alarms.

**Why each part matters**: the pigtail keeps the inlet off the wall; the sensor traces tell where the pump is; the purge keeps blood out of the motor.

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- **STEMI with severe/refractory cardiogenic shock** (selected; 2025 ACC/AHA Class 2a — DanGer Shock population)
- Protected high-risk PCI (a 2026 trial was negative, see Limitations)
- LV venting during VA-ECMO (ECPELLA)
- Bridge to recovery/decision/VAD/transplant (5.5); myocarditis
- RP: acute RV failure (RV infarction, post-LVAD, PE)
:::

::: card
#### Contraindications

- **LV thrombus**
- **Mechanical aortic valve**, severe AS (very small AVA), moderate–severe AR
- Aortic dissection/aneurysm, severe PAD or small iliofemoral vessels
- VSD (right-to-left shunting with unloading), cardiac rupture
- Contraindication to anticoagulation (relative)
- Isolated RV failure (LV device worsens it) · RV failure + LV device → consider biventricular support
:::
:::

**Why the contraindications**: a thrombus can be pulled in and ejected; a mechanical or tightly stenosed aortic valve cannot be crossed safely; regurgitation returns the pumped blood to the LV; unloading with a VSD can reverse the shunt.

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- **Position** (Impella CP): **inlet ~3.5 cm below aortic annulus**, pointing to apex, clear of mitral apparatus — confirm by TTE (parasternal long axis); 5.5: ~5 cm. Recheck daily and after moves.
- **Placement signal** = aortic pressure waveform; **motor current** pulsatile (different pressures across inlet/outlet) when correctly placed.
- **P-levels**: titrate to haemodynamics; **never run below P2** in the patient (retrograde flow at P0/P1 = iatrogenic AR).
- **Anticoagulation**: systemic heparin (ACT ~160–180 s or aPTT/anti-Xa per protocol) + purge heparin; purge pressure within manufacturer range.
- **Haemolysis**: plasma-free Hb, LDH daily; dark urine.
- **Weaning**: reduce P-level stepwise (e.g. by 1–2 every few hours) to P2 with echo and haemodynamic check, then remove.

**Purge without heparin**: bicarbonate-based purge looked feasible in two small retrospective studies (43 and 83 patients), which is not proof of equivalence.[^4][^5]

## 5 · Troubleshooting & alarms {#troubleshooting-alarms toc="5 Troubleshooting"}

| Alarm | Cause | Action |
| --- | --- | --- |
| **Suction** | Low LV volume, inlet against wall/papillary muscle, RV failure, malposition | ↓ P-level, fluid, echo, reposition; assess RV |
| **Position wrong / pump in ventricle** | Placement signal ventricular, flat motor current | Reduce to P2, reposition under echo/fluoro |
| Pump position unknown | Low pulsatility (arrest, severe LV dysfunction) | Echo confirmation |
| Purge pressure low | Leak, loose connection, cassette issue | Check purge system, change cassette |
| Purge pressure high | Kinked tubing, thrombus in purge lumen | Straighten, change purge (consider bicarbonate purge / tPA per protocol) |
| **Haemolysis** | Malposition, suction, high P-level | Reposition, ↓ P-level, check volume |
| Low flow | Hypovolaemia, high afterload, thrombus | Volume, vasodilator, echo |
{: noclass}

**Order for any alarm**: patient first (pressure, rhythm, bleeding), then echo for position and filling, then the console and purge.

## 6 · Complications {#complications toc="6 Complications"}

| Phase · risk | Prevent → manage |
| --- | --- |
| == Insertion |
| **limb ischaemia**, vascular injury | Image the vessel, smallest suitable sheath → check limb, remove or add bypass perfusion |
| tamponade (LV perforation, rare) | FDA Class I correction (129 serious injuries reported, including 49 deaths): position with imaging, care in high-risk patients and during CPR[^6] → echo, surgical call |
| == In use |
| **Haemolysis** | Correct position and filling, lowest adequate P-level → reposition, check free Hb |
| **bleeding** (access site, GI) | Monitor anticoagulation and purge → compress, lower or hold heparin |
| stroke; AKI/RRT need; sepsis | Daily neuro, renal and infection checks |
| aortic/mitral valve injury; ventricular arrhythmias | Echo position → withdraw or reposition |
| device migration, thrombosis | Secure the sheath, daily imaging → reposition or exchange |
| == Removal |
| Bleeding, pseudoaneurysm, limb ischaemia | Planned closure, firm pressure → ultrasound, repair |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Partial support (CP), dependent on RV function and LV filling; cost; vascular complications; expertise required.

| Evidence | Finding → take-home |
| --- | --- |
| == Shock |
| **DanGer Shock** (Møller, NEJM 2024; n=360 STEMI-CS) | 180-day death **45.8% vs 58.5%** (HR 0.74); composite adverse events 24.0% vs 6.2%; moderate/severe bleeding 21.8% vs 11.9%; RRT 41.9% vs 26.7% (355 analysed)[^1] |
| IMPRESS (JACC 2017; n=48) | No difference vs IABP[^7] |
| Observational registries (Dhruva, JAMA 2020) | Suggested harm vs IABP (45.0% vs 34.1% in-hospital death); selection bias[^8] |
| **2025 ACC/AHA ACS** | Microaxial flow pump **Class 2a** in selected STEMI-CS[^9] |
| == No shock |
| CHIP-BCIS3 (NEJM 2026), 300 high-risk PCI | No benefit (win ratio 0.85); deaths 47 vs 33 (HR 1.54, CI 0.99 to 2.41)[^2] |
| STEMI-DTU (JACC 2026), 527 anterior STEMI | Unloading before PCI did not shrink the infarct; more bleeding and vascular complications[^3] |
{: .fit}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Suction alarm: what do you do?
Lower the P-level, then echo. Look for an empty ventricle (bleeding, RV failure, tamponade) or an inlet against the wall or papillary muscle, correct it, and return to the previous level.
:::

::: ask How do you confirm the pump is in the right place?
Echo: inlet about 3.5 cm below the annulus for the CP, clear of the mitral apparatus, outlet above the valve. On the console, an aortic placement signal with a pulsatile motor current.
:::

::: ask What did DanGer Shock show, and at what price?
Lower 180-day death in STEMI with cardiogenic shock (45.8% vs 58.5%), with a composite of severe bleeding, limb ischaemia, haemolysis, device failure or worse aortic regurgitation in 24.0% vs 6.2%, and more renal replacement therapy.[^1]
:::

::: ask Would you use it for elective high-risk PCI?
Not routinely. CHIP-BCIS3 found no benefit, with more deaths in the pump group that did not reach significance.[^2] Individual decisions remain for the heart team.
:::

::: ask Why can an Impella fail in right heart failure?
It can only move what reaches the LV. A failing RV underfills it, causing suction and low flow; support the right side or both.
:::

::: ask How do you recognise haemolysis early?
Dark urine, rising plasma-free Hb and LDH, falling Hb and rising bilirubin. Check position and volume first and reduce speed; exchange the pump if it persists.
:::

## References {#refs toc="Refs"}

::: refs
Møller JE et al. Microaxial flow pump or standard care in infarct-related cardiogenic shock (DanGer Shock). N Engl J Med 2024;390:1382-93. PMID 38587239. [doi:10.1056/NEJMoa2312572](https://doi.org/10.1056/NEJMoa2312572)
Perera D et al. Left ventricular unloading in high-risk percutaneous coronary intervention (CHIP-BCIS3). N Engl J Med 2026;394:1779-89. PMID 41910380. [doi:10.1056/NEJMoa2515704](https://doi.org/10.1056/NEJMoa2515704)
Kapur NK et al. Left ventricular unloading in anterior STEMI without shock (STEMI-DTU). J Am Coll Cardiol 2026;88:76-90. PMID 42029358. [doi:10.1016/j.jacc.2026.03.071](https://doi.org/10.1016/j.jacc.2026.03.071)
Giugni M et al. Bicarbonate purge in Impella: safety and feasibility. ASAIO J 2026;72:980-4. PMID 41709353. [doi:10.1097/MAT.0000000000002665](https://doi.org/10.1097/MAT.0000000000002665)
Patel PJ et al. Bleeding with sodium bicarbonate versus heparin-based purge solutions for Impella. Artif Organs 2026;50:1077-86. PMID 42026767. [doi:10.1111/aor.70145](https://doi.org/10.1111/aor.70145)
U.S. Food and Drug Administration. Abiomed recalls instructions for use for Impella left sided blood pumps due to perforation risks. 2024. [fda.gov](https://www.fda.gov/medical-devices/medical-device-recalls/abiomed-recalls-instructions-use-impella-left-sided-blood-pumps-due-perforation-risks)
Ouweneel DM et al. Percutaneous mechanical circulatory support versus intra-aortic balloon pump in cardiogenic shock (IMPRESS). J Am Coll Cardiol 2017;69:278-87. PMID 27810347. [doi:10.1016/j.jacc.2016.10.022](https://doi.org/10.1016/j.jacc.2016.10.022)
Dhruva SS et al. Intravascular microaxial LVAD vs intra-aortic balloon pump and outcomes in AMI with cardiogenic shock. JAMA 2020;323:734-45. PMID 32040163. [doi:10.1001/jama.2020.0254](https://doi.org/10.1001/jama.2020.0254)
Rao SV et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI guideline for the management of patients with acute coronary syndromes. Circulation 2025;151:e771-e862. PMID 40014670. [doi:10.1161/CIR.0000000000001309](https://doi.org/10.1161/CIR.0000000000001309)
:::
