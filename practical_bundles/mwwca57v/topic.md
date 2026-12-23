<!-- hcm-bundle: pr-neuro-eeg | uid: mwwca57v | rev: 3 | dialect: 1 -->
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

| Part | What it does |
| --- | --- |
| Forehead sensor | Picks up frontal EEG and muscle activity |
| Signal converter | Filters and digitises |
| cEEG electrodes | Sample many regions at once |
| Video | Separates seizures from artefact and movement |
| qEEG trends | Compress hours so changes stand out |
{: .fit}

## 3 · Indications & contraindications {#indications-contraindications toc="3 Indications"}

::: grid g2
::: card
#### BIS — uses

- Avoid awareness under GA/TIVA with NMB
- ICU: sedation depth when paralysed (ARDS, ECMO, TTM)
- Titrate barbiturate/propofol coma to burst suppression (SR), for refractory seizures. For raised ICP, SIBICC titrates barbiturates to ICP and advises against high-dose propofol for burst suppression[^1]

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

| Indication | Why |
| --- | --- |
| **Not waking after seizures** | Seizures may continue without movement[^2] |
| Paralysed patient at risk | Movement cannot show a seizure |
| GA with muscle relaxant | Awareness cannot show itself |
{: .fit}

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
| Main term 1 (where) | **G**eneralised · **L**ateralised · **BI**lateral independent · **Mf** multifocal · **UI** unilateral independent (added 2021)[^3] |
| Main term 2 (what) | **PD** periodic discharges · **RDA** rhythmic delta · **SW** spike-wave |
| Modifiers | +F fast, +R rhythmic, +S sharp — "plus" features raise seizure risk |
| Electrographic seizure | Epileptiform discharges >2.5 Hz for ≥10 s, or evolving pattern ≥10 s |
| Electrographic SE | Seizure ≥10 continuous min or ≥20% of any 60-min period |
| **Ictal–interictal continuum (IIC)** | Patterns not meeting seizure criteria but potentially harmful (e.g., LPDs 1–2.5 Hz) → consider treatment trial |
{: noclass}

Duration: ≥24 h if not comatose; **≥48 h if comatose** or periodic patterns present (~90% of seizures detected by 24–48 h). Post-arrest: **highly malignant** patterns (suppressed background ± continuous periodic discharges, burst suppression) after 24 h support poor prognosis (ERC–ESICM).[^4]
{: .small}

| Setting | Why |
| --- | --- |
| Read raw EEG with the number | Artefact can move the index either way |
| Longer recording if comatose | The first seizure may come late[^5] |
| Note sedatives | They shape the pattern |
{: .fit}

::: grid flow
::: card fs hd
Unexplained low consciousness
:::

::: card fs
EEG: continuous if available, repeated routine if not
:::

::: card fs q
Electrographic seizure?
:::

::: grid fork
::: card
[YES]{.lab}

::: card fs st
Give antiseizure treatment and keep recording. If it lasts ≥10 min, or seizures fill ≥20% of an hour, treat as status epilepticus[^3]
:::
:::

::: card
[UNCERTAIN, IIC]{.lab}

::: card fs
Antiseizure trial, watch the patient and the EEG
:::
:::

::: card
[NO]{.lab}

::: card fs go
Look for other causes; keep recording for 24–48 h
:::
:::
:::
:::

## 5 · Troubleshooting {#troubleshooting toc="5 Troubleshooting"}

| Cause | Action |
| --- | --- |
| == BIS high despite deep sedation |
| **EMG** (shivering, frowning) | Check EMG bar and SQI; NMB lowers BIS |
| == BIS low with patient awake-looking |
| Hypothermia, hypoglycaemia, brain injury, very high-dose opioid | Check raw EEG and treat the cause |
| == Poor SQI / impedance |
| Electrode contact | Skin prep, re-apply sensor |
| == cEEG artefacts |
| Electrical (60/50 Hz from pumps, beds, CRRT), muscle, sweat, chewing/ventilator | Review video; technologist re-gels electrodes |
| == Uncertain pattern (IIC) |
| May or may not be ictal | Benzodiazepine trial: clinical + EEG improvement supports NCSE (Salzburg criteria) |
{: .fit}

## 6 · Complications {#complications toc="6 Complications"}

| Phase · complication | Prevent → manage |
| --- | --- |
| == Application |
| Skin breakdown, infection near wounds | Gentle prep, avoid wounds |
| == While recording |
| Pressure ulcers under electrodes (long recordings) | Check skin daily; CT/MRI-safe electrodes for scans |
| False reassurance or over-treatment (sedative escalation from misread IIC patterns) | Expert reading, clinical correlation |
| BIS-driven over-/under-sedation | Read the raw EEG and the patient |
{: .fit}

## 7 · Limitations & key evidence {#limitations-key-evidence toc="7 Limitations"}

- **B-Aware** (Myles, Lancet 2004): BIS ↓ awareness in high-risk patients.[^6] **BAG-RECALL** (Avidan, NEJM 2011): BIS not superior to end-tidal anaesthetic gas protocol.[^7]
- **ENGAGES** (Wildes, JAMA 2019): EEG-guided anaesthesia did not reduce delirium.[^8] **Balanced** (Short, Lancet 2019): BIS 35 vs 50 — no mortality difference.[^9]
- **CERTA** (Rossetti, JAMA Neurol 2020; n=364): cEEG vs repeated routine EEG — more seizures detected and treatment changes, **no difference in 6-month mortality**.[^10]
- **TELSTAR** (Ruijter, NEJM 2022): treating rhythmic/periodic EEG patterns after cardiac arrest did not improve outcome.[^11]
- Claassen (Neurology 2004): non-convulsive seizures in ~19% of ICU patients monitored, mostly within 24 h; comatose patients need longer recordings.[^5]

| Study | What it showed |
| --- | --- |
| Claassen 2004, 570 | Seizures in 19%; 88% of those found in the first 24 h[^5] |
| CERTA 2020 | cEEG found more seizures than routine EEG, same mortality[^10] |
| TELSTAR 2022 | Poor outcome 90% treated vs 92% control[^11] |
| Salzburg 2016 | NCSE criteria: sensitivity 97.7%, specificity 89.6%[^12] |
| B-Aware 2004 | Awareness 2 cases with BIS vs 11 without[^6] |
{: .fit}

## Examiner questions {#viva-questions toc="Viva Q&A"}

::: ask Why can BIS not be used to detect seizures?
It is a frontal, processed index built for anaesthetic depth; seizures can raise, lower or not change it.
:::

::: ask BIS 80 in a deeply sedated shivering patient. Why?
Muscle activity is being read as fast brain activity. Check the EMG bar and signal quality.
:::

::: ask Define electrographic status epilepticus.
An electrographic seizure lasting 10 minutes or more, or seizures adding up to 20% or more of any hour.[^3]
:::

::: ask How long should you record?
At least 24 hours, and 48 if comatose: some first seizures appear only after the first day.[^5]
:::

::: ask What is the ictal–interictal continuum?
Patterns that do not meet seizure criteria but may still be harming or causing the reduced consciousness.
:::

::: ask Should every periodic discharge after cardiac arrest be suppressed?
No. A randomised trial of suppressing rhythmic and periodic activity did not improve outcome.[^11]
:::

## References {#refs toc="Refs"}

::: refs
Hawryluk GWJ, Aguilera S, Buki A, et al. A management algorithm for patients with intracranial pressure monitoring: SIBICC. Intensive Care Med 2019;45:1783-94. PMID 31659383. [doi:10.1007/s00134-019-05805-9](https://doi.org/10.1007/s00134-019-05805-9)
Herman ST, et al. Consensus statement on continuous EEG in critically ill adults and children, part I: indications. J Clin Neurophysiol 2015;32:87-95. PMID 25626778. [doi:10.1097/WNP.0000000000000166](https://doi.org/10.1097/WNP.0000000000000166)
Hirsch LJ, et al. American Clinical Neurophysiology Society standardized critical care EEG terminology: 2021 version. J Clin Neurophysiol 2021;38:1-29. PMID 33475321. [doi:10.1097/WNP.0000000000000806](https://doi.org/10.1097/WNP.0000000000000806)
Nolan JP, Sandroni C, Böttiger BW, et al. European Resuscitation Council and ESICM guidelines 2021: post-resuscitation care. Intensive Care Med 2021;47:369-421. PMID 33765189. [doi:10.1007/s00134-021-06368-4](https://doi.org/10.1007/s00134-021-06368-4)
Claassen J, Mayer SA, Kowalski RG, et al. Detection of electrographic seizures with continuous EEG monitoring in critically ill patients. Neurology 2004;62:1743-8. PMID 15159471. [doi:10.1212/01.wnl.0000125184.88797.62](https://doi.org/10.1212/01.wnl.0000125184.88797.62)
Myles PS, et al. Bispectral index monitoring to prevent awareness during anaesthesia (B-Aware). Lancet 2004;363:1757-63. PMID 15172773. [doi:10.1016/S0140-6736(04)16300-9](https://doi.org/10.1016/S0140-6736%2804%2916300-9)
Avidan MS, et al. Prevention of intraoperative awareness in a high-risk surgical population (BAG-RECALL). N Engl J Med 2011;365:591-600. PMID 21848460. [doi:10.1056/NEJMoa1100403](https://doi.org/10.1056/NEJMoa1100403)
Wildes TS, et al. Effect of EEG-guided anesthetic administration on postoperative delirium (ENGAGES). JAMA 2019;321:473-83. PMID 30721296. [doi:10.1001/jama.2018.22005](https://doi.org/10.1001/jama.2018.22005)
Short TG, et al. Anaesthetic depth and complications after major surgery (Balanced). Lancet 2019;394:1907-14. PMID 31645286. [doi:10.1016/S0140-6736(19)32315-3](https://doi.org/10.1016/S0140-6736%2819%2932315-3)
Rossetti AO, et al. Continuous vs routine electroencephalogram in critically ill adults with altered consciousness (CERTA). JAMA Neurol 2020;77:1225-32. PMID 32716479. [doi:10.1001/jamaneurol.2020.2264](https://doi.org/10.1001/jamaneurol.2020.2264)
Ruijter BJ, et al. Treating rhythmic and periodic EEG patterns in comatose survivors of cardiac arrest (TELSTAR). N Engl J Med 2022;386:724-34. PMID 35196426. [doi:10.1056/NEJMoa2115998](https://doi.org/10.1056/NEJMoa2115998)
Leitinger M, et al. Diagnostic accuracy of the Salzburg EEG criteria for non-convulsive status epilepticus. Lancet Neurol 2016;15:1054-62. PMID 27571157. [doi:10.1016/S1474-4422(16)30137-5](https://doi.org/10.1016/S1474-4422%2816%2930137-5)
:::
