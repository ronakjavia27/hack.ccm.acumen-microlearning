<!-- hcm-bundle: pr-neuro-pbto2 | uid: tjhgp2bz | rev: 0 | dialect: 1 -->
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

## 2 · Components {#components toc="2 Components"}

- Probe (~0.5 mm diameter, sensing area ~13–15 mm²) · temperature probe · **triple-lumen bolt** (ICP + PbtO₂ + temperature) or tunnelled · Licox monitor / integrated multimodal monitor (e.g., Integra CereLink, Moberg CNS).
- Placement: **diffuse injury** → non-dominant frontal white matter; **focal lesion / SAH** → penumbra or territory at risk of vasospasm (not into contusion or infarct). Confirm position on **CT** after insertion.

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

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| PbtO₂ (mmHg) | Meaning |
| --- | --- |
| 25–35 | Normal |
| **<20** | Brain hypoxia — treatment threshold (BTF/SIBICC) |
| <15 | Ischaemic risk; associated with poor outcome |
| <10 (esp. >15–30 min) | Severe hypoxia, high mortality |
{: noclass}

**O₂ challenge test** (validation): FiO₂ 1.0 for 2–5 min → PbtO₂ should rise (often ×2–3). No rise = probe in non-viable tissue/fault.
{: .small}

| SIBICC 2020 type | ICP | PbtO₂ | Approach |
| --- | --- | --- | --- |
| **A** | Normal | Low | Raise CPP, PaO₂ (FiO₂/PEEP), Hb (consider), PaCO₂ to upper normal, reduce O₂ demand (sedation, fever, seizures) |
| **B** | High | Normal | ICP tiers; mild hyperventilation tolerated if PbtO₂ remains ≥20 |
| **C** | High | Low | Treat both; ICP first, avoid hyperventilation; escalate early |
| **D** | Normal | Normal | Continue tier 0; consider weaning |
{: noclass}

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
Act: ↑ CPP (fluid/vasopressor, check autoregulation) → ↑ FiO₂/PEEP → normalise PaCO₂ → sedation/temperature → consider transfusion (TRAIN)
:::
:::

## 6 · Complications {#complications toc="6 Complications"}

- Haemorrhage (probe-related haematoma; more with dual monitoring in OXY-TC) · infection · **probe dislodgement/fracture** · drift · misplacement into lesion → falsely low values · therapeutic harm from over-treatment (fluids, vasopressors → ARDS).

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- **Focal** measurement (~15 mm²) — may miss ischaemia elsewhere; needs a run-in; invasive; cost.
- **BOOST-II** (Okonkwo, CCM 2017; phase 2, n=119): PbtO₂ + ICP protocol ↓ brain hypoxia burden, trend to better outcome.
- **OXY-TC** (Payen, Lancet Neurol 2023; n=318): no difference in poor 6-month GOSE (52% vs 51%).
- **BOOST-3**: phase 3 US trial — enrolment closed; results pending.
- **SIBICC 2020** (Chesnut, ICM 2020): consensus algorithm integrating ICP and PbtO₂ (types A–D).
