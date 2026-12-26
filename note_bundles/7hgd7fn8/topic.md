<!-- hcm-bundle: polytrauma-icu | uid: 7hgd7fn8 | rev: 0 | dialect: 1 -->
---
title: "Polytrauma in the ICU"
h1: "🚑 Polytrauma in the ICU"
subtitle: "Definitions and scoring, xABCDE, shock recognition, damage control resuscitation and surgery, fracture timing, the first 72 ICU hours and the trials that changed practice"
system: "Trauma"
subtopic: "Polytrauma"
chips: ["Berlin definition", "xABCDE", "Lethal diamond", "SBP 80 to 90", "TXA within 3 h", "Damage control", "TOWAR and SWiFT 2026", "UK-REBOA"]
footer: "Sources: ATLS 11th edition (ACS 2025), European trauma bleeding guideline 2023, WSES pelvic and open abdomen guidelines, EAST thoracotomy guideline, and the trial reports in the Sources section. Retrieved 2026-12-26. · Educational summary, confirm with local protocol."
---

## Definitions and scoring {#overview toc="Definitions"}

> [!pearl] **In 30 seconds:** Polytrauma is injury to two or more body regions **plus** physiological derangement. Stop the bleeding before anything else (**x** comes before A), resuscitate with blood rather than crystalloid, accept a low pressure until haemostasis unless the brain is injured, do the shortest operation that saves life, and finish the repair in the ICU-optimised patient. Then look again: missed injuries are found on the tertiary survey.

**Berlin definition of polytrauma:** an Abbreviated Injury Scale (AIS) score of 3 or more in two or more body regions, together with at least one of five physiological criteria.[^1]

| Criterion | Cut-off |
| --- | --- |
| Hypotension | Systolic blood pressure 90 mmHg or less |
| Consciousness | GCS 8 or less |
| Acidosis | Base excess −6.0 or less |
| Coagulopathy | INR 1.4 or more, or aPTT 40 s or more |
| Age | 70 years or more |

Each cut-off was chosen because it marked a mortality of about 30% in a registry of 28,211 injured patients.[^1]

::: formula
ISS = A² + B² + C²  (highest AIS in each of the three most severely injured body regions)
:::

- **Injury Severity Score (ISS):** six body regions (head and neck, face, chest, abdomen, extremities and pelvis, external); range 1 to 75.[^2]
- An ISS above 15 is the usual threshold for major trauma. Any single AIS of 6 sets the ISS to 75.
- **New ISS (NISS)** squares the three worst injuries regardless of region, so it captures several severe injuries in one region that the ISS undercounts.
- The ISS is anatomical and known only after imaging and surgery. It describes the patient; it does not guide the first hour.

## Why polytrauma kills {#patho toc="Pathophysiology"}

| Phase | Time | Main causes of death | What changes the outcome |
| --- | --- | --- | --- |
| Immediate | Minutes | Aortic rupture, high cord or brainstem injury, massive bleeding | Prevention, bystander bleeding control |
| Early | Hours | Haemorrhage, severe brain injury, tension pneumothorax, tamponade | Time to bleeding control, damage control resuscitation |
| Late | Days to weeks | Sepsis, multiple organ failure, brain injury, pulmonary embolism | ICU care, source control, thromboprophylaxis |

The **lethal diamond** is hypothermia, acidosis, coagulopathy and hypocalcaemia. Each one worsens the others, and all four worsen bleeding.

- **Trauma-induced coagulopathy** starts at the scene, before any dilution: shock and tissue injury activate protein C, release tPA and shed the endothelial glycocalyx. Fibrinogen is the first factor to fall critically.
- **Resuscitation adds to it:** crystalloid dilutes clotting factors, cold fluid slows enzymes and platelets, and citrate in blood products binds calcium.
- **Second hit:** the first injury primes the immune system. A long operation, major blood loss or intramedullary reaming during this window can precipitate ARDS and multiple organ failure. This is the reason for damage control.

::: figure lethal-diamond alt="Lethal diamond: hypothermia, acidosis, coagulopathy and hypocalcaemia around continued bleeding, each with its bedside action"
Figure 1. The lethal diamond and the bedside action that breaks each corner.[^4]
<svg viewBox="0 0 420 372">
<defs><marker id="a1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<path d="M210,82 L210,144" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<path d="M210,290 L210,228" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<path d="M126,186 L142,186" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<path d="M294,186 L278,186" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a1)"/>
<rect x="110" y="12" width="200" height="70" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="35" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Hypothermia</text>
<text x="210" y="53" font-size="12" fill="var(--ink)" text-anchor="middle">Warm fluids, forced air,</text>
<text x="210" y="69" font-size="12" fill="var(--ink)" text-anchor="middle">warm room</text>
<rect x="8" y="142" width="118" height="88" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="67" y="165" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="middle">Acidosis</text>
<text x="67" y="184" font-size="12" fill="var(--ink)" text-anchor="middle">Restore</text>
<text x="67" y="200" font-size="12" fill="var(--ink)" text-anchor="middle">perfusion, limit</text>
<text x="67" y="216" font-size="12" fill="var(--ink)" text-anchor="middle">crystalloid</text>
<rect x="294" y="142" width="118" height="88" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="353" y="165" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Coagulopathy</text>
<text x="353" y="184" font-size="12" fill="var(--ink)" text-anchor="middle">TXA, fibrinogen,</text>
<text x="353" y="200" font-size="12" fill="var(--ink)" text-anchor="middle">plasma,</text>
<text x="353" y="216" font-size="12" fill="var(--ink)" text-anchor="middle">platelets</text>
<rect x="142" y="146" width="136" height="80" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="2"/>
<text x="210" y="180" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">Continued</text>
<text x="210" y="198" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">bleeding</text>
<rect x="110" y="290" width="200" height="70" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="313" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">Hypocalcaemia</text>
<text x="210" y="331" font-size="12" fill="var(--ink)" text-anchor="middle">Calcium chloride to keep</text>
<text x="210" y="347" font-size="12" fill="var(--ink)" text-anchor="middle">ionised calcium normal</text>
</svg>
:::

## Primary survey: xABCDE {#primary toc="xABCDE"}

ATLS 11th edition (2025) places **x, control of exsanguinating external haemorrhage**, before airway.[^3] It also stresses resuscitating shock before rapid sequence intubation, because induction and positive pressure can arrest an empty heart.[^28]

| Step | Look for | Do now |
| --- | --- | --- |
| **x** Exsanguination | Limb or junctional bleeding, amputation | Direct pressure, tourniquet, wound packing, haemostatic gauze |
| **A** Airway with spinal motion restriction | Obstruction, GCS 8 or less, burns, neck haematoma | Suction, intubate with manual in-line stabilisation; surgical airway if it fails |
| **B** Breathing | Tension or open pneumothorax, massive haemothorax, flail chest | Finger or needle decompression, chest drain, occlusive dressing |
| **C** Circulation | Shock, positive eFAST, unstable pelvis | Blood products, TXA, pelvic binder, theatre or angiography |
| **D** Disability | GCS, pupils, limb movement, glucose | Protect the airway, treat herniation, CT head |
| **E** Exposure and environment | Back, perineum, axillae, temperature | Log roll, then cover and warm |

- **Tension pneumothorax** is a clinical diagnosis. In adults decompress at the 4th or 5th intercostal space, just anterior to the mid-axillary line, then place a chest drain.
- **Massive haemothorax:** more than 1500 mL on insertion, or more than 200 mL/h for 2 to 4 h, calls for thoracotomy.
- **Induction in shock:** give blood first, use ketamine or etomidate at a reduced dose and a full or raised dose of rocuronium or suxamethonium, and have a vasopressor drawn up.
- **Ventilation:** aim for normocapnia. Hyperventilate only as a short bridge when there are signs of cerebral herniation.[^4]

> [!warn] **Do not send an unstable patient to CT to find bleeding that eFAST, chest film and pelvic film have already located.** The next stop is the operating theatre or the angiography suite.

### Resuscitative thoracotomy: who benefits

| Presentation, pulseless | Survival with signs of life | Survival without signs of life | EAST recommendation |
| --- | --- | --- | --- |
| Penetrating thoracic | 21.3% | 8.3% | Strong for, with signs of life; conditional for, without |
| Penetrating extrathoracic | 15.6% | 2.9% | Conditional for |
| Blunt | 4.6% | 0.7% | Conditional for, with signs of life; conditional against, without |

Signs of life include pupillary response, spontaneous breathing, a palpable pulse, movement and organised cardiac electrical activity. Data come from 72 studies and 10,238 patients.[^18]

## Recognising haemorrhagic shock {#shock toc="Shock"}

| Feature | Class I | Class II | Class III | Class IV |
| --- | --- | --- | --- | --- |
| Blood loss | Below 15% | 15 to 30% | 31 to 40% | Above 40% |
| Heart rate | Normal | Normal or raised | Raised | Raised or very high |
| Blood pressure | Normal | Normal | Normal or low | Low |
| Pulse pressure | Normal | **Narrow** | Narrow | Narrow |
| Urine output | Normal | Normal | Low | Very low |
| GCS | Normal | Normal | Reduced | Reduced |
| Base deficit (mEq/L) | 0 to 2 | 2 to 6 | 6 to 10 | 10 or more |
| Blood products | Monitor | Possible | Yes | Massive transfusion protocol |

Pulse pressure narrows in class II, while systolic pressure is still normal.[^4]

- **Base deficit** outperformed the older vital-sign classes in 16,305 registry patients: mortality rose from 7.4% in class I to 51.5% in class IV, and massive transfusion from 5% to 52%.[^5]
- **Shock index** (heart rate ÷ systolic pressure) is 0.5 to 0.7 in health; 0.9 or more signals major bleeding and likely massive transfusion.[^4]
- **Lactate** estimates and tracks bleeding and hypoperfusion; base deficit is the alternative when lactate is unavailable.[^4]
- **A normal first haemoglobin does not exclude bleeding.** Repeat it.[^4]

**Where is the blood?** On the floor and four more: chest, abdomen, pelvis with retroperitoneum, and long bones.

::: grid g2
::: card orange
#### Shock that is not bleeding

- Tension pneumothorax
- Cardiac tamponade
- Blunt cardiac injury
- Neurogenic shock: hypotension with bradycardia and warm peripheries, cord injury at T6 or above
:::

::: card purple
#### Patients whose vital signs mislead

- Beta-blocker, pacemaker: no tachycardia
- Older adults: systolic below 110 mmHg already suggests shock
- Athletes and pregnant women: compensate until late
- Children: hypotension is a pre-arrest sign
:::
:::

## Imaging and the unstable patient {#imaging toc="Imaging"}

::: algo
- **Unstable, eFAST shows abdominal fluid** => Immediate laparotomy, activate massive transfusion
- **Unstable, eFAST shows pericardial fluid** => Thoracotomy or sternotomy in theatre
- **Unstable, eFAST negative, pelvic ring open** => Binder, then preperitoneal packing or angioembolisation
- **Unstable, no source found** => Repeat eFAST, chest and pelvic films, exclude non-haemorrhagic shock
- **Stable or stabilised** => Whole-body contrast CT
:::

- Contrast-enhanced **whole-body CT** is recommended early to find the injury and the bleeding source.[^4]
- **REACT-2:** immediate whole-body CT gave the same in-hospital mortality as conventional imaging with selective CT (16% in both arms), so selective scanning remains acceptable when the injury is localised.[^6]
- eFAST is quick and good at confirming free fluid. It does not exclude retroperitoneal, bowel or early solid organ injury.

::: figure unstable-flow alt="Flowchart for the unstable polytrauma patient from external bleeding control through eFAST to laparotomy, thoracotomy, pelvic control or CT"
Figure 2. The unstable polytrauma patient: bleeding source decides the destination.
<svg viewBox="0 0 420 560">
<defs><marker id="a2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="40" y="10" width="340" height="56" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="33" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">x: stop external bleeding</text>
<text x="210" y="52" font-size="12" fill="var(--ink)" text-anchor="middle">pressure, tourniquet, packing, binder</text>
<path d="M210,66 L210,86" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<rect x="40" y="88" width="340" height="56" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="111" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">Start damage control resuscitation</text>
<text x="210" y="130" font-size="12" fill="var(--ink)" text-anchor="middle">blood products, TXA, calcium, warmth</text>
<path d="M210,144 L210,164" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<rect x="40" y="166" width="340" height="56" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/>
<text x="210" y="189" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="middle">eFAST, chest film, pelvic film</text>
<text x="210" y="208" font-size="12" fill="var(--ink)" text-anchor="middle">Where is the blood?</text>
<path d="M210,222 L210,240 L75,240 L75,258" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<path d="M210,222 L210,258" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<path d="M210,240 L345,240 L345,258" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<rect x="10" y="260" width="130" height="50" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="75" y="290" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Abdomen</text>
<rect x="145" y="260" width="130" height="50" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="281" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Chest or</text>
<text x="210" y="298" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">pericardium</text>
<rect x="280" y="260" width="130" height="50" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="345" y="290" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">Pelvis</text>
<path d="M75,310 L75,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<path d="M210,310 L210,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<path d="M345,310 L345,330" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<rect x="10" y="332" width="130" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="75" y="361" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Damage control</text>
<text x="75" y="378" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">laparotomy</text>
<rect x="145" y="332" width="130" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="210" y="361" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Chest drain,</text>
<text x="210" y="378" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">thoracotomy</text>
<rect x="280" y="332" width="130" height="66" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/>
<text x="345" y="353" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Binder, then</text>
<text x="345" y="370" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">packing or</text>
<text x="345" y="387" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">embolisation</text>
<path d="M75,398 L75,420 L210,420 L210,440" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<path d="M210,398 L210,440" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<path d="M345,398 L345,420 L210,420" stroke="var(--muted)" stroke-width="2" fill="none"/>
<rect x="40" y="442" width="340" height="40" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="467" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">Stabilised: whole-body contrast CT</text>
<path d="M210,482 L210,502" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a2)"/>
<rect x="40" y="504" width="340" height="44" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="531" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">ICU: warm, correct, tertiary survey</text>
</svg>
:::

## Damage control resuscitation {#dcr toc="Resuscitation"}

| Target | Before bleeding is controlled | Source of the target |
| --- | --- | --- |
| Systolic pressure, no brain injury | 80 to 90 mmHg (MAP 50 to 60) | European guideline 1B[^4] |
| MAP with severe TBI (GCS 8 or less) | 80 mmHg or more | European guideline 1C[^4] |
| Haemoglobin | 7 to 9 g/dL | European guideline 1C[^4] |
| Fibrinogen | Treat when 1.5 g/L or less; first dose 3 to 4 g | European guideline 1C and 2C[^4] |
| Platelets | Above 50 × 10⁹/L; above 100 × 10⁹/L with TBI | European guideline 2C[^4] |
| Ionised calcium | Normal range, using calcium chloride | European guideline 1C[^4] |

::: steps
- **Tranexamic acid** 1 g over 10 min, then 1 g over 8 h, started within 3 h of injury and without waiting for viscoelastic results.[^4]
- **Blood before crystalloid** Start with a balanced ratio: plasma to red cells of at least 1:2 with a high platelet ratio, or fibrinogen with red cells.
- **Move to goal-directed therapy** Use viscoelastic tests or standard coagulation tests as soon as results are available.
- **Noradrenaline only as a bridge** Add it when restricted volume does not reach the target pressure; it never replaces blood.
- **Warm and give calcium** Warm every fluid and check ionised calcium with each blood gas during massive transfusion.
:::

- **TXA timing:** given within 1 h it cut bleeding deaths from 7.7% to 5.3%; between 1 and 3 h from 6.1% to 4.8%; after 3 h bleeding deaths **rose** from 3.1% to 4.4%.[^8]
- **Vasopressin** 4 IU bolus then 0.04 IU/min reduced blood product use in a 100-patient trial of haemorrhagic shock, without a mortality effect.[^4]
- **Colloids** are restricted because they impair haemostasis. **Ringer's lactate** is avoided in severe head injury because it is hypotonic.[^4]

> [!warn] **Permissive hypotension is contraindicated in severe TBI and in spinal cord injury.** One episode of hypotension worsens the outcome of the injured brain, so perfusion pressure wins over clot protection.

### Anticoagulated patients

| Drug | Life-threatening bleeding |
| --- | --- |
| Warfarin | Prothrombin complex concentrate plus vitamin K |
| Dabigatran | Idarucizumab 5 g IV |
| Apixaban, rivaroxaban | Andexanet alfa where available, otherwise PCC 25 to 50 U/kg |
| Edoxaban | PCC 25 to 50 U/kg |
| Antiplatelet drugs | No routine platelet transfusion |

These follow the 2023 European guideline.[^4]

## Damage control surgery {#dcs toc="Damage control surgery"}

The aim is to restore physiology, not anatomy. Choose it for **haemorrhagic shock with ongoing bleeding and coagulopathy**, combined major vascular and pancreatic injury, hypothermia, acidosis, inaccessible venous injury, or when definitive repair would take too long.[^4] In trauma laparotomy, **pH below 7.2, temperature below 34 °C and coagulopathy** with persistent hypotension predict the need for an abbreviated operation and an open abdomen.[^20]

::: figure dc-stages alt="Damage control stages: abbreviated surgery, ICU resuscitation, planned re-exploration, definitive closure"
Figure 3. Stages of damage control: short operation, ICU correction, planned return.[^20]
<svg viewBox="0 0 420 392">
<defs><marker id="a3" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>
<rect x="30" y="10" width="360" height="76" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/>
<text x="210" y="33" font-size="13" font-weight="700" fill="var(--red)" text-anchor="middle">1  Abbreviated operation</text>
<text x="210" y="53" font-size="12" fill="var(--ink)" text-anchor="middle">Stop bleeding: pack, ligate, shunt</text>
<text x="210" y="71" font-size="12" fill="var(--ink)" text-anchor="middle">Stop soiling: staple bowel, no anastomosis</text>
<path d="M210,86 L210,106" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a3)"/>
<rect x="30" y="108" width="360" height="76" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/>
<text x="210" y="131" font-size="13" font-weight="700" fill="var(--purple)" text-anchor="middle">2  ICU correction</text>
<text x="210" y="151" font-size="12" fill="var(--ink)" text-anchor="middle">Warm, clear lactate, correct clotting</text>
<text x="210" y="169" font-size="12" fill="var(--ink)" text-anchor="middle">Measure bladder pressure</text>
<path d="M210,184 L210,204" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a3)"/>
<rect x="30" y="206" width="360" height="76" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/>
<text x="210" y="229" font-size="13" font-weight="700" fill="var(--blue)" text-anchor="middle">3  Re-exploration by 24 to 48 h</text>
<text x="210" y="249" font-size="12" fill="var(--ink)" text-anchor="middle">Remove packs, restore bowel and vessels</text>
<text x="210" y="267" font-size="12" fill="var(--ink)" text-anchor="middle">Look for missed injury</text>
<path d="M210,282 L210,302" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#a3)"/>
<rect x="30" y="304" width="360" height="76" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/>
<text x="210" y="327" font-size="13" font-weight="700" fill="var(--green)" text-anchor="middle">4  Definitive closure</text>
<text x="210" y="347" font-size="12" fill="var(--ink)" text-anchor="middle">Close fascia as early as physiology allows</text>
<text x="210" y="365" font-size="12" fill="var(--ink)" text-anchor="middle">Prevent fistula and hernia</text>
</svg>
:::

- **Open abdomen:** negative pressure therapy with continuous fascial traction is the preferred temporary closure. Re-explore no later than 24 to 48 h after the last operation, sooner if the patient is not improving.[^20]
- **Unexpected early bleeding in the ICU** after damage control is surgical until proved otherwise: warm, correct clotting and call the surgeon at the same time.
- **Abdominal compartment syndrome:** sustained intra-abdominal pressure above 20 mmHg with new organ dysfunction.[^21] An open or packed abdomen does not exclude it; keep measuring bladder pressure.
- Early enteral feeding is started once the gut is viable and in continuity; an open abdomen alone is not a reason to starve.[^20]

## Pelvis, limbs and fracture timing {#ortho toc="Pelvis and fractures"}

### Bleeding pelvic fracture

- Apply a **pelvic binder** at the level of the greater trochanters when a pelvic fracture is suspected; do not spring the pelvis.
- Most pelvic bleeding is venous or from bone, so closing the ring and **preperitoneal packing** help even when angiography is negative or unavailable.[^19]
- **Angioembolisation** treats arterial bleeding: contrast extravasation on CT is the key predictor.[^19]
- Packing needs a stable ring to push against, so combine it with external fixation.[^19]
- Blood at the urethral meatus, perineal haematoma or a disrupted pubic symphysis: retrograde urethrogram before catheterising.

### When to fix the fractures

| Strategy | Patient | What is done |
| --- | --- | --- |
| Early definitive fixation | Resuscitated: lactate below 4.0 mmol/L, or pH 7.25 or more, or base excess −5.5 or above | Definitive fixation of femur, pelvis, acetabulum and spine within 36 h |
| Damage control orthopaedics | Persistent shock, coagulopathy, hypothermia, severe chest or brain injury | External fixation now, definitive fixation when physiology recovers |

The first row is **Early Appropriate Care**; lactate was the most specific laboratory predictor of complications, and chest injury the strongest independent one.[^22][^23] In physiologically deranged polytrauma, definitive pelvic fixation waits until after day 4.[^19]

- **Open fractures:** IV antibiotics as early as possible and within 1 h, tetanus cover, photograph, saline dressing, splint, early debridement.
- **Limb compartment syndrome:** pain out of proportion and pain on passive stretch. In a sedated patient measure the pressure; a difference below 30 mmHg between diastolic and compartment pressure means fasciotomy.

## When injuries compete {#conflict toc="Competing injuries"}

| Combination | The conflict | Resolution |
| --- | --- | --- |
| Severe TBI with bleeding | Low pressure protects clot; the brain needs perfusion | MAP 80 mmHg or more, bleeding control first, then CT head; platelets above 100 × 10⁹/L |
| Lung contusion with shock | Volume floods the lung | Blood products, not crystalloid; lung-protective ventilation |
| TBI with ARDS | Permissive hypercapnia raises ICP | Keep PaCO₂ normal, accept higher rate, monitor ICP |
| Pelvic fracture with positive eFAST | Two bleeding sites | Laparotomy and pelvic packing in the same session, then angiography |
| Spinal cord injury with haemorrhage | Neurogenic and hypovolaemic shock together | Assume bleeding first; restore volume, then vasopressor |
| Aortic injury with other bleeding | Repair needs time and heparin | Control the other bleeding, limit heart rate and pressure, delayed endovascular repair |
| Solid organ injury with TBI | Observation risks hypotension | Lower threshold for embolisation or surgery |

## The first 72 hours in the ICU {#icu toc="ICU care"}

::: steps
- **Hour 0 to 6: finish resuscitation** Warm, clear lactate and base deficit, normalise calcium and fibrinogen, and stop crystalloid creep.
- **Hour 6 to 24: tertiary survey** Head-to-toe examination, review of all imaging with the final reports, and repeat when the patient wakes.
- **Hour 24 to 48: prevent** Start pharmacological thromboprophylaxis when bleeding has stopped, start enteral feeding, clear the cervical spine and remove the collar.
- **Hour 48 to 72: rebuild** Reassess for definitive fixation, extubate early after chest injury, and start rehabilitation.
:::

- **Tertiary survey:** the pooled rate of injuries missed at primary and secondary survey and found on the tertiary survey is 4.3%.[^24] Typical misses are hand, foot and shoulder fractures, ligament injury, bowel and diaphragm injury.
- **Thromboprophylaxis:** low molecular weight heparin is preferred over unfractionated heparin, except when creatinine clearance is below 30 mL/min. Use intermittent pneumatic compression while heparin is contraindicated. Routine prophylactic vena cava filters are not advised.[^25]
- **Oxygen:** avoid hypoxaemia, then titrate. In TRAUMOX2 a restrictive strategy was no better or worse than a liberal one for death or major respiratory complications (16.1% and 16.7%), with less atelectasis.[^26]
- **Chest injury:** multimodal analgesia with a regional block, physiotherapy, high-flow oxygen or non-invasive ventilation, and early rib fixation for flail chest.
- **Fat embolism:** hypoxaemia, confusion and petechiae 24 to 72 h after a long bone fracture. Treatment is supportive; early fixation prevents it.
- **Rhabdomyolysis and crush:** follow creatine kinase and potassium, give early isotonic fluid, and avoid potassium-containing fluid while potassium is rising.

> [!info] **New shock on day 3 to 7:** think missed bowel injury, delayed splenic bleeding, infected haemothorax, pulmonary embolism, line sepsis and adrenal insufficiency. Exclude the surgical causes first, because they need theatre or angiography.

## Trials that changed practice {#evidence toc="Evidence"}

::: trial
tag neutral: Neutral
t: TOWAR: prehospital whole blood versus components
meta: N Engl J Med 2026 · cluster-randomised, 44 air medical bases · 1020 eligible patients
row: **Result:** 30-day mortality 25.9% with up to 2 units of low-titre group O whole blood versus 20.5% with components (adjusted odds ratio 1.24, 95% CI 0.87 to 1.76).[^11]
take: **Take-home:** prehospital whole blood did not lower 30-day mortality.
:::

::: trial
tag neutral: Neutral
t: SWiFT: prehospital whole blood versus red cells and plasma
meta: N Engl J Med 2026 · 10 air ambulance services, England · 616 analysed
row: **Result:** death or massive transfusion at 24 h 48.7% versus 47.7% (relative risk 1.02, 95% CI 0.80 to 1.31).[^12]
take: **Take-home:** two units of whole blood were not superior to red cells plus plasma. Logistics, not survival, is the argument for whole blood.
:::

::: trial
tag harm: Harm
t: UK-REBOA: REBOA in the emergency department
meta: JAMA 2023 · 16 UK major trauma centres · 90 patients with exsanguinating haemorrhage
row: **Result:** 90-day mortality 54% with REBOA plus standard care versus 42% with standard care alone (odds ratio 1.58, 95% credible interval 0.72 to 3.52; 86.9% probability of harm).[^17]
take: **Take-home:** routine emergency department REBOA does not reduce death and may increase it. Time to definitive control matters more.
:::

::: trial
tag neutral: Neutral
t: PATCH-Trauma: prehospital tranexamic acid
meta: N Engl J Med 2023 · 1310 adults, Australia, New Zealand and Germany
row: **Result:** favourable functional outcome at 6 months 53.7% versus 53.5%. Death at 28 days 17.3% with TXA versus 21.8% with placebo (risk ratio 0.79, 95% CI 0.63 to 0.99).[^9]
take: **Take-home:** TXA lowered early deaths but did not raise the number surviving with a good functional outcome.
:::

| Trial | Comparison | Primary result |
| --- | --- | --- |
| CRASH-2 (2010) | TXA versus placebo, 20,211 patients | All-cause death 14.5% versus 16.0%[^7] |
| PROPPR (2015) | Plasma, platelets, red cells 1:1:1 versus 1:1:2 | 30-day death 22.4% versus 26.1%, not significant; less exsanguination, 9.2% versus 14.6%[^10] |
| REACT-2 (2016) | Immediate whole-body CT versus selective CT | In-hospital death 16% versus 16%[^6] |
| PAMPer (2018) | Prehospital plasma versus standard care | 30-day death 23.2% versus 33.0%[^16] |
| ITACTIC (2021) | Viscoelastic versus conventional test guidance | Alive and free of massive transfusion 67% versus 64%, not significant[^15] |
| CRYOSTAT-2 (2023) | Early empirical cryoprecipitate versus standard care | 28-day death 25.3% versus 26.1%, not significant[^13] |
| PROCOAG (2023) | Four-factor PCC versus placebo | No less transfusion; thromboembolism 35% versus 24%[^14] |
| PREVENT CLOT (2023) | Aspirin versus low molecular weight heparin after fracture | 90-day death 0.78% versus 0.73%, non-inferior[^27] |

> [!info] **Reading PREVENT CLOT correctly:** deep vein thrombosis was slightly more frequent with aspirin (2.51% versus 1.71%), and the population was fracture patients with a very low death rate. It does not replace heparin in the ventilated ICU polytrauma patient.

## Special groups {#special toc="Special groups"}

| Group | What differs | Practical change |
| --- | --- | --- |
| Older adult | Anticoagulants, beta-blockers, frailty, low-energy falls causing major injury | Systolic below 110 mmHg counts as shock; early CT, early reversal, rib fracture care, goals of care |
| Pregnant | Aortocaval compression from about 20 weeks, abruption, blood volume masks loss | Tilt or displace the uterus to the left, fetal monitoring, anti-D if Rh negative, do needed CT |
| Pregnant in arrest | Resuscitation fails while the uterus compresses the cava | Resuscitative hysterotomy by about 4 to 5 min |
| Child | Strong vasoconstriction, compliant chest wall | Tachycardia is early, hypotension is late; lung contusion without rib fracture |
| Burn plus trauma | Burn shock is not immediate | Early hypotension in a burn patient is bleeding until excluded |

## One-liners {#pearls toc="One-liners"}

- x before A: a tourniquet takes seconds, an airway takes minutes.
- The binder goes over the trochanters, not the iliac crests.
- Narrow pulse pressure is the first pressure change of haemorrhage.
- After 3 hours, tranexamic acid does more harm than good in bleeding.
- Blood pressure targets change the moment you find a brain injury.
- A bleeding patient who is warm, calcium-replete and still oozing needs a surgeon, not another plasma.
- Every polytrauma patient gets a tertiary survey, and a second one after waking.

## Sources {#sources}

Trial data come from abstracts and full texts indexed in PubMed and PubMed Central; guideline targets come from the published guideline texts. Retrieved 2026-12-26. Confirm with local protocol.
{: .small}

::: refs
1. [Pape HC et al. The definition of polytrauma revisited: the new Berlin definition, J Trauma Acute Care Surg 2014;77:780-786](https://doi.org/10.1097/TA.0000000000000453)
2. [Baker SP et al. The injury severity score, J Trauma 1974;14:187-196](https://pubmed.ncbi.nlm.nih.gov/4814394/)
3. [American College of Surgeons. ATLS 11th edition: xABCDE, 2025](https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/september-16-2025-issue/trauma-care-gets-major-upgrade-with-launch-of-atls-11/)
4. [Rossaint R et al. The European guideline on management of major bleeding and coagulopathy following trauma, sixth edition, Crit Care 2023;27:80](https://doi.org/10.1186/s13054-023-04327-7)
5. [Mutschler M et al. Base deficit-based classification of hypovolaemic shock, Crit Care 2013;17:R42](https://doi.org/10.1186/cc12555)
6. [Sierink JC et al. REACT-2, Lancet 2016;388:673-683](https://doi.org/10.1016/S0140-6736%2816%2930932-1)
7. [CRASH-2 collaborators. Tranexamic acid in trauma patients with significant haemorrhage, Lancet 2010;376:23-32](https://doi.org/10.1016/S0140-6736%2810%2960835-5)
8. [CRASH-2 collaborators. Importance of early treatment with tranexamic acid, Lancet 2011;377:1096-1101](https://doi.org/10.1016/S0140-6736%2811%2960278-X)
9. [PATCH-Trauma investigators. Prehospital tranexamic acid for severe trauma, N Engl J Med 2023;389:127-136](https://doi.org/10.1056/NEJMoa2215457)
10. [Holcomb JB et al. PROPPR, JAMA 2015;313:471-482](https://doi.org/10.1001/jama.2015.12)
11. [TOWAR trial. Prehospital resuscitation with type O whole blood for trauma and hemorrhage, N Engl J Med 2026;394:2317-2328](https://doi.org/10.1056/NEJMoa2602167)
12. [SWiFT trial. Prehospital whole blood in traumatic hemorrhage, N Engl J Med 2026;394:2305-2316](https://doi.org/10.1056/NEJMoa2516043)
13. [Davenport R et al. CRYOSTAT-2, JAMA 2023;330:1882-1891](https://doi.org/10.1001/jama.2023.21019)
14. [Bouzat P et al. PROCOAG, JAMA 2023;329:1367-1375](https://doi.org/10.1001/jama.2023.4080)
15. [Baksaas-Aasen K et al. ITACTIC, Intensive Care Med 2021;47:49-59](https://doi.org/10.1007/s00134-020-06266-1)
16. [Sperry JL et al. PAMPer, N Engl J Med 2018;379:315-326](https://doi.org/10.1056/NEJMoa1802345)
17. [Jansen JO et al. UK-REBOA, JAMA 2023;330:1862-1871](https://doi.org/10.1001/jama.2023.20850)
18. [Seamon MJ et al. Emergency department thoracotomy: EAST guideline, J Trauma Acute Care Surg 2015;79:159-173](https://doi.org/10.1097/TA.0000000000000648)
19. [Coccolini F et al. Pelvic trauma: WSES classification and guidelines, World J Emerg Surg 2017;12:5](https://doi.org/10.1186/s13017-017-0117-6)
20. [Coccolini F et al. The open abdomen in trauma and non-trauma patients: WSES guidelines, World J Emerg Surg 2018;13:7](https://doi.org/10.1186/s13017-018-0167-4)
21. [Kirkpatrick AW et al. Intra-abdominal hypertension and abdominal compartment syndrome: WSACS guidelines, Intensive Care Med 2013;39:1190-1206](https://pubmed.ncbi.nlm.nih.gov/23673399/)
22. [Vallier HA et al. Timing of orthopaedic surgery in multiple trauma: early appropriate care, J Orthop Trauma 2013;27:543-551](https://doi.org/10.1097/BOT.0b013e31829efda1)
23. [Reich MS et al. Early Appropriate Care in multiply injured elderly patients, J Orthop Surg Res 2016;11:106](https://doi.org/10.1186/s13018-016-0441-7)
24. [Keijzers GB et al. The effect of tertiary surveys on missed injuries, Scand J Trauma Resusc Emerg Med 2012;20:77](https://doi.org/10.1186/1757-7241-20-77)
25. [Amer M et al. Prevention of venous thromboembolism in adults with trauma: Saudi Critical Care Society guideline, Ann Intensive Care 2023;13:41](https://doi.org/10.1186/s13613-023-01135-8)
26. [Arleth T et al. TRAUMOX2, JAMA 2025;333:479-489](https://doi.org/10.1001/jama.2024.25786)
27. [PREVENT CLOT. Aspirin or low-molecular-weight heparin after a fracture, N Engl J Med 2023;388:203-213](https://doi.org/10.1056/NEJMoa2205973)
28. [Skeptics' Guide to Emergency Medicine. ATLS 11th edition: five important changes, 2026](https://thesgem.com/2026/03/sgem-xtra-this-one-goes-to-11-atls-11th-edition/)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
