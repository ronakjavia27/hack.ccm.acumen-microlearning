<!-- hcm-bundle: pr-mon-pump | uid: 7gpdz26e | rev: 1 | dialect: 1 -->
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

**Why low rates are the risky ones**: at 1 mL/h the mechanism takes a long time to take up slack and to build pressure, so both the start of delivery and an occlusion alarm are late.

**Why siphonage happens**: a syringe held above the patient has a pressure head; if the plunger is not held or the barrel is cracked, gravity empties it regardless of the motor.

## 2 · Components {#components toc="2 Components"}

- Syringe driver: syringe clamp and size sensor, plunger flange holder, leadscrew, occlusion pressure sensor, keypad/display, battery, anti-siphon/Luer-lock compatible sets.
- Volumetric: door with pumping mechanism, set-specific giving set, sensors (air, pressure, door), drip sensor (older), battery.
- Accessories: anti-siphon valves, non-return valves on multi-lumen lines, low-compliance extension lines.

| Part | What it does |
| --- | --- |
| Clamp and size sensor | Identifies the syringe, so ml moved per turn is right |
| Flange holder | Stops the plunger moving on its own |
| Leadscrew | Turns motor rotation into plunger travel |
| Pressure sensor | Raises the occlusion alarm |
| Air sensor, door (volumetric) | Stop flow for air or an open set |
| Anti-siphon / non-return valve | Stops free flow and backflow into another line |
{: .fit}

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

::: grid flow
::: card fs hd
Which pump?
:::

::: card fs q
Potent drug at a low rate?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs
Syringe driver with drug library
:::
:::

::: card
[NO]{.lab}

::: card fs
Volumetric pump; rapid infuser if resuscitating
:::
:::
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

- Use the **drug library**, correct concentration and weight; independent double-check for high-risk drugs (insulin, heparin, opioids, vasopressors, potassium).
- Occlusion pressure limit set low enough to alarm early (time to alarm ↑ at low rates and with large syringes).
- Pump at heart level; Luer-lock syringes; anti-siphon valve; label line and drug; dedicated lumen for vasopressors, nothing flushed through it.
- **Vasopressor syringe change**: "double-pumping"/piggyback technique — start new syringe before stopping old, or automatic pump-to-pump transition, to avoid hypotension.

| Setting | Why |
| --- | --- |
| Drug library | Dose limits catch a programming error before it runs |
| Occlusion limit low | Reached sooner, so earlier alarm; too low gives false alarms |
| Pump at heart level | A height change shifts the pressure on the column: bolus or pause |
| Overlap vasopressor syringes | Drug effect wears off within minutes, so a gap drops pressure |
| Children | Weight-based dose and low rates: check weight and concentration twice |
{: .fit}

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

::: grid flow
::: card fs hd
Downstream occlusion alarm on a vasopressor
:::

::: card fs
Check the patient and pressure first
:::

::: card fs
Disconnect or open to let trapped pressure out, not into the patient
:::

::: card fs go
Fix the kink or cannula, restart, watch for hypotension or surge
:::
:::

## 6 · Complications {#complications toc="6 Complications"}

- **Medication errors** (10-fold dosing, wrong drug/concentration) · free-flow/siphonage bolus · interruption of vasoactive drugs · air embolism · extravasation (pump keeps infusing into tissue) · electrical/battery failure during transport · infection from line manipulation.

| Phase · complication | Prevent → manage |
| --- | --- |
| == Setting up |
| Wrong drug, dose or weight | Library, independent check → stop, treat effect |
| Air in line | Prime fully → clamp, remove |
| == Running |
| Siphonage or occlusion bolus | Anti-siphon valve, heart level → support, review line |
| Interrupted vasopressor | Early replacement, piggyback → resume, treat hypotension |
| Extravasation | Check site → stop, aspirate, specific antidote |
| == Stopping |
| Residual drug flushed from the lumen | Aspirate before flushing → monitor |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- Pumps do not detect infiltration or wrong drug; alarm fatigue; libraries need maintenance.
- **Rothschild** (CCM 2005): smart pumps did not significantly reduce serious medication errors (frequent overrides/bypass).[^1]
- **Schnock** (BMJ Qual Saf 2017): errors found in ~60% of IV administrations despite smart pumps[^2] — mostly from not using drug library or wrong documentation.
- ISMP guidelines on smart-pump use and interoperability; IEC 60601-2-24 standard.

| Study | What it showed |
| --- | --- |
| Rothschild 2005, cardiac surgical ICU[^1] | Serious errors 2.03 vs 2.41 per 100 patient-pump-days, support off vs on (NS); library bypassed in 25% |
| Schnock 2017, 1164 observed infusions[^2] | 60% had at least one error, mostly policy breaches; few potentially harmful |
{: .fit}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Why can a syringe driver deliver nothing for a while after you press start?
Slack between the driver and plunger and compliance of syringe and line must be taken up first. Prime with the pump before connecting.
:::

::: ask What delays an occlusion alarm?
Low rate, large syringe, long compliant line and a high pressure limit.
:::

::: ask How do you change a noradrenaline syringe without a dip?
Start the new syringe in parallel before the old one finishes, then wean the old one, or use a pump pair with automated changeover.
:::

::: ask Soft limit versus hard limit?
A soft limit can be overridden with confirmation; a hard limit cannot be overridden at the bedside, so the dose must be changed.
:::

::: ask Do smart pumps eliminate drug errors?
No. One controlled trial found no measurable fall in serious errors, in part because the safety software was often bypassed.[^1]
:::

::: ask Does the pump detect extravasation?
No. It may keep infusing into tissue at low pressure. Inspect the site.
:::

## References {#refs toc="Refs"}

::: refs
Rothschild JM, Keohane CA, Cook EF, et al. A controlled trial of smart infusion pumps to improve medication safety in critically ill patients. Crit Care Med 2005;33:533-40. PMID 15753744. [doi:10.1097/01.ccm.0000155912.73313.cd](https://doi.org/10.1097/01.ccm.0000155912.73313.cd)
Schnock KO, Dykes PC, Albert J, et al. The frequency of intravenous medication administration errors related to smart infusion pumps: a multihospital observational study. BMJ Qual Saf 2017;26:131-40. PMID 26908900. [doi:10.1136/bmjqs-2015-004465](https://doi.org/10.1136/bmjqs-2015-004465)
:::
