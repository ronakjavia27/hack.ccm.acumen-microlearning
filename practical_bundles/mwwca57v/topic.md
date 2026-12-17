<!-- hcm-bundle: pr-neuro-eeg | uid: mwwca57v | rev: 0 | dialect: 1 -->
---
title: "BIS and continuous EEG (cEEG)"
h1: "BIS and continuous EEG (cEEG)"
subtitle: "BIS = processed frontal EEG number (0–100) for hypnotic depth. cEEG = full 10–20 montage with video, read by a neurophysiologist — the only way to detect non-convulsive seizures."
system: "Neuromonitoring"
subtopic: "BIS and continuous EEG (cEEG)"
chips: ["A5", "Neuromonitoring"]
footer: "Values are typical adult figures; device models, kits and local protocols differ — check the device in hand and your unit's policy. For revision only."
kind: "practical"
order: 505
---

## At a glance {#glance toc="Glance"}

::: grid glance
::: card gl1
#### Key numbers

BIS 40–60 GA · <40 deep · burst suppression ~10–20 · cEEG ≥24 h (≥48 h comatose)
:::

::: card gl2
#### Must-quote

B-Aware 2004 · BAG-RECALL 2011 · CERTA 2020 · ACNS 2021 terminology
:::

::: card gl3
#### Classic trap

BIS cannot detect seizures; EMG and NMB change BIS falsely
:::
:::

## 1 · Working principle {#working-principle toc="1 Working principle"}

::: grid g2
::: card
#### BIS

- Frontal EEG processed by a proprietary algorithm combining **bispectral analysis** (phase coupling), **beta ratio**, **SynchFastSlow** and **burst suppression ratio** → dimensionless 0–100.
- Also displays **SQI**, **EMG**, **SR** (suppression ratio), raw EEG, density spectral array.
- Similar: SedLine (PSI 25–50), Entropy (state/response entropy).
:::

::: card
#### cEEG

- Scalp electrodes (10–20 system, 19–21 electrodes) record cortical post-synaptic potentials; time-locked video.
- **Quantitative EEG** trends (compressed spectral array, amplitude-integrated EEG, rhythmicity, asymmetry, alpha/delta ratio) speed review of 24-h recordings.
- Rapid reduced-montage headsets (e.g., Ceribell) allow EEG within minutes.
:::
:::

## 2 · Components {#components toc="2 Components"}

- **BIS**: single-use 4-electrode forehead sensor, digital signal converter, monitor.
- **cEEG**: electrodes (cup/collodion, subdermal needle, CT/MRI-compatible), headbox/amplifier, video camera, acquisition computer, networked review, qEEG software, trained technologist and reader.

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### BIS — uses

- Avoid awareness under GA/TIVA with NMB
- ICU: sedation depth when paralysed (ARDS, ECMO, TTM)
- Titrate barbiturate/propofol coma to burst suppression (SR)

#### cEEG — indications (ACNS 2015 consensus)

- Persistent altered consciousness after convulsive SE or clinical seizures
- Acute supratentorial injury with altered mental status (TBI, SAH, ICH)
- Unexplained/fluctuating encephalopathy
- Periodic discharges on routine EEG
- Paralysed patients at seizure risk (ECMO, TTM)
- Paroxysmal events; titrating therapy in refractory SE; ischaemia detection in SAH; post-arrest prognostication
:::

::: card
#### Limitations / cautions

- BIS not validated for seizure detection or in brain-injured/children; ketamine, N₂O, dexmedetomidine, hypothermia, EMG, pacemakers, electrocautery distort values
- cEEG: scalp wounds/craniectomy, availability, cost, need for expert reading
:::
:::

## 4 · Settings & normal values {#settings-normal-values toc="4 Settings"}

| BIS | State |
| --- | --- |
| 90–100 | Awake |
| 60–80 | Light/moderate sedation |
| **40–60** | General anaesthesia |
| <40 | Deep hypnosis (burst suppression appears) |
| 0 | Isoelectric EEG |
{: noclass}

| ACNS 2021 term | Meaning / significance |
| --- | --- |
| Main term 1 (where) | **G**eneralised · **L**ateralised · **BI**lateral independent · **Mf** multifocal |
| Main term 2 (what) | **PD** periodic discharges · **RDA** rhythmic delta · **SW** spike-wave |
| Modifiers | +F fast, +R rhythmic, +S sharp — "plus" features raise seizure risk |
| Electrographic seizure | Epileptiform discharges >2.5 Hz for ≥10 s, or evolving pattern ≥10 s |
| Electrographic SE | Seizure ≥10 continuous min or ≥20% of any 60-min period |
| **Ictal–interictal continuum (IIC)** | Patterns not meeting seizure criteria but potentially harmful (e.g., LPDs 1–2.5 Hz) → consider treatment trial |
{: noclass}

Duration: ≥24 h if not comatose; **≥48 h if comatose** or periodic patterns present (~90% of seizures detected by 24–48 h). Post-arrest: **highly malignant** patterns (suppressed background ± continuous periodic discharges, burst suppression) after 24 h support poor prognosis (ERC–ESICM).
{: .small}

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Problem | Fix |
| --- | --- |
| BIS high despite deep sedation | **EMG** (shivering, frowning) — check EMG bar; NMB lowers BIS; check SQI |
| BIS low with patient awake-looking | Hypothermia, hypoglycaemia, brain injury, very high-dose opioid; check raw EEG |
| Poor SQI / impedance | Skin prep, re-apply sensor, check electrode contact |
| cEEG artefacts | Electrical (60/50 Hz from pumps, beds, CRRT), muscle, sweat, chewing/ventilator — review video, technologist re-gel electrodes |
| Uncertain pattern (IIC) | Benzodiazepine trial: clinical + EEG improvement supports NCSE (Salzburg criteria) |
{: noclass}

## 6 · Complications {#complications toc="6 Complications"}

- Skin breakdown/pressure ulcers under electrodes (long recordings), infection near wounds · false reassurance or over-treatment (sedative escalation from misread IIC patterns) · BIS-driven over-/under-sedation.

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- **B-Aware** (Myles, Lancet 2004): BIS ↓ awareness in high-risk patients. **BAG-RECALL** (Avidan, NEJM 2011): BIS not superior to end-tidal anaesthetic gas protocol.
- **ENGAGES** (Wildes, JAMA 2019): EEG-guided anaesthesia did not reduce delirium. **Balanced** (Short, Lancet 2019): BIS 35 vs 50 — no mortality difference.
- **CERTA** (Rossetti, JAMA Neurol 2020; n=364): cEEG vs repeated routine EEG — more seizures detected and treatment changes, **no difference in 6-month mortality**.
- **TELSTAR** (Ruijter, NEJM 2022): treating rhythmic/periodic EEG patterns after cardiac arrest did not improve outcome.
- Claassen (Neurology 2004): non-convulsive seizures in ~19% of ICU patients monitored, mostly within 24 h; comatose patients need longer recordings.
