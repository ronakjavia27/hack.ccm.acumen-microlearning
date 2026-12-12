<!-- hcm-bundle: transcranial-doppler-transcranial-doppler-icu | uid: 67qs5v4d | rev: 0 | dialect: 1 -->
---
title: "Transcranial Doppler in the ICU — windows, indices, vasospasm, ICP and brain death"
h1: "🔊 Transcranial Doppler in the ICU"
subtitle: "Neurocritical care · windows, technique, indices, vasospasm, ICP trends, brain death and pitfalls"
system: "Neurology"
subtopic: "Transcranial Doppler"
chips: ["Acoustic windows", "MFV, PI, RI", "SAH vasospasm", "ICP clues", "Pitfalls"]
footer: "Sources: repository theory note; STOP trials; Bellner 2004; AAN/AAP/CNS/SCCM brain death guideline 2023 · Educational summary, verify against current local protocols."
template: "v1"
date_added: "2026-12-09"
---

## Basics {#basic}

Transcranial Doppler (TCD) is a non-invasive bedside ultrasound method that measures blood flow **velocity** in the large basal intracranial arteries. It uses the Doppler effect: the frequency shift of ultrasound reflected from moving red cells is proportional to velocity.

::: grid g2
::: card green
#### Measures

- Flow velocity (cm/s) in basal arteries
- Waveform shape (pulsatility, resistance)
- Derived indices: MFV, PI, RI
:::

::: card red
#### Does not measure directly

- CBF in mL/100 g/min
- Absolute ICP
- Focal parenchymal disease (needs CT or MRI)
:::
:::

**Advantages:** bedside, repeatable, real time, no radiation, useful when CT or MRI is not possible.

## Acoustic windows {#win toc="Windows"}

| Window | Location | Vessels | Notes |
| --- | --- | --- | --- |
| Transtemporal | Above zygomatic arch, between eye and ear | MCA (main target), ACA, PCA, terminal ICA | Most important in ICU |
| Transorbital | Through closed eyelid with gel, probe directed posteriorly | Ophthalmic artery, ICA siphon | Use low power to protect the eye |
| Transforaminal (suboccipital) | Below occiput, behind foramen magnum | Vertebral and basilar arteries | Head neutral or slightly flexed |
| Submandibular | Below angle of mandible | Distal extracranial ICA | Used for the Lindegaard ratio |

## Technique {#tech}

::: grid g2
::: card teal
#### Setup

- Supine, head of bed 30–45° if tolerated.
- 1–5 MHz phased array or dedicated TCD probe.
- Pulsed-wave Doppler for velocities; colour (TCCD) if available.
- Colour Nyquist about 20 cm/s; sample gate 4–8 mm.
:::

::: card blue
#### MCA (core skill)

- Probe on temporal bone, marker toward the nose.
- MCA flows toward the probe (red). Depth 35–65 mm; M1 about 50–60 mm.
- Record 2–3 stable cardiac cycles; measure PSV, EDV, MFV.
:::
:::

| Vessel | Depth | Flow direction |
| --- | --- | --- |
| MCA | 35–65 mm (M1 about 50–60) | Toward probe |
| ACA | 60–75 mm | Away from probe |
| PCA | 55–70 mm | Variable |
| Ophthalmic artery | 40–60 mm | Reversal suggests severe ICA disease |
| Vertebral artery | 60–80 mm | Away from probe |
| Basilar artery | 80–100+ mm | Away from probe |

**Document** for each vessel: side, name, depth, direction, PSV, EDV, MFV, PI, RI and waveform description; save the highest velocity at each site.

## Waveform and indices {#idx toc="Indices"}

A normal MCA waveform is low resistance: rapid systolic upstroke and continuous forward diastolic flow.

::: formula
MFV = (PSV + 2 × EDV) / 3
:::

::: formula
PI (Gosling) = (PSV − EDV) / MFV
:::

::: formula
RI (Pourcelot) = (PSV − EDV) / PSV
:::

::: formula
S/D = PSV / EDV
:::

| Index | Meaning | Typical adult MCA |
| --- | --- | --- |
| MFV | Main index for vasospasm, stenosis, hyperemia | About 55–70 cm/s |
| PI | Distal resistance and intracranial compliance | About 0.6–1.1 |
| RI | Distal resistance | About 0.5–0.7 |

Ranges depend on age, CO₂, hematocrit and machine.
{: .small}

## ICU indications {#ind toc="Indications"}

::: grid g2
::: card purple
#### SAH vasospasm

::: kv
- MCA MFV >120 cm/s: vasospasm
- >200 cm/s: severe
- Lindegaard >3 likely; >6 severe
:::

- Typical window day 3–14, peak about day 7.
- Daily or twice-daily TCD in high-risk aSAH.
- Triggers CTA or DSA and escalation (BP augmentation, endovascular).
- Lindegaard ratio = MCA MFV / extracranial ICA MFV; separates vasospasm from hyperemia.
:::

::: card orange
#### ICP and compliance

- Raised ICP lowers CPP, raises distal resistance, blunts diastolic flow, raises PI.
- PI above about 1.2–1.4 often goes with raised ICP.
- Severe: systolic spikes, oscillating flow, then no flow.
- A sudden PI rise or loss of diastolic flow suggests an ICP crisis.
- Use as a trend, not an absolute ICP.
:::

::: card red
#### Brain death (ancillary)

- Sequence: high PI with low EDV, then oscillating (to-and-fro) flow, then short systolic spikes, then no signal.
- Examine bilateral MCA, ACA, VA and BA with good windows.
- Needs stable hemodynamics; severe hypotension or heavy vasopressors can mimic arrest.
- Follow local legal and clinical criteria.
:::

::: card teal
#### Stroke and large-vessel disease

- Stenosis: focal velocity rise (about >120–140 cm/s by vessel) with turbulence.
- Occlusion: absent or reduced flow; collaterals such as reversed ophthalmic flow.
- Monitors recanalisation and re-occlusion after thrombolysis or thrombectomy.
:::

::: card blue
#### TBI

- Vasospasm, ICP trends via PI, hyperemia versus ischemia.
- Informs CPP targets and hyperventilation decisions.
:::

::: card green
#### Other

- **Sickle cell (mainly children):** MCA MFV >200 cm/s means high stroke risk; guides transfusion.
- **Peri-operative and ECMO:** carotid surgery, CPB, flow changes; detect microemboli (HITS).
- **Right-to-left shunt:** IV agitated saline bubbles appear in the MCA as HITS.
:::
:::

> [!info] **Added:** in the STOP trials the sickle cell threshold is a time-averaged mean of maximum velocity of 200 cm/s or more (high risk), with 170–199 cm/s as conditional. A published regression links ICP to PI (about ICP ≈ 10.9 × PI − 1.3, Bellner 2004) but with wide error, so do not use it as a substitute for invasive monitoring.

> [!warn] **Verify:** the 2023 AAN/AAP/CNS/SCCM adult brain death guideline limits accepted ancillary tests, and TCD is not among them. Check your national and local criteria before using TCD for brain death.

## Limitations and pitfalls {#lim toc="Limits"}

| Problem | Detail |
| --- | --- |
| Operator dependence | Needs anatomy knowledge and good angle; vessels may be misidentified. |
| Window failure | About 10–20% of adults (older, female, some ethnicities) have poor or absent temporal windows. |
| Indirect | Velocity, not flow or ICP; velocity changes with diameter and systemic factors. |
| PaCO₂ | Hypercapnia raises velocity; hypocapnia lowers it. |
| Hematocrit and hemodynamics | Anemia raises velocity; MAP, cardiac output and arrhythmias matter. |
| Resolution | Large basal arteries only; small distal vessels and AVMs are not assessable. |
| Brain death | Severe hypotension or high-dose vasopressors can mimic circulatory arrest. |

> [!pearl] **Pearl:** TCD supports CT, MRI and invasive ICP monitoring; it does not replace them.

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::

