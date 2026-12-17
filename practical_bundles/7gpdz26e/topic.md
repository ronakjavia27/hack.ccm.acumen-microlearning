<!-- hcm-bundle: pr-mon-pump | uid: 7gpdz26e | rev: 0 | dialect: 1 -->
---
title: "Syringe drivers and volumetric infusion pumps (smart pumps)"
h1: "Syringe drivers and volumetric infusion pumps (smart pumps)"
subtitle: "Syringe drivers push a plunger with a leadscrew for small, precise, low-rate infusions; volumetric pumps use peristaltic or cassette mechanisms for larger volumes. Smart pumps add drug libraries with dose limits."
system: "Infusion, Feeding & Warming Devices"
subtopic: "Syringe drivers and volumetric infusion pumps (smart pumps)"
chips: ["C1", "Infusion, Feeding & Warming Devices"]
footer: "Values are typical adult figures; device models, reagents and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 1001
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Syringe accuracy ±2–3% · volumetric ±5% · low rates take longest to alarm for occlusion
:::

::: card gl2
#### Must-quote

Rothschild CCM 2005 (smart pumps) · Schnock BMJ Qual Saf 2017 · IEC 60601-2-24
:::

::: card gl3
#### Classic trap

Raising a syringe above the patient with a cracked seal → **siphonage**; releasing an occlusion → bolus
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

::: grid g2
::: card
#### Syringe driver

- Stepper motor → **leadscrew** → plunger driver; rate set in mL/h or dose/kg/min.
- Accurate at low rates (0.1 mL/h); syringe size and brand recognised for correct calibration.
- **Start-up delay** from mechanical slack and syringe compliance → prime/purge before connecting.
:::

::: card
#### Volumetric pump

- **Linear peristaltic** fingers or **cassette/piston** displace fixed volumes from a giving set.
- Upstream and downstream pressure sensors, ultrasonic **air-in-line** detector, anti-free-flow clamp.
- Suited to larger volumes (fluids, antibiotics, TPN).
:::
:::

**Smart pumps / DERS**: drug library with concentration, units, **soft limits** (override with confirmation) and **hard limits** (cannot exceed); event logs; integration with electronic records (auto-programming).
{: .small}

## 2 · Components {#components toc="2 Components"}

- Syringe driver: syringe clamp and size sensor, plunger flange holder, leadscrew, occlusion pressure sensor, keypad/display, battery, anti-siphon/Luer-lock compatible sets.
- Volumetric: door with pumping mechanism, set-specific giving set, sensors (air, pressure, door), drip sensor (older), battery.
- Accessories: anti-siphon valves, non-return valves on multi-lumen lines, low-compliance extension lines.

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Syringe driver: vasopressors, inotropes, sedatives, insulin, heparin, potassium (concentrated), PCA
- Volumetric: maintenance fluids, intermittent antibiotics, TPN, blood (approved sets)
:::

::: card
#### Not suitable

- Rapid resuscitation volumes (use rapid infuser/pressure bag)
- Non-compatible syringes/sets (calibration error)
- Enteral feeds via IV pumps (misconnection risk — use enteral pump/ENFit)
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Use the **drug library**, correct concentration and weight; independent double-check for high-risk drugs (insulin, heparin, opioids, vasopressors, potassium).
- Occlusion pressure limit set low enough to alarm early (time to alarm ↑ at low rates and with large syringes).
- Pump at heart level; Luer-lock syringes; anti-siphon valve; label line and drug; dedicated lumen for vasopressors, nothing flushed through it.
- **Vasopressor syringe change**: "double-pumping"/piggyback technique — start new syringe before stopping old, or automatic pump-to-pump transition, to avoid hypotension.

## 5 · Troubleshooting & alarms {#troubleshooting-alarms toc="5 Troubleshooting"}

| Alarm / problem | Cause | Action |
| --- | --- | --- |
| **Occlusion (downstream)** | Clamped/kinked line, closed tap, blocked cannula | Find cause; **relieve pressure before reopening** (avoid bolus) |
| Upstream occlusion | Clamped bag line, empty bag | Open clamp, change bag |
| Air-in-line | Air bubble in set | Remove air per protocol |
| Near empty / end of infusion | Syringe/bag running out | Prepare replacement early (vasopressors!) |
| Hypotension after syringe change | Start-up delay, interruption | Prime new syringe, piggyback changeover |
| Unexpected bolus | Siphonage, pump raised, released occlusion, flush through drug line | Anti-siphon valve, check height, separate lumens |
| Wrong dose | Programming error (decimal, units, weight) | Drug library, double-check, smart-pump limits |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

- **Medication errors** (10-fold dosing, wrong drug/concentration) · free-flow/siphonage bolus · interruption of vasoactive drugs · air embolism · extravasation (pump keeps infusing into tissue) · electrical/battery failure during transport · infection from line manipulation.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Pumps do not detect infiltration or wrong drug; alarm fatigue; libraries need maintenance.
- **Rothschild** (CCM 2005): smart pumps did not significantly reduce serious medication errors (frequent overrides/bypass).
- **Schnock** (BMJ Qual Saf 2017): errors found in ~60% of IV administrations despite smart pumps — mostly from not using drug library or wrong documentation.
- ISMP guidelines on smart-pump use and interoperability; IEC 60601-2-24 standard.
