<!-- hcm-bundle: pr-haemo-aline | uid: qa8btpq8 | rev: 1 | dialect: 1 -->
---
title: "Arterial line — transducer, zeroing, damping"
h1: "Arterial line — transducer, zeroing, damping"
subtitle: "Fluid-filled catheter–tubing column transmits the arterial pressure wave to a strain-gauge transducer → continuous beat-to-beat BP, waveform analysis, and arterial sampling."
system: "Invasive Pressure Monitoring"
subtopic: "Arterial line — transducer, zeroing, damping"
chips: ["A1", "Invasive Pressure Monitoring"]
footer: "Normal ranges are typical adult values; device specifications vary by manufacturer and software version — check the device in hand. For revision; follow local protocols in clinical practice."
kind: "practical"
order: 1101
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

fn ≥~20 Hz · ζ ≈0.64 (0.6 to 0.7) · bag 300 mmHg, ≈3 mL/h · every 10 cm of height = 7.4 mmHg · MAP target ~65
:::

::: card gl2
#### Must-quote

EVERDAC 2025 (shock, 1010 randomised): managing without an early arterial line was non-inferior for 28-day death, 34.3% vs 36.9%.[^1]
:::

::: card gl3
#### Classic trap

A sharp, lively trace can be **under-damped**: SBP reads falsely high. Do the fast-flush test.
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Hydraulic coupling**: pressure wave → non-compressible saline column → flexible diaphragm of the transducer.
- **Transducer**: piezo-resistive silicon **strain gauge** in a **Wheatstone bridge**; diaphragm deformation changes resistance → voltage proportional to pressure → amplified, filtered, displayed.
- Waveform = sum of sine waves (**Fourier analysis**); faithful display needs the first ~8–10 harmonics → system **natural frequency** must be high (≥ ~20 Hz at HR 120).
- Catheter–tubing–transducer is a **second-order (resonant) system** → described by **natural frequency (fn)** and **damping coefficient (ζ)**. Optimal ζ ≈ **0.64** (range 0.6–0.7).
- **Distal (peripheral) amplification**: further from the aorta → higher SBP, lower DBP, narrower but taller wave; **MAP stays nearly constant** → titrate vasopressors to MAP.

::: figure arterial-waveform alt="Arterial waveform"
Arterial waveform
<svg viewBox="0 0 400 185"><path d="M10.0,137.2 L10.8,137.1 L11.5,136.9 L12.3,136.7 L13.0,136.4 L13.8,136.0 L14.6,135.4 L15.3,134.6 L16.1,133.5 L16.8,131.9 L17.6,129.9 L18.4,127.2 L19.1,123.7 L19.9,119.3 L20.6,113.8 L21.4,107.2 L22.2,99.7 L22.9,91.7 L23.7,83.3 L24.4,75.3 L25.2,67.8 L26.0,61.2 L26.7,55.7 L27.5,51.3 L28.2,47.8 L29.0,45.1 L29.8,43.1 L30.5,41.5 L31.3,40.4 L32.0,39.6 L32.8,39.0 L33.6,39.4 L34.3,39.9 L35.1,40.4 L35.8,41.0 L36.6,41.7 L37.4,42.4 L38.1,43.1 L38.9,43.8 L39.6,44.5 L40.4,45.2 L41.2,46.0 L41.9,46.7 L42.7,47.4 L43.4,48.1 L44.2,48.8 L45.0,49.5 L45.7,50.2 L46.5,50.9 L47.2,51.6 L48.0,52.3 L48.8,53.0 L49.5,53.6 L50.3,54.3 L51.0,55.0 L51.8,55.6 L52.6,56.3 L53.3,56.9 L54.1,57.6 L54.8,58.2 L55.6,58.8 L56.4,59.5 L57.1,60.1 L57.9,60.7 L58.6,61.3 L59.4,61.9 L60.2,62.5 L60.9,63.1 L61.7,63.7 L62.4,64.3 L63.2,64.9 L64.0,65.5 L64.7,66.0 L65.5,66.6 L66.2,67.2 L67.0,67.7 L67.8,68.3 L68.5,68.8 L69.3,69.4 L70.0,69.9 L70.8,70.5 L71.6,71.1 L72.3,71.8 L73.1,72.7 L73.8,73.9 L74.6,75.3 L75.4,77.0 L76.1,78.9 L76.9,80.6 L77.6,81.9 L78.4,82.4 L79.2,82.1 L79.9,80.9 L80.7,79.3 L81.4,77.5 L82.2,75.9 L83.0,74.6 L83.7,73.7 L84.5,73.3 L85.2,73.2 L86.0,73.4 L86.8,74.0 L87.5,74.8 L88.3,75.8 L89.0,76.9 L89.8,78.1 L90.6,79.4 L91.3,80.6 L92.1,81.7 L92.8,82.7 L93.6,83.6 L94.4,84.4 L95.1,85.1 L95.9,85.7 L96.6,86.2 L97.4,86.7 L98.2,87.2 L98.9,87.6 L99.7,88.0 L100.4,88.4 L101.2,88.8 L102.0,89.2 L102.7,89.6 L103.5,90.0 L104.2,90.4 L105.0,90.7 L105.8,91.1 L106.5,91.5 L107.3,91.8 L108.0,92.2 L108.8,92.6 L109.6,92.9 L110.3,93.3 L111.1,93.6 L111.8,94.0 L112.6,94.3 L113.4,94.7 L114.1,95.0 L114.9,95.4 L115.6,95.7 L116.4,96.0 L117.2,96.4 L117.9,96.7 L118.7,97.0 L119.4,97.3 L120.2,97.6 L121.0,98.0 L121.7,98.3 L122.5,98.6 L123.2,98.9 L124.0,99.2 L124.8,99.5 L125.5,99.8 L126.3,100.1 L127.0,100.4 L127.8,100.7 L128.6,101.0 L129.3,101.3 L130.1,101.6 L130.8,101.9 L131.6,102.2 L132.4,102.4 L133.1,102.7 L133.9,103.0 L134.6,103.3 L135.4,103.5 L136.2,103.8 L136.9,104.1 L137.7,104.3 L138.4,104.6 L139.2,104.9 L140.0,105.1 L140.7,105.4 L141.5,105.6 L142.2,105.9 L143.0,106.2 L143.8,106.4 L144.5,106.6 L145.3,106.9 L146.0,107.1 L146.8,107.4 L147.6,107.6 L148.3,107.9 L149.1,108.1 L149.8,108.3 L150.6,108.6 L151.4,108.8 L152.1,109.0 L152.9,109.2 L153.6,109.5 L154.4,109.7 L155.2,109.9 L155.9,110.1 L156.7,110.4 L157.4,110.6 L158.2,110.8 L159.0,111.0 L159.7,111.2 L160.5,111.4 L161.2,111.6 L162.0,111.8 L162.8,112.0 L163.5,112.2 L164.3,112.4 L165.0,112.6 L165.8,112.8 L166.6,113.0 L167.3,113.2 L168.1,113.4 L168.8,113.6 L169.6,113.8 L170.4,114.0 L171.1,114.2 L171.9,114.4 L172.6,114.6 L173.4,114.7 L174.2,114.9 L174.9,115.1 L175.7,115.3 L176.4,115.5 L177.2,115.6 L178.0,115.8 L178.7,116.0 L179.5,116.1 L180.2,116.3 L181.0,116.5 L181.8,116.7 L182.5,116.8 L183.3,117.0 L184.0,117.1 L184.8,117.3 L185.6,117.5 L186.3,117.6 L187.1,117.8 L187.8,117.9 L188.6,118.1 L189.4,118.3 L190.1,118.4 L190.9,118.6 L191.6,118.7 L192.4,118.9 L193.2,119.0 L193.9,119.2 L194.7,119.3 L195.4,119.4 L196.2,119.6 L197.0,119.7 L197.7,119.9 L198.5,120.0 L199.2,120.2 L200.0,120.0 L200.8,120.0 L201.5,120.0 L202.3,119.9 L203.0,119.7 L203.8,119.4 L204.6,119.0 L205.3,118.3 L206.1,117.3 L206.8,115.9 L207.6,114.0 L208.4,111.5 L209.1,108.1 L209.9,103.8 L210.6,98.4 L211.4,91.9 L212.2,84.6 L212.9,76.6 L213.7,68.4 L214.4,60.5 L215.2,53.1 L216.0,46.7 L216.7,41.3 L217.5,37.0 L218.2,33.6 L219.0,31.0 L219.8,29.1 L220.5,27.7 L221.3,26.7 L222.0,26.0 L222.8,25.5 L223.6,26.0 L224.3,26.5 L225.1,27.2 L225.8,27.9 L226.6,28.7 L227.4,29.5 L228.1,30.3 L228.9,31.1 L229.6,31.9 L230.4,32.7 L231.2,33.6 L231.9,34.4 L232.7,35.2 L233.4,36.0 L234.2,36.8 L235.0,37.6 L235.7,38.4 L236.5,39.2 L237.2,40.0 L238.0,40.8 L238.8,41.5 L239.5,42.3 L240.3,43.0 L241.0,43.8 L241.8,44.5 L242.6,45.3 L243.3,46.0 L244.1,46.8 L244.8,47.5 L245.6,48.2 L246.4,48.9 L247.1,49.6 L247.9,50.3 L248.6,51.0 L249.4,51.7 L250.2,52.4 L250.9,53.1 L251.7,53.7 L252.4,54.4 L253.2,55.1 L254.0,55.7 L254.7,56.4 L255.5,57.0 L256.2,57.7 L257.0,58.3 L257.8,58.9 L258.5,59.5 L259.3,60.2 L260.0,60.8 L260.8,61.4 L261.6,62.1 L262.3,62.9 L263.1,63.9 L263.8,65.1 L264.6,66.6 L265.4,68.4 L266.1,70.3 L266.9,72.1 L267.6,73.5 L268.4,74.1 L269.2,73.8 L269.9,72.7 L270.7,71.1 L271.4,69.4 L272.2,67.8 L273.0,66.6 L273.7,65.8 L274.5,65.4 L275.2,65.4 L276.0,65.7 L276.8,66.3 L277.5,67.2 L278.3,68.2 L279.0,69.4 L279.8,70.7 L280.6,72.0 L281.3,73.3 L282.1,74.4 L282.8,75.5 L283.6,76.5 L284.4,77.3 L285.1,78.0 L285.9,78.7 L286.6,79.3 L287.4,79.9 L288.2,80.4 L288.9,80.9 L289.7,81.3 L290.4,81.8 L291.2,82.2 L292.0,82.7 L292.7,83.1 L293.5,83.5 L294.2,84.0 L295.0,84.4 L295.8,84.8 L296.5,85.2 L297.3,85.7 L298.0,86.1 L298.8,86.5 L299.6,86.9 L300.3,87.3 L301.1,87.7 L301.8,88.1 L302.6,88.5 L303.4,88.9 L304.1,89.3 L304.9,89.6 L305.6,90.0 L306.4,90.4 L307.2,90.8 L307.9,91.2 L308.7,91.5 L309.4,91.9 L310.2,92.3 L311.0,92.6 L311.7,93.0 L312.5,93.3 L313.2,93.7 L314.0,94.0 L314.8,94.4 L315.5,94.7 L316.3,95.1 L317.0,95.4 L317.8,95.7 L318.6,96.1 L319.3,96.4 L320.1,96.7 L320.8,97.0 L321.6,97.4 L322.4,97.7 L323.1,98.0 L323.9,98.3 L324.6,98.6 L325.4,98.9 L326.2,99.3 L326.9,99.6 L327.7,99.9 L328.4,100.2 L329.2,100.5 L330.0,100.8 L330.7,101.0 L331.5,101.3 L332.2,101.6 L333.0,101.9 L333.8,102.2 L334.5,102.5 L335.3,102.8 L336.0,103.0 L336.8,103.3 L337.6,103.6 L338.3,103.8 L339.1,104.1 L339.8,104.4 L340.6,104.6 L341.4,104.9 L342.1,105.2 L342.9,105.4 L343.6,105.7 L344.4,105.9 L345.2,106.2 L345.9,106.4 L346.7,106.7 L347.4,106.9 L348.2,107.2 L349.0,107.4 L349.7,107.7 L350.5,107.9 L351.2,108.1 L352.0,108.4 L352.8,108.6 L353.5,108.8 L354.3,109.1 L355.0,109.3 L355.8,109.5 L356.6,109.7 L357.3,109.9 L358.1,110.2 L358.8,110.4 L359.6,110.6 L360.4,110.8 L361.1,111.0 L361.9,111.2 L362.6,111.4 L363.4,111.7 L364.2,111.9 L364.9,112.1 L365.7,112.3 L366.4,112.5 L367.2,112.7 L368.0,112.9 L368.7,113.1 L369.5,113.3 L370.2,113.5 L371.0,113.6 L371.8,113.8 L372.5,114.0 L373.3,114.2 L374.0,114.4 L374.8,114.6 L375.6,114.8 L376.3,114.9 L377.1,115.1 L377.8,115.3 L378.6,115.5 L379.4,115.7 L380.1,115.8 L380.9,116.0 L381.6,116.2 L382.4,116.3 L383.2,116.5 L383.9,116.7 L384.7,116.8 L385.4,117.0 L386.2,117.2 L387.0,117.3 L387.7,117.5 L388.5,117.7 L389.2,117.8 L390.0,120.0" fill="none" stroke-width="2.5" style="stroke:var(--blue)"></path>
<g font-size="13" style="fill:currentColor">
<text x="231" y="29">systolic peak</text>
<text x="306" y="52">dicrotic notch</text>
<text x="262" y="135">diastolic run-off</text>
<text font-size="11" x="4" y="181">steep upstroke ≈ dP/dt (contractility) · systolic area ≈ SV</text></g>
<line style="stroke:currentColor" x1="304" x2="271" y1="48" y2="71"></line></svg>
:::

## 2 · Components {#components toc="2 Components"}

::: grid g2
::: card
#### Patient side

Arterial cannula: radial **20G** (22G small adults), femoral/axillary long 18–20G or 4–5 Fr (Seldinger) · non-compliant, stiff, short pressure tubing (ideally <120 cm, minimal stopcocks) · 3-way stopcock (sampling/zeroing) · closed blood-sampling system (blood conservation).
:::

::: card
#### Monitor side

**Transducer** with integral **continuous flush device** (≈3 mL/h) + **fast-flush** actuator · pressure bag at **300 mmHg** with 0.9% saline (heparin optional) · transducer holder/pole mount at phlebostatic axis · interface cable · monitor (filters, alarm limits, PPV).
:::
:::

| Site | Pros | Cons |
| --- | --- | --- |
| **Radial** (1st choice) | Superficial, collateral (ulnar), low complication | Spasm, small; under-reads central pressure on high-dose vasopressors |
| Femoral | Large, reflects central pressure in vasoplegia, needed for PiCCO | Bleeding (retroperitoneal), infection, mobility |
| Brachial | Central-like waveform | End artery (no collateral) → avoid if possible; median nerve |
| Axillary | Central-like, collateral | Brachial plexus, air/clot embolism to brain on flushing |
| Dorsalis pedis | Alternative | Highest SBP amplification, thrombosis |
{: noclass}

Major complications are under 1% and similar for radial, femoral and axillary lines (review of 19,617, 3899 and 1989 cannulations). It found no brain embolism reported from axillary lines and very few brachial complications.[^2] Infection may differ: a later meta-analysis found more bloodstream infection with femoral than radial lines (RR 1.93).[^3]

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Shock unresponsive to initial therapy or on vasopressors (ESICM 2025);[^4] escalating vasopressor doses (SSC 2026)[^5]
- Need for tight BP control: TBI, SAH, aortic dissection, hypertensive emergency, post-thrombolysis
- Frequent ABG sampling (ARDS, DKA)
- Unreliable NIBP: obesity, arrhythmia, burns, extremes of BP
- Waveform-derived indices: **PPV**, pulse contour CO (FloTrac, PiCCO, LiDCO)
- High-risk surgery, ECMO/IABP
:::

::: card
#### Contraindications

- **Absolute**: local infection, inadequate collateral flow / vascular insufficiency (Raynaud's, Buerger's), full-thickness burn at site, AV fistula limb (dialysis access)
- **Relative**: coagulopathy/antithrombotics (prefer compressible site), atherosclerosis, previous surgery at site, recent cannulation attempts
:::
:::

**Why**: shock and vasoactive drugs change pressure faster than an intermittent cuff can show, and one line replaces repeated arterial stabs for sampling.

**Why not**: infection at the site can seed the blood; poor collateral flow or a fistula limb risks the hand or the dialysis access; a full-thickness burn cannot be made sterile; coagulopathy bleeds, so pick a compressible site. Judge collateral flow clinically and with ultrasound, not by the Allen result alone.

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

::: grid g2
::: card
#### Levelling vs zeroing (examiners love this)

**Levelling** = place the transducer air–fluid interface at the reference point: **phlebostatic axis** (4th ICS, mid-axillary line ≈ right atrium). For **CPP in neuro patients**: level at the **tragus** (external auditory meatus ≈ circle of Willis).

**Zeroing** = open transducer to atmosphere and press "zero" → removes atmospheric pressure as reference. Re-zero each shift, after disconnection, or when readings are doubtful.

**Error**: every 10 cm the transducer is too *low* reads **+7.4 mmHg** (1 cmH₂O = 0.74 mmHg).
:::

::: card
#### Fast-flush (square-wave) test

Pull the flush actuator 1–2 s, release, and look at the oscillations after the square wave.

**Optimal**: 1–2 oscillations then baseline.

**Natural frequency** = paper speed ÷ distance between successive peaks (e.g. 25 mm/s ÷ 1 mm = 25 Hz).

**Damping** from ratio of successive amplitudes (Gardner chart).[^6]
:::
:::

::: grid g3
::: card
::: figure optimal-0-6-0-7 alt="Optimal (ζ ≈ 0.6–0.7)"
Optimal (ζ ≈ 0.6–0.7)
<svg viewBox="0 0 206.7 182.9"><g transform="scale(1.59)"><line stroke-dasharray="3 3" style="stroke:var(--line)" x1="5" x2="125" y1="87" y2="87"></line><path d="M5.0,87.0 L5.2,87.0 L5.5,87.0 L5.7,87.0 L6.0,87.0 L6.2,87.0 L6.4,87.0 L6.7,87.0 L6.9,87.0 L7.2,87.0 L7.4,87.0 L7.6,87.0 L7.9,87.0 L8.1,87.0 L8.4,87.0 L8.6,87.0 L8.8,87.0 L9.1,87.0 L9.3,87.0 L9.6,87.0 L9.8,87.0 L10.0,87.0 L10.3,87.0 L10.5,87.0 L10.8,87.0 L11.0,87.0 L11.2,87.0 L11.5,87.0 L11.7,87.0 L12.0,87.0 L12.2,87.0 L12.4,87.0 L12.7,87.0 L12.9,87.0 L13.2,87.0 L13.4,87.0 L13.6,87.0 L13.9,87.0 L14.1,87.0 L14.4,87.0 L14.6,87.0 L14.8,87.0 L15.1,87.0 L15.3,87.0 L15.6,87.0 L15.8,87.0 L16.0,87.0 L16.3,87.0 L16.5,87.0 L16.8,87.0 L17.0,87.0 L17.2,87.0 L17.5,87.0 L17.7,87.0 L18.0,87.0 L18.2,87.0 L18.4,87.0 L18.7,87.0 L18.9,87.0 L19.2,87.0 L19.4,87.0 L19.6,87.0 L19.9,87.0 L20.1,87.0 L20.4,87.0 L20.6,87.0 L20.8,87.0 L21.1,87.0 L21.3,87.0 L21.6,87.0 L21.8,87.0 L22.0,87.0 L22.3,87.0 L22.5,87.0 L22.8,87.0 L23.0,87.0 L23.2,87.0 L23.5,24.0 L23.7,24.0 L24.0,24.0 L24.2,24.0 L24.4,24.0 L24.7,24.0 L24.9,24.0 L25.2,24.0 L25.4,24.0 L25.6,24.0 L25.9,24.0 L26.1,24.0 L26.4,24.0 L26.6,24.0 L26.8,24.0 L27.1,24.0 L27.3,24.0 L27.6,24.0 L27.8,24.0 L28.0,24.0 L28.3,24.0 L28.5,24.0 L28.8,24.0 L29.0,24.0 L29.2,24.0 L29.5,24.0 L29.7,24.0 L30.0,24.0 L30.2,24.0 L30.4,24.0 L30.7,24.0 L30.9,24.0 L31.2,24.0 L31.4,24.0 L31.6,24.0 L31.9,24.0 L32.1,24.0 L32.4,24.0 L32.6,24.0 L32.8,24.0 L33.1,24.0 L33.3,24.0 L33.6,24.0 L33.8,24.0 L34.0,24.0 L34.3,24.0 L34.5,24.0 L34.8,24.0 L35.0,24.0 L35.2,24.0 L35.5,24.0 L35.7,24.0 L36.0,24.0 L36.2,24.0 L36.4,24.0 L36.7,24.0 L36.9,24.0 L37.2,24.0 L37.4,24.0 L37.6,24.0 L37.9,24.0 L38.1,24.0 L38.4,24.0 L38.6,24.0 L38.8,24.0 L39.1,24.0 L39.3,24.0 L39.6,24.0 L39.8,24.0 L40.0,24.0 L40.3,24.0 L40.5,24.0 L40.8,24.0 L41.0,24.0 L41.2,24.0 L41.5,24.0 L41.7,24.0 L42.0,24.0 L42.2,24.0 L42.4,24.0 L42.7,24.0 L42.9,24.0 L43.2,24.0 L43.4,24.0 L43.6,24.0 L43.9,24.0 L44.1,24.0 L44.4,24.0 L44.6,24.0 L44.8,24.0 L45.1,24.0 L45.3,24.0 L45.6,24.0 L45.8,24.0 L46.0,24.0 L46.3,24.0 L46.5,24.0 L46.8,24.0 L47.0,24.0 L47.2,24.0 L47.5,24.0 L47.7,24.0 L48.0,24.0 L48.2,24.0 L48.4,24.0 L48.7,24.0 L48.9,24.0 L49.2,24.0 L49.4,24.0 L49.6,24.0 L49.9,24.0 L50.1,24.0 L50.4,24.0 L50.6,24.0 L50.8,24.0 L51.1,24.0 L51.3,28.2 L51.6,34.4 L51.8,40.8 L52.0,47.1 L52.3,53.2 L52.5,59.0 L52.8,64.4 L53.0,69.4 L53.2,74.0 L53.5,78.0 L53.7,81.6 L54.0,84.7 L54.2,87.3 L54.4,89.4 L54.7,91.1 L54.9,92.5 L55.2,93.5 L55.4,94.2 L55.6,94.6 L55.9,94.7 L56.1,94.7 L56.4,94.5 L56.6,94.2 L56.8,93.7 L57.1,93.2 L57.3,92.7 L57.6,92.1 L57.8,91.5 L58.0,90.9 L58.3,90.3 L58.5,89.7 L58.8,89.2 L59.0,88.7 L59.2,88.3 L59.5,87.9 L59.7,87.6 L60.0,87.3 L60.2,87.0 L60.4,86.8 L60.7,86.6 L60.9,86.5 L61.2,86.4 L61.4,86.3 L61.6,86.3 L61.9,86.3 L62.1,86.3 L62.4,86.3 L62.6,86.3 L62.8,86.4 L63.1,86.4 L63.3,86.5 L63.6,86.5 L63.8,86.6 L64.0,86.6 L64.3,86.7 L64.5,86.7 L64.8,86.8 L65.0,86.8 L65.2,86.9 L65.5,86.9 L65.7,86.9 L66.0,87.0 L66.2,87.0 L66.4,87.0 L66.7,87.0 L66.9,87.0 L67.2,87.1 L67.4,87.1 L67.6,87.1 L67.9,87.1 L68.1,87.1 L68.4,87.1 L68.6,87.1 L68.8,87.1 L69.1,87.1 L69.3,87.1 L69.6,87.0 L69.8,87.0 L70.0,87.0 L70.3,87.0 L70.5,87.0 L70.8,87.0 L71.0,87.0 L71.2,87.0 L71.5,87.0 L71.7,87.0 L72.0,87.0 L72.2,87.0 L72.4,87.0 L72.7,87.0 L72.9,87.0 L73.2,87.0 L73.4,87.0 L73.6,87.0 L73.9,87.0 L74.1,87.0 L74.4,87.0 L74.6,87.0 L74.8,87.0 L75.1,87.0 L75.3,87.0 L75.6,87.0 L75.8,87.0 L76.0,87.0 L76.3,87.0 L76.5,87.0 L76.8,87.0 L77.0,87.0 L77.2,87.0 L77.5,87.0 L77.7,87.0 L78.0,87.0 L78.2,87.0 L78.4,87.0 L78.7,87.0 L78.9,87.0 L79.2,87.0 L79.4,87.0 L79.6,87.0 L79.9,87.0 L80.1,87.0 L80.4,87.0 L80.6,87.0 L80.8,87.0 L81.1,87.0 L81.3,87.0 L81.6,87.0 L81.8,87.0 L82.0,87.0 L82.3,87.0 L82.5,87.0 L82.8,87.0 L83.0,87.0 L83.2,87.0 L83.5,87.0 L83.7,87.0 L84.0,87.0 L84.2,87.0 L84.4,87.0 L84.7,87.0 L84.9,87.0 L85.2,87.0 L85.4,87.0 L85.6,87.0 L85.9,87.0 L86.1,87.0 L86.4,87.0 L86.6,87.0 L86.8,87.0 L87.1,87.0 L87.3,87.0 L87.6,87.0 L87.8,87.0 L88.0,87.0 L88.3,87.0 L88.5,87.0 L88.8,87.0 L89.0,87.0 L89.2,87.0 L89.5,87.0 L89.7,87.0 L90.0,87.0 L90.2,87.0 L90.4,87.0 L90.7,87.0 L90.9,87.0 L91.2,87.0 L91.4,87.0 L91.6,87.0 L91.9,87.0 L92.1,87.0 L92.4,87.0 L92.6,87.0 L92.8,87.0 L93.1,87.0 L93.3,87.0 L93.6,87.0 L93.8,87.0 L94.0,87.0 L94.3,87.0 L94.5,87.0 L94.8,87.0 L95.0,87.0 L95.2,87.0 L95.5,87.0 L95.7,87.0 L96.0,87.0 L96.2,87.0 L96.4,87.0 L96.7,87.0 L96.9,87.0 L97.2,87.0 L97.4,87.0 L97.6,87.0 L97.9,87.0 L98.1,87.0 L98.4,87.0 L98.6,87.0 L98.8,87.0 L99.1,87.0 L99.3,87.0 L99.6,87.0 L99.8,87.0 L100.0,87.0 L100.3,87.0 L100.5,87.0 L100.8,87.0 L101.0,87.0 L101.2,87.0 L101.5,87.0 L101.7,87.0 L102.0,87.0 L102.2,87.0 L102.4,87.0 L102.7,87.0 L102.9,87.0 L103.2,87.0 L103.4,87.0 L103.6,87.0 L103.9,87.0 L104.1,87.0 L104.4,87.0 L104.6,87.0 L104.8,87.0 L105.1,87.0 L105.3,87.0 L105.6,87.0 L105.8,87.0 L106.0,87.0 L106.3,87.0 L106.5,87.0 L106.8,87.0 L107.0,87.0 L107.2,87.0 L107.5,87.0 L107.7,87.0 L108.0,87.0 L108.2,87.0 L108.4,87.0 L108.7,87.0 L108.9,87.0 L109.2,87.0 L109.4,87.0 L109.6,87.0 L109.9,87.0 L110.1,87.0 L110.4,87.0 L110.6,87.0 L110.8,87.0 L111.1,87.0 L111.3,87.0 L111.6,87.0 L111.8,87.0 L112.0,87.0 L112.3,87.0 L112.5,87.0 L112.8,87.0 L113.0,87.0 L113.2,87.0 L113.5,87.0 L113.7,87.0 L114.0,87.0 L114.2,87.0 L114.4,87.0 L114.7,87.0 L114.9,87.0 L115.2,87.0 L115.4,87.0 L115.6,87.0 L115.9,87.0 L116.1,87.0 L116.4,87.0 L116.6,87.0 L116.8,87.0 L117.1,87.0 L117.3,87.0 L117.6,87.0 L117.8,87.0 L118.0,87.0 L118.3,87.0 L118.5,87.0 L118.8,87.0 L119.0,87.0 L119.2,87.0 L119.5,87.0 L119.7,87.0 L120.0,87.0 L120.2,87.0 L120.4,87.0 L120.7,87.0 L120.9,87.0 L121.2,87.0 L121.4,87.0 L121.6,87.0 L121.9,87.0 L122.1,87.0 L122.4,87.0 L122.6,87.0 L122.8,87.0 L123.1,87.0 L123.3,87.0 L123.6,87.0 L123.8,87.0 L124.0,87.0 L124.3,87.0 L124.5,87.0 L124.8,87.0 L125.0,87.0" fill="none" stroke-width="2.2" style="stroke:var(--green)"></path></g></svg>
:::

1–2 oscillations · accurate
:::

::: card
::: figure under-damped alt="Under-damped"
Under-damped
<svg viewBox="0 0 206.7 182.9"><g transform="scale(1.59)"><line stroke-dasharray="3 3" style="stroke:var(--line)" x1="5" x2="125" y1="87" y2="87"></line><path d="M5.0,87.0 L5.2,87.0 L5.5,87.0 L5.7,87.0 L6.0,87.0 L6.2,87.0 L6.4,87.0 L6.7,87.0 L6.9,87.0 L7.2,87.0 L7.4,87.0 L7.6,87.0 L7.9,87.0 L8.1,87.0 L8.4,87.0 L8.6,87.0 L8.8,87.0 L9.1,87.0 L9.3,87.0 L9.6,87.0 L9.8,87.0 L10.0,87.0 L10.3,87.0 L10.5,87.0 L10.8,87.0 L11.0,87.0 L11.2,87.0 L11.5,87.0 L11.7,87.0 L12.0,87.0 L12.2,87.0 L12.4,87.0 L12.7,87.0 L12.9,87.0 L13.2,87.0 L13.4,87.0 L13.6,87.0 L13.9,87.0 L14.1,87.0 L14.4,87.0 L14.6,87.0 L14.8,87.0 L15.1,87.0 L15.3,87.0 L15.6,87.0 L15.8,87.0 L16.0,87.0 L16.3,87.0 L16.5,87.0 L16.8,87.0 L17.0,87.0 L17.2,87.0 L17.5,87.0 L17.7,87.0 L18.0,87.0 L18.2,87.0 L18.4,87.0 L18.7,87.0 L18.9,87.0 L19.2,87.0 L19.4,87.0 L19.6,87.0 L19.9,87.0 L20.1,87.0 L20.4,87.0 L20.6,87.0 L20.8,87.0 L21.1,87.0 L21.3,87.0 L21.6,87.0 L21.8,87.0 L22.0,87.0 L22.3,87.0 L22.5,87.0 L22.8,87.0 L23.0,87.0 L23.2,87.0 L23.5,24.0 L23.7,24.0 L24.0,24.0 L24.2,24.0 L24.4,24.0 L24.7,24.0 L24.9,24.0 L25.2,24.0 L25.4,24.0 L25.6,24.0 L25.9,24.0 L26.1,24.0 L26.4,24.0 L26.6,24.0 L26.8,24.0 L27.1,24.0 L27.3,24.0 L27.6,24.0 L27.8,24.0 L28.0,24.0 L28.3,24.0 L28.5,24.0 L28.8,24.0 L29.0,24.0 L29.2,24.0 L29.5,24.0 L29.7,24.0 L30.0,24.0 L30.2,24.0 L30.4,24.0 L30.7,24.0 L30.9,24.0 L31.2,24.0 L31.4,24.0 L31.6,24.0 L31.9,24.0 L32.1,24.0 L32.4,24.0 L32.6,24.0 L32.8,24.0 L33.1,24.0 L33.3,24.0 L33.6,24.0 L33.8,24.0 L34.0,24.0 L34.3,24.0 L34.5,24.0 L34.8,24.0 L35.0,24.0 L35.2,24.0 L35.5,24.0 L35.7,24.0 L36.0,24.0 L36.2,24.0 L36.4,24.0 L36.7,24.0 L36.9,24.0 L37.2,24.0 L37.4,24.0 L37.6,24.0 L37.9,24.0 L38.1,24.0 L38.4,24.0 L38.6,24.0 L38.8,24.0 L39.1,24.0 L39.3,24.0 L39.6,24.0 L39.8,24.0 L40.0,24.0 L40.3,24.0 L40.5,24.0 L40.8,24.0 L41.0,24.0 L41.2,24.0 L41.5,24.0 L41.7,24.0 L42.0,24.0 L42.2,24.0 L42.4,24.0 L42.7,24.0 L42.9,24.0 L43.2,24.0 L43.4,24.0 L43.6,24.0 L43.9,24.0 L44.1,24.0 L44.4,24.0 L44.6,24.0 L44.8,24.0 L45.1,24.0 L45.3,24.0 L45.6,24.0 L45.8,24.0 L46.0,24.0 L46.3,24.0 L46.5,24.0 L46.8,24.0 L47.0,24.0 L47.2,24.0 L47.5,24.0 L47.7,24.0 L48.0,24.0 L48.2,24.0 L48.4,24.0 L48.7,24.0 L48.9,24.0 L49.2,24.0 L49.4,24.0 L49.6,24.0 L49.9,24.0 L50.1,24.0 L50.4,24.0 L50.6,24.0 L50.8,24.0 L51.1,24.0 L51.3,25.2 L51.6,28.0 L51.8,32.2 L52.0,37.6 L52.3,43.9 L52.5,51.0 L52.8,58.7 L53.0,66.8 L53.2,75.1 L53.5,83.3 L53.7,91.4 L54.0,99.0 L54.2,106.1 L54.4,112.5 L54.7,118.0 L54.9,122.6 L55.2,126.1 L55.4,128.6 L55.6,130.1 L55.9,130.4 L56.1,129.7 L56.4,128.0 L56.6,125.4 L56.8,121.9 L57.1,117.8 L57.3,113.1 L57.6,107.9 L57.8,102.4 L58.0,96.8 L58.3,91.1 L58.5,85.5 L58.8,80.2 L59.0,75.3 L59.2,70.8 L59.5,66.8 L59.7,63.5 L60.0,60.8 L60.2,58.9 L60.4,57.7 L60.7,57.3 L60.9,57.6 L61.2,58.6 L61.4,60.2 L61.6,62.4 L61.9,65.1 L62.1,68.2 L62.4,71.7 L62.6,75.4 L62.8,79.2 L63.1,83.1 L63.3,86.9 L63.6,90.6 L63.8,94.1 L64.0,97.3 L64.3,100.1 L64.5,102.5 L64.8,104.4 L65.0,105.9 L65.2,106.8 L65.5,107.3 L65.7,107.2 L66.0,106.7 L66.2,105.7 L66.4,104.3 L66.7,102.5 L66.9,100.5 L67.2,98.2 L67.4,95.7 L67.6,93.1 L67.9,90.4 L68.1,87.8 L68.4,85.2 L68.6,82.8 L68.8,80.6 L69.1,78.6 L69.3,76.8 L69.6,75.4 L69.8,74.3 L70.0,73.6 L70.3,73.2 L70.5,73.1 L70.8,73.4 L71.0,74.0 L71.2,74.9 L71.5,76.0 L71.7,77.4 L72.0,78.9 L72.2,80.6 L72.4,82.3 L72.7,84.1 L72.9,85.9 L73.2,87.7 L73.4,89.4 L73.6,91.0 L73.9,92.4 L74.1,93.6 L74.4,94.7 L74.6,95.5 L74.8,96.1 L75.1,96.4 L75.3,96.5 L75.6,96.4 L75.8,96.0 L76.0,95.5 L76.3,94.8 L76.5,93.9 L76.8,92.9 L77.0,91.7 L77.2,90.5 L77.5,89.3 L77.7,88.1 L78.0,86.8 L78.2,85.7 L78.4,84.6 L78.7,83.6 L78.9,82.7 L79.2,81.9 L79.4,81.3 L79.6,80.9 L79.9,80.6 L80.1,80.5 L80.4,80.5 L80.6,80.7 L80.8,81.1 L81.1,81.5 L81.3,82.1 L81.6,82.8 L81.8,83.5 L82.0,84.3 L82.3,85.2 L82.5,86.0 L82.8,86.9 L83.0,87.7 L83.2,88.4 L83.5,89.2 L83.7,89.8 L84.0,90.3 L84.2,90.8 L84.4,91.1 L84.7,91.3 L84.9,91.4 L85.2,91.4 L85.4,91.3 L85.6,91.1 L85.9,90.8 L86.1,90.5 L86.4,90.0 L86.6,89.5 L86.8,89.0 L87.1,88.4 L87.3,87.8 L87.6,87.3 L87.8,86.7 L88.0,86.2 L88.3,85.7 L88.5,85.2 L88.8,84.8 L89.0,84.5 L89.2,84.3 L89.5,84.1 L89.7,84.0 L90.0,84.0 L90.2,84.0 L90.4,84.1 L90.7,84.3 L90.9,84.6 L91.2,84.8 L91.4,85.2 L91.6,85.5 L91.9,85.9 L92.1,86.3 L92.4,86.7 L92.6,87.1 L92.8,87.5 L93.1,87.8 L93.3,88.1 L93.6,88.4 L93.8,88.6 L94.0,88.8 L94.3,89.0 L94.5,89.1 L94.8,89.1 L95.0,89.1 L95.2,89.0 L95.5,88.9 L95.7,88.7 L96.0,88.5 L96.2,88.3 L96.4,88.1 L96.7,87.8 L96.9,87.5 L97.2,87.3 L97.4,87.0 L97.6,86.7 L97.9,86.5 L98.1,86.3 L98.4,86.1 L98.6,85.9 L98.8,85.8 L99.1,85.7 L99.3,85.6 L99.6,85.6 L99.8,85.6 L100.0,85.6 L100.3,85.7 L100.5,85.8 L100.8,85.9 L101.0,86.1 L101.2,86.2 L101.5,86.4 L101.7,86.6 L102.0,86.8 L102.2,86.9 L102.4,87.1 L102.7,87.3 L102.9,87.5 L103.2,87.6 L103.4,87.7 L103.6,87.8 L103.9,87.9 L104.1,87.9 L104.4,88.0 L104.6,88.0 L104.8,88.0 L105.1,87.9 L105.3,87.9 L105.6,87.8 L105.8,87.7 L106.0,87.6 L106.3,87.5 L106.5,87.3 L106.8,87.2 L107.0,87.1 L107.2,86.9 L107.5,86.8 L107.7,86.7 L108.0,86.6 L108.2,86.5 L108.4,86.5 L108.7,86.4 L108.9,86.4 L109.2,86.3 L109.4,86.3 L109.6,86.3 L109.9,86.4 L110.1,86.4 L110.4,86.5 L110.6,86.5 L110.8,86.6 L111.1,86.7 L111.3,86.8 L111.6,86.8 L111.8,86.9 L112.0,87.0 L112.3,87.1 L112.5,87.2 L112.8,87.2 L113.0,87.3 L113.2,87.4 L113.5,87.4 L113.7,87.4 L114.0,87.4 L114.2,87.5 L114.4,87.5 L114.7,87.4 L114.9,87.4 L115.2,87.4 L115.4,87.3 L115.6,87.3 L115.9,87.2 L116.1,87.2 L116.4,87.1 L116.6,87.1 L116.8,87.0 L117.1,87.0 L117.3,86.9 L117.6,86.8 L117.8,86.8 L118.0,86.8 L118.3,86.7 L118.5,86.7 L118.8,86.7 L119.0,86.7 L119.2,86.7 L119.5,86.7 L119.7,86.7 L120.0,86.7 L120.2,86.8 L120.4,86.8 L120.7,86.8 L120.9,86.9 L121.2,86.9 L121.4,86.9 L121.6,87.0 L121.9,87.0 L122.1,87.1 L122.4,87.1 L122.6,87.1 L122.8,87.2 L123.1,87.2 L123.3,87.2 L123.6,87.2 L123.8,87.2 L124.0,87.2 L124.3,87.2 L124.5,87.2 L124.8,87.2 L125.0,87.2" fill="none" stroke-width="2.2" style="stroke:var(--red)"></path></g></svg>
:::

≥3 oscillations · SBP ↑, DBP ↓ (overshoot) · MAP less affected
:::

::: card
::: figure over-damped alt="Over-damped"
Over-damped
<svg viewBox="0 0 206.7 182.9"><g transform="scale(1.59)"><line stroke-dasharray="3 3" style="stroke:var(--line)" x1="5" x2="125" y1="87" y2="87"></line><path d="M5.0,87.0 L5.2,87.0 L5.5,87.0 L5.7,87.0 L6.0,87.0 L6.2,87.0 L6.4,87.0 L6.7,87.0 L6.9,87.0 L7.2,87.0 L7.4,87.0 L7.6,87.0 L7.9,87.0 L8.1,87.0 L8.4,87.0 L8.6,87.0 L8.8,87.0 L9.1,87.0 L9.3,87.0 L9.6,87.0 L9.8,87.0 L10.0,87.0 L10.3,87.0 L10.5,87.0 L10.8,87.0 L11.0,87.0 L11.2,87.0 L11.5,87.0 L11.7,87.0 L12.0,87.0 L12.2,87.0 L12.4,87.0 L12.7,87.0 L12.9,87.0 L13.2,87.0 L13.4,87.0 L13.6,87.0 L13.9,87.0 L14.1,87.0 L14.4,87.0 L14.6,87.0 L14.8,87.0 L15.1,87.0 L15.3,87.0 L15.6,87.0 L15.8,87.0 L16.0,87.0 L16.3,87.0 L16.5,87.0 L16.8,87.0 L17.0,87.0 L17.2,87.0 L17.5,87.0 L17.7,87.0 L18.0,87.0 L18.2,87.0 L18.4,87.0 L18.7,87.0 L18.9,87.0 L19.2,87.0 L19.4,87.0 L19.6,87.0 L19.9,87.0 L20.1,87.0 L20.4,87.0 L20.6,87.0 L20.8,87.0 L21.1,87.0 L21.3,87.0 L21.6,87.0 L21.8,87.0 L22.0,87.0 L22.3,87.0 L22.5,87.0 L22.8,87.0 L23.0,87.0 L23.2,87.0 L23.5,24.0 L23.7,24.0 L24.0,24.0 L24.2,24.0 L24.4,24.0 L24.7,24.0 L24.9,24.0 L25.2,24.0 L25.4,24.0 L25.6,24.0 L25.9,24.0 L26.1,24.0 L26.4,24.0 L26.6,24.0 L26.8,24.0 L27.1,24.0 L27.3,24.0 L27.6,24.0 L27.8,24.0 L28.0,24.0 L28.3,24.0 L28.5,24.0 L28.8,24.0 L29.0,24.0 L29.2,24.0 L29.5,24.0 L29.7,24.0 L30.0,24.0 L30.2,24.0 L30.4,24.0 L30.7,24.0 L30.9,24.0 L31.2,24.0 L31.4,24.0 L31.6,24.0 L31.9,24.0 L32.1,24.0 L32.4,24.0 L32.6,24.0 L32.8,24.0 L33.1,24.0 L33.3,24.0 L33.6,24.0 L33.8,24.0 L34.0,24.0 L34.3,24.0 L34.5,24.0 L34.8,24.0 L35.0,24.0 L35.2,24.0 L35.5,24.0 L35.7,24.0 L36.0,24.0 L36.2,24.0 L36.4,24.0 L36.7,24.0 L36.9,24.0 L37.2,24.0 L37.4,24.0 L37.6,24.0 L37.9,24.0 L38.1,24.0 L38.4,24.0 L38.6,24.0 L38.8,24.0 L39.1,24.0 L39.3,24.0 L39.6,24.0 L39.8,24.0 L40.0,24.0 L40.3,24.0 L40.5,24.0 L40.8,24.0 L41.0,24.0 L41.2,24.0 L41.5,24.0 L41.7,24.0 L42.0,24.0 L42.2,24.0 L42.4,24.0 L42.7,24.0 L42.9,24.0 L43.2,24.0 L43.4,24.0 L43.6,24.0 L43.9,24.0 L44.1,24.0 L44.4,24.0 L44.6,24.0 L44.8,24.0 L45.1,24.0 L45.3,24.0 L45.6,24.0 L45.8,24.0 L46.0,24.0 L46.3,24.0 L46.5,24.0 L46.8,24.0 L47.0,24.0 L47.2,24.0 L47.5,24.0 L47.7,24.0 L48.0,24.0 L48.2,24.0 L48.4,24.0 L48.7,24.0 L48.9,24.0 L49.2,24.0 L49.4,24.0 L49.6,24.0 L49.9,24.0 L50.1,24.0 L50.4,24.0 L50.6,24.0 L50.8,24.0 L51.1,24.0 L51.3,25.0 L51.6,26.4 L51.8,27.8 L52.0,29.2 L52.3,30.6 L52.5,31.9 L52.8,33.1 L53.0,34.4 L53.2,35.6 L53.5,36.8 L53.7,37.9 L54.0,39.1 L54.2,40.2 L54.4,41.3 L54.7,42.3 L54.9,43.4 L55.2,44.4 L55.4,45.4 L55.6,46.3 L55.9,47.3 L56.1,48.2 L56.4,49.1 L56.6,50.0 L56.8,50.8 L57.1,51.6 L57.3,52.5 L57.6,53.3 L57.8,54.0 L58.0,54.8 L58.3,55.6 L58.5,56.3 L58.8,57.0 L59.0,57.7 L59.2,58.4 L59.5,59.0 L59.7,59.7 L60.0,60.3 L60.2,60.9 L60.4,61.5 L60.7,62.1 L60.9,62.7 L61.2,63.3 L61.4,63.8 L61.6,64.3 L61.9,64.9 L62.1,65.4 L62.4,65.9 L62.6,66.4 L62.8,66.8 L63.1,67.3 L63.3,67.8 L63.6,68.2 L63.8,68.6 L64.0,69.1 L64.3,69.5 L64.5,69.9 L64.8,70.3 L65.0,70.7 L65.2,71.0 L65.5,71.4 L65.7,71.8 L66.0,72.1 L66.2,72.5 L66.4,72.8 L66.7,73.1 L66.9,73.5 L67.2,73.8 L67.4,74.1 L67.6,74.4 L67.9,74.7 L68.1,75.0 L68.4,75.2 L68.6,75.5 L68.8,75.8 L69.1,76.0 L69.3,76.3 L69.6,76.5 L69.8,76.8 L70.0,77.0 L70.3,77.2 L70.5,77.5 L70.8,77.7 L71.0,77.9 L71.2,78.1 L71.5,78.3 L71.7,78.5 L72.0,78.7 L72.2,78.9 L72.4,79.1 L72.7,79.3 L72.9,79.5 L73.2,79.6 L73.4,79.8 L73.6,80.0 L73.9,80.1 L74.1,80.3 L74.4,80.4 L74.6,80.6 L74.8,80.7 L75.1,80.9 L75.3,81.0 L75.6,81.2 L75.8,81.3 L76.0,81.4 L76.3,81.6 L76.5,81.7 L76.8,81.8 L77.0,81.9 L77.2,82.0 L77.5,82.2 L77.7,82.3 L78.0,82.4 L78.2,82.5 L78.4,82.6 L78.7,82.7 L78.9,82.8 L79.2,82.9 L79.4,83.0 L79.6,83.1 L79.9,83.2 L80.1,83.3 L80.4,83.3 L80.6,83.4 L80.8,83.5 L81.1,83.6 L81.3,83.7 L81.6,83.8 L81.8,83.8 L82.0,83.9 L82.3,84.0 L82.5,84.0 L82.8,84.1 L83.0,84.2 L83.2,84.2 L83.5,84.3 L83.7,84.4 L84.0,84.4 L84.2,84.5 L84.4,84.5 L84.7,84.6 L84.9,84.7 L85.2,84.7 L85.4,84.8 L85.6,84.8 L85.9,84.9 L86.1,84.9 L86.4,85.0 L86.6,85.0 L86.8,85.1 L87.1,85.1 L87.3,85.1 L87.6,85.2 L87.8,85.2 L88.0,85.3 L88.3,85.3 L88.5,85.4 L88.8,85.4 L89.0,85.4 L89.2,85.5 L89.5,85.5 L89.7,85.5 L90.0,85.6 L90.2,85.6 L90.4,85.6 L90.7,85.7 L90.9,85.7 L91.2,85.7 L91.4,85.8 L91.6,85.8 L91.9,85.8 L92.1,85.8 L92.4,85.9 L92.6,85.9 L92.8,85.9 L93.1,85.9 L93.3,86.0 L93.6,86.0 L93.8,86.0 L94.0,86.0 L94.3,86.1 L94.5,86.1 L94.8,86.1 L95.0,86.1 L95.2,86.1 L95.5,86.2 L95.7,86.2 L96.0,86.2 L96.2,86.2 L96.4,86.2 L96.7,86.3 L96.9,86.3 L97.2,86.3 L97.4,86.3 L97.6,86.3 L97.9,86.3 L98.1,86.4 L98.4,86.4 L98.6,86.4 L98.8,86.4 L99.1,86.4 L99.3,86.4 L99.6,86.4 L99.8,86.5 L100.0,86.5 L100.3,86.5 L100.5,86.5 L100.8,86.5 L101.0,86.5 L101.2,86.5 L101.5,86.5 L101.7,86.5 L102.0,86.6 L102.2,86.6 L102.4,86.6 L102.7,86.6 L102.9,86.6 L103.2,86.6 L103.4,86.6 L103.6,86.6 L103.9,86.6 L104.1,86.6 L104.4,86.6 L104.6,86.7 L104.8,86.7 L105.1,86.7 L105.3,86.7 L105.6,86.7 L105.8,86.7 L106.0,86.7 L106.3,86.7 L106.5,86.7 L106.8,86.7 L107.0,86.7 L107.2,86.7 L107.5,86.7 L107.7,86.7 L108.0,86.8 L108.2,86.8 L108.4,86.8 L108.7,86.8 L108.9,86.8 L109.2,86.8 L109.4,86.8 L109.6,86.8 L109.9,86.8 L110.1,86.8 L110.4,86.8 L110.6,86.8 L110.8,86.8 L111.1,86.8 L111.3,86.8 L111.6,86.8 L111.8,86.8 L112.0,86.8 L112.3,86.8 L112.5,86.8 L112.8,86.8 L113.0,86.8 L113.2,86.9 L113.5,86.9 L113.7,86.9 L114.0,86.9 L114.2,86.9 L114.4,86.9 L114.7,86.9 L114.9,86.9 L115.2,86.9 L115.4,86.9 L115.6,86.9 L115.9,86.9 L116.1,86.9 L116.4,86.9 L116.6,86.9 L116.8,86.9 L117.1,86.9 L117.3,86.9 L117.6,86.9 L117.8,86.9 L118.0,86.9 L118.3,86.9 L118.5,86.9 L118.8,86.9 L119.0,86.9 L119.2,86.9 L119.5,86.9 L119.7,86.9 L120.0,86.9 L120.2,86.9 L120.4,86.9 L120.7,86.9 L120.9,86.9 L121.2,86.9 L121.4,86.9 L121.6,86.9 L121.9,86.9 L122.1,86.9 L122.4,86.9 L122.6,86.9 L122.8,86.9 L123.1,86.9 L123.3,86.9 L123.6,86.9 L123.8,86.9 L124.0,86.9 L124.3,86.9 L124.5,87.0 L124.8,87.0 L125.0,87.0" fill="none" stroke-width="2.2" style="stroke:var(--purple)"></path></g></svg>
:::

no oscillation, slow return · SBP ↓, DBP ↑ · MAP less affected
:::
:::

| Under-damped causes | Over-damped causes |
| --- | --- |
| Excessive tubing length (↓ natural frequency → resonance), multiple stopcocks/connections, tachycardia/hyperdynamic state (higher harmonics), catheter whip | **Air bubbles**, clot at tip, kink, catheter against wall, soft compliant tubing, loose connections, low flush bag pressure, vasospasm |
{: noclass}

- Normal values: SBP 100–140, DBP 60–90, **MAP = DBP + ⅓ PP** (70–105); **PPV <10–12%** (ventilated, sinus rhythm). Target MAP ~65 (60–65 if ≥65 y, SSC 2026).
- Pressure bag 300 mmHg; flush ≈ 3 mL/h; alarm limits set and on.

| Setting | Why |
| --- | --- |
| Bag at 300 mmHg | Stays above arterial pressure, so blood cannot back up and the flush device runs at its rate |
| Level at the reference point | Removes the column of fluid from the reading |
| Zero to air | Removes atmospheric pressure |
{: .fit}

**Under-damping is common**: 92 of 300 cardiac and vascular surgery patients (30.7%). In them invasive SBP was 28.5 mmHg above the cuff (4.1 without resonance), and MAP differed by 7.4 vs 2.3 mmHg.[^7]

**PPV**: in 40 ventilated septic patients a pulse pressure variation of 13% separated fluid responders from non-responders.[^8]

## 5 · Troubleshooting & alarms {#troubleshooting-alarms toc="5 Troubleshooting"}

| Problem | Cause | Fix |
| --- | --- | --- |
| Flattened/damped trace | Air, clot, kink, wrist flexion, catheter on wall, empty pressure bag | Aspirate & flush, de-air, reposition wrist (dorsiflex), re-pressurise; check with fast-flush |
| Spiky trace, very high SBP | Under-damping, catheter whip | Remove extra stopcocks/tubing, shorter stiffer tubing, damping device |
| Sudden change in all values | Transducer height changed, not zeroed | Re-level, re-zero |
| A-line MAP ≪ cuff MAP on high-dose vasopressor | Radial–central gradient (vasoconstriction) | Check level and damping, then consider a femoral line |
| "No pulse"/flat line | Disconnection (haemorrhage!), stopcock closed to patient, occlusion, arrest | Check patient first, then circuit |
| Cold, pale hand | Thrombosis/ischaemia | **Remove catheter immediately**, vascular review |
{: noclass}

**Never flush with a syringe forcefully** (retrograde air/clot to cerebral circulation, esp. axillary/brachial). Label the line clearly to prevent intra-arterial drug injection.
{: .small}

::: grid flow
::: card fs q
Number or trace looks wrong
:::

::: card fs st
Look at the patient and the circuit: pulse, disconnection, bleeding
:::

::: card fs
Re-level, re-zero
:::

::: card fs
Fast-flush test: over-damped, under-damped or optimal?
:::

::: card fs go
Fix the cause; compare MAP with a cuff
:::
:::

**Both studies found a radial to femoral gap; they differ on dose**: in 80 patients with septic shock MAP averaged 81 femoral vs 78 radial, more so on high-dose noradrenaline.[^9] In 71 patients 75.4% of paired readings differed by at least 5 mmHg, but the noradrenaline dose did not determine the gap and the authors judged the sites interchangeable for most.[^10]

## 6 · Complications {#complications toc="6 Complications"}

| Phase · complication | Prevent → manage |
| --- | --- |
| == Insertion |
| Haematoma, bleeding; retroperitoneal haematoma (femoral, high puncture) | Ultrasound; keep the femoral puncture below the inguinal ligament → pressure; image if the femoral patient drops BP or haemoglobin |
| Nerve injury (median with brachial; brachial plexus with axillary) | Ultrasound, avoid repeated blind passes → remove if symptoms |
| == In use |
| **Thrombosis/occlusion** (radial temporary occlusion common; permanent ischaemia <0.1%) · distal ischaemia or necrosis | Small cannula, continuous flush, check the hand → remove, vascular review |
| **Disconnection haemorrhage** | Luer-lock, line visible, pressure alarms on → clamp, press, replace blood |
| **Catheter-related bloodstream infection** (comparable to CVCs per catheter-day; pooled arterial rate 0.96 per 1000 catheter-days[^3]) | Asepsis, closed sampling, daily review → cultures, remove |
| Air or clot embolism (retrograde to brain); inadvertent intra-arterial injection | Gentle flush, label the line, no drugs → stop, aspirate, call for help |
| Iatrogenic anaemia from sampling | Closed blood-sampling system, sample only when needed |
| == Removal and after |
| Pseudoaneurysm, AV fistula, late bleeding | Firm pressure until dry, then check the puncture and pulse → ultrasound, vascular review |
{: .fit}

In a review of 19,617 radial lines, temporary occlusion averaged 19.7% (range 1.5 to 35%) and permanent ischaemia 0.09%; occlusion rose when the cannula stayed beyond 48 to 72 hours.[^2] **Do not change the line on a timer**: the 2022 SHEA/IDSA/APIC strategy advises against routine replacement of arterial or central lines.[^11] Review it daily and remove it when no longer needed.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Accuracy depends on levelling, zeroing, dynamic response; radial under-reads in vasoplegia; PPV invalid with arrhythmia, spontaneous breathing, low Vt, open chest.
- **EVERDAC (Muller, NEJM 2025; n=1010)**: deferring arterial catheterisation (non-invasive first + rescue criteria) **non-inferior** for 28-day mortality (34.3% vs 36.9%); haematoma 1.0% vs 8.2%, but pain or discomfort from the device was commoner without the catheter (13.1% vs 9.0%); only 14.7% of the deferred group had one inserted.[^1] Also noted: more puncture attempts, and uncertainty at very high vasopressor doses (>1 µg/kg/min).
- **SSC 2026**: invasive or non-invasive BP (conditional);[^5] **ESICM 2025**: arterial catheter in shock unresponsive to initial therapy / on vasopressors.[^4]
- **Modified Allen's test** has poor predictive value for ischaemia — not mandatory; use ultrasound and watch the hand. In 203 patients having transradial **coronary** procedures no hand ischaemia occurred whatever the result;[^12] indwelling ICU lines were not studied there.
- Ultrasound-guided radial cannulation ↑ first-pass success and ↓ complications (meta-analyses/Cochrane): in 7 trials of 546 patients, first-attempt success RR 1.55 and haematoma RR 0.17, all at high risk of bias.[^13]

## Examiner traps {#examiner-traps toc="Examiner traps"}

> [!warn]
> - Zeroing ≠ levelling. Zeroing is done to air; levelling is done to the patient.
> - Damping changes SBP and DBP but MAP is relatively preserved.
> - Why is a "Gardner/fast-flush" test needed even if the trace looks fine? Because an under-damped trace looks "good" but overestimates SBP by 10–30 mmHg.

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Why can radial systolic pressure exceed aortic pressure while the mean barely changes?
As the wave travels out it meets narrower, stiffer vessels and reflections. Systolic rises, diastolic falls and the wave narrows. The mean stays nearly constant, which is why vasopressors are titrated to MAP.
:::

::: ask How do you find natural frequency and damping at the bedside?
Fast-flush and release. **Natural frequency** = paper speed ÷ distance between two peaks. **Damping** comes from the ratio of successive amplitudes (Gardner chart).[^6] One or two oscillations is the target.
:::

::: ask The transducer is 20 cm below the right atrium. What does the monitor show?
It reads about **15 mmHg too high** (7.4 mmHg for every 10 cm). Re-level to the phlebostatic axis and re-zero.
:::

::: ask Arterial MAP is 55 and the cuff says 72 on high-dose noradrenaline. What now?
Check the patient and the circuit, then level, zero and fast-flush. If the system is sound, a radial to central gradient is possible; a femoral line settles it. Do not raise the drug on a doubtful number.
:::

::: ask Must you do an Allen test before a radial line?
It predicts ischaemia poorly. The evidence that an abnormal result is harmless comes from coronary procedures, not ICU lines.[^12] Assess the circulation, use ultrasound, and keep looking at the hand.
:::

::: ask Does every patient in shock need an arterial line?
ESICM 2025 advises one for shock not responding to initial therapy or needing vasopressors.[^4] EVERDAC found that starting with a cuff and adding a line by set criteria was non-inferior for 28-day death.[^1]
:::

## References {#refs toc="Refs"}

::: refs
Muller G et al. Deferring arterial catheterization in critically ill patients with shock (EVERDAC). N Engl J Med 2025;393:1875-88. PMID 41159885. [doi:10.1056/NEJMoa2502136](https://doi.org/10.1056/NEJMoa2502136)
Scheer B et al. Complications and risk factors of peripheral arterial catheters. Crit Care 2002;6:199-204. PMID 12133178. [doi:10.1186/cc1489](https://doi.org/10.1186/cc1489)
O'Horo JC et al. Arterial catheters as a source of bloodstream infection: meta-analysis. Crit Care Med 2014;42:1334-9. PMID 24413576. [doi:10.1097/CCM.0000000000000166](https://doi.org/10.1097/CCM.0000000000000166)
Monnet X et al. ESICM guidelines on circulatory shock and hemodynamic monitoring 2025. Intensive Care Med 2025;51:1971-2012. PMID 41236566. [doi:10.1007/s00134-025-08137-z](https://doi.org/10.1007/s00134-025-08137-z)
Prescott HC et al. Surviving Sepsis Campaign adult guidelines 2026. Crit Care Med 2026;54:725-812. PMID 41869847. [doi:10.1097/CCM.0000000000007075](https://doi.org/10.1097/CCM.0000000000007075)
Gardner RM. Direct blood pressure measurement: dynamic response requirements. Anesthesiology 1981;54:227-36. PMID 7469106. [doi:10.1097/00000542-198103000-00010](https://doi.org/10.1097/00000542-198103000-00010)
Romagnoli S et al. Accuracy of invasive arterial pressure monitoring in cardiovascular patients. Crit Care 2014;18:644. PMID 25433536. [doi:10.1186/s13054-014-0644-4](https://doi.org/10.1186/s13054-014-0644-4)
Michard F et al. Respiratory changes in arterial pulse pressure and fluid responsiveness. Am J Respir Crit Care Med 2000;162:134-8. PMID 10903232. [doi:10.1164/ajrccm.162.1.9903035](https://doi.org/10.1164/ajrccm.162.1.9903035)
Bhaskar B et al. Arterial site selection in septic shock on high-dose norepinephrine. Front Med 2022;9:1019752. PMID 36619630. [doi:10.3389/fmed.2022.1019752](https://doi.org/10.3389/fmed.2022.1019752)
Antal O et al. Norepinephrine dose and the femoral-to-radial pressure gradient. Blood Press Monit 2019;24:74-7. PMID 30681421. [doi:10.1097/MBP.0000000000000363](https://doi.org/10.1097/MBP.0000000000000363)
Buetti N et al. Strategies to prevent central line-associated bloodstream infections: 2022 update. Infect Control Hosp Epidemiol 2022;43:553-69. PMID 35437133. [doi:10.1017/ice.2022.87](https://doi.org/10.1017/ice.2022.87)
Valgimigli M et al. Transradial catheterization across the spectrum of Allen test results (RADAR). J Am Coll Cardiol 2014;63:1833-41. PMID 24583305. [doi:10.1016/j.jacc.2013.12.043](https://doi.org/10.1016/j.jacc.2013.12.043)
Gu WJ et al. Ultrasound-guided radial artery catheterization: meta-analysis. Crit Care 2014;18:R93. PMID 24887241. [doi:10.1186/cc13862](https://doi.org/10.1186/cc13862)
:::
