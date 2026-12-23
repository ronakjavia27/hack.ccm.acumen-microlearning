<!-- hcm-bundle: pr-neuro-pbto2 | uid: tjhgp2bz | rev: 2 | dialect: 1 -->
---
title: "Brain tissue oxygen — Licox (PbtO₂)"
h1: "Brain tissue oxygen — Licox (PbtO₂)"
subtitle: "Clark-type polarographic micro-electrode in white matter measures the partial pressure of O₂ in brain interstitial fluid — a balance of O₂ delivery, diffusion and consumption around ~15 mm² of tissue."
system: "Neuromonitoring"
subtopic: "Brain tissue oxygen — Licox (PbtO₂)"
chips: ["A2", "Neuromonitoring"]
footer: "Values are typical adult figures; device models, kits and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 502
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

Normal 25–35 mmHg · treat <20 · <15 ischaemia · <10 severe · run-in 1–2 h
:::

::: card gl2
#### Must-quote

OXY-TC 2023 (no benefit) · BOOST-II (↓ hypoxia burden) · BOOST-3 awaited · SIBICC 2020
:::

::: card gl3
#### Classic trap

A low value in the first hour may be insertion artefact — do an **O₂ challenge** before acting
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

- **Clark electrode**: O₂ diffuses through a membrane and is reduced at a polarised gold/platinum **cathode** (−0.7 V) against a silver **anode** → current ∝ PO₂; needs **temperature correction** (paired temperature probe).
- **Neurovent-PTO** (Raumedic) uses **luminescence quenching** optical sensing — no consumption of O₂, less drift.
- PbtO₂ ≈ CBF × (arterial − venous O₂ tension) — reflects O₂ **diffusion** and delivery, not purely ischaemia; strongly influenced by PaO₂, CPP, Hb.

**Why it falls**: the probe reads the oxygen dissolved in a few cubic millimetres of tissue. That depends on arterial oxygen tension, on blood flow and on how far oxygen must diffuse, so oedema or a low PaO₂ can lower it even when flow is normal. A low value says "look for the cause", not "the brain is ischaemic".

## 2 · Components {#components toc="2 Components"}

- Probe (~0.5 mm diameter, sensing area ~13–15 mm²) · temperature probe · **triple-lumen bolt** (ICP + PbtO₂ + temperature) or tunnelled · Licox monitor / integrated multimodal monitor (e.g., Integra CereLink, Moberg CNS).
- Placement: **diffuse injury** → non-dominant frontal white matter; **focal lesion / SAH** → penumbra or territory at risk of vasospasm (not into contusion or infarct). Confirm position on **CT** after insertion.

| Part | What it does |
| --- | --- |
| Oxygen sensor | Measures tissue PO₂ near the tip |
| Temperature probe | Corrects the reading for brain temperature |
| Triple-lumen bolt | Holds ICP, oxygen and temperature probes |
| Monitor | Displays the value and its trend |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### Indications

- Severe TBI requiring ICP monitoring (adjunct; SIBICC 2020 algorithm)
- Poor-grade SAH (detect delayed cerebral ischaemia)
- Guide CPP, PaO₂, Hb, ventilation (hyperventilation safety), sedation
- Individualised CPP/autoregulation assessment
:::

::: card
#### Contraindications

- Coagulopathy (as ICP probes)
- Local infection
- Lack of expertise/protocol to act on values
- Probe position in infarcted/contused tissue gives misleading values
:::
:::

| Indication | Why |
| --- | --- |
| **Severe TBI with ICP monitor** | Finds hypoxia that ICP and CPP miss |
| Poor-grade SAH | Sedation hides delayed ischaemia |
| Hyperventilation in use | Shows the price paid in flow |
{: .fit}

| Contraindication | Why |
| --- | --- |
| Coagulopathy, local infection | Haematoma, spread of infection |
| No protocol to act | A number that changes nothing adds only risk |
| Infarcted or contused target | Reads dead tissue |
{: .fit}

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| PbtO₂ (mmHg) | Meaning |
| --- | --- |
| 25–35 | Normal |
| **<20** | Brain hypoxia — treatment threshold (BTF/SIBICC); SIBICC uses 20, the BTF 3rd edition figure was 15 |
| <15 | Ischaemic risk; associated with poor outcome |
| <10 (esp. >15–30 min) | Severe hypoxia, high mortality |
{: noclass}

**O₂ challenge test** (validation): FiO₂ 1.0 for 2–5 min → PbtO₂ should rise (often ×2–3). No rise = probe in non-viable tissue/fault.
{: .small}

| SIBICC 2020 type | ICP | PbtO₂ | Approach |
| --- | --- | --- | --- |
| **A** | Normal | Normal | Continue tier 0; consider weaning |
| **B** | High | Normal | ICP tiers; mild hyperventilation tolerated if PbtO₂ remains ≥20 |
| **C** | Normal | Low | Raise CPP, PaO₂ (FiO₂/PEEP), Hb (consider), PaCO₂ to upper normal, reduce O₂ demand (sedation, fever, seizures) |
| **D** | High | Low | Treat both; ICP first, avoid hyperventilation; escalate early |
{: noclass}

Type letters follow the SIBICC paper: A both normal, B high ICP, C low PbtO₂, D both.[^1]

| Setting | Why |
| --- | --- |
| Wait 1–2 h after insertion | Local trauma depresses early readings |
| O₂ challenge | Proves the probe can respond |
| Note FiO₂ and Hb with each value | Both move the reading |
| CT after insertion | A value means nothing without its location |
{: .fit}

SIBICC adds a transfusion step at its highest tier for type C (consider one unit when PbtO₂ is below 20 and haemoglobin below 9 g/dL), and at the first tier of type D it advises against any hyperventilation.[^1]

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

::: grid flow
::: card fs q
PbtO₂ <20 mmHg
:::

::: card fs
\1. Is it real? **Run-in >1 h**, CT position, O₂ challenge response, temperature probe connected
:::

::: card fs
\2. Systemic: SpO₂/PaO₂, Hb, MAP/CPP, PaCO₂ (hypocapnia → vasoconstriction)
:::

::: card fs
\3. Brain: ICP high? seizures (EEG)? fever? shivering? vasospasm (TCD)?
:::

::: card fs go
Act: ↑ CPP (fluid/vasopressor, check autoregulation) → ↑ FiO₂/PEEP → normalise PaCO₂ → sedation/temperature → consider transfusion (TRAIN)[^2]
:::
:::

| Cause | Action |
| --- | --- |
| == Low value in the first hour |
| Insertion microtrauma | Wait out the run-in, then repeat |
| == No rise on O₂ challenge |
| Probe in clot, contusion or faulty | Check position on CT; replace |
| == Flat or erratic trace |
| Dislodged or fractured probe, cable | Check connections, image |
| == No temperature value |
| Temperature probe disconnected | Reconnect or enter temperature by hand |
| == Normal value, patient worse |
| Injury is away from the probe | Examine, CT, other monitors |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

| Phase · complication | Prevent → manage |
| --- | --- |
| == Insertion |
| **Haemorrhage** (probe-related haematoma; more with dual monitoring in OXY-TC) | Correct coagulation → CT, neurosurgeon |
| Misplacement into lesion → falsely low values | Choose the target on CT → confirm position on CT |
| == In use |
| Infection | Sterile bolt care → remove if not needed |
| **Probe dislodgement/fracture** | Secure and label at every move → replace |
| Drift | Check against O₂ challenge and clinical picture |
| Harm from over-treatment (fluids, vasopressors → ARDS) | Set limits, reassess each step |
| == Removal |
| Tract bleed, retained fragment | Check coagulation → inspect probe tip, CT |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- **Focal** measurement (~15 mm²) — may miss ischaemia elsewhere; needs a run-in; invasive; cost.
- **BOOST-II** (Okonkwo, CCM 2017; phase 2, n=119): PbtO₂ + ICP protocol ↓ brain hypoxia burden, trend to better outcome.[^3]
- **OXY-TC** (Payen, Lancet Neurol 2023; n=318): no difference in poor 6-month GOSE (52% vs 51%).[^4]
- **BOOST-3**: phase 3 US trial — enrolment closed; results pending.
- **SIBICC 2020** (Chesnut, ICM 2020): consensus algorithm integrating ICP and PbtO₂ (types A–D).

| Study | What it showed |
| --- | --- |
| BOOST-II 2017, 119 | Time with brain hypoxia 0.45 → 0.16; not powered for outcome[^3] |
| OXY-TC 2023, 318 | No outcome gain; catheter haematoma 4% vs none, dysfunction 8% vs 1%[^4] |
| TRAIN 2024 | Acute brain injury: Hb trigger 9 beat 7 g/dL (bad outcome 62.6% vs 72.6%)[^2] |
| HEMOTION 2024 | TBI only: liberal strategy not significantly better (68.4% vs 73.5%)[^5] |
{: .fit}

- **Guideline position**: SIBICC gives a consensus protocol for combined ICP and PbtO₂ monitoring; it is expert opinion, not proof of benefit.[^1]

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask PbtO₂ is 12 an hour after insertion. What do you do?
Do not treat yet: check position on CT, temperature input and run-in time, then do an oxygen challenge. Treat if it stays low and the probe responds.
:::

::: ask What does the oxygen challenge tell you?
That the probe is working and in viable tissue: the value should rise clearly on FiO₂ 1.0. It does not show that the brain is well perfused.
:::

::: ask ICP 15, PbtO₂ 14. Which SIBICC type and what next?
Type C, hypoxia with normal ICP: raise CPP, oxygenation and keep PaCO₂ to upper normal, cut oxygen demand, then consider haemoglobin.[^1]
:::

::: ask Does adding PbtO₂ improve outcome?
Not shown. It reduced hypoxia time in a phase II trial,[^3] but a larger randomised trial found no gain at 6 months and more catheter problems.[^4]
:::

::: ask Why is a normal value not reassuring on its own?
It samples a tiny volume. Ischaemia in another territory is invisible to it.
:::

::: ask What haemoglobin would you target?
Recent randomised data differ: TRAIN favoured a 9 g/dL trigger in acute brain injury,[^2] while HEMOTION in TBI found no significant difference.[^5]
:::

## References {#refs toc="Refs"}

::: refs
Chesnut R, Aguilera S, Buki A, et al. A management algorithm for adult patients with both brain oxygen and intracranial pressure monitoring: SIBICC. Intensive Care Med 2020;46:919-29. PMID 31965267. [doi:10.1007/s00134-019-05900-x](https://doi.org/10.1007/s00134-019-05900-x)
Taccone FS, et al. Restrictive vs liberal transfusion strategy in patients with acute brain injury (TRAIN). JAMA 2024;332:1623-33. PMID 39382241. [doi:10.1001/jama.2024.20424](https://doi.org/10.1001/jama.2024.20424)
Okonkwo DO, Shutter LA, Moore C, et al. Brain oxygen optimization in severe traumatic brain injury phase-II. Crit Care Med 2017;45:1907-14. PMID 29028696. [doi:10.1097/CCM.0000000000002619](https://doi.org/10.1097/CCM.0000000000002619)
Payen JF, Launey Y, Chabanne R, et al. Intracranial pressure monitoring with and without brain tissue oxygen monitoring (OXY-TC). Lancet Neurol 2023;22:1005-14. PMID 37863590. [doi:10.1016/S1474-4422(23)00290-9](https://doi.org/10.1016/S1474-4422%2823%2900290-9)
Turgeon AF, et al. Liberal or restrictive transfusion strategy in patients with traumatic brain injury (HEMOTION). N Engl J Med 2024;391:722-35. PMID 38869931. [doi:10.1056/NEJMoa2404360](https://doi.org/10.1056/NEJMoa2404360)
:::
