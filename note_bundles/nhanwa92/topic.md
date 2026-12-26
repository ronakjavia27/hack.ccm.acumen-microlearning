<!-- hcm-bundle: coagulation-cascade-dic-tic | uid: nhanwa92 | rev: 0 | dialect: 1 -->
---
title: "Coagulation and Fibrinolysis in the ICU: Cascade, Factors, Regulation, DIC and TIC"
h1: "🩸 Coagulation, Fibrinolysis, DIC and TIC"
subtitle: "Critical care · factor list, cascade and cell-based model, natural anticoagulants, fibrinolytic system, PT/aPTT and viscoelastic reading, DIC, trauma-induced coagulopathy, and the coagulopathies that mimic them"
system: "Hematology"
subtopic: "Coagulation Disorders"
chips: ["Factors I to XIII", "Cell-based model", "Natural brakes", "Fibrinolysis", "ISTH DIC score 2025", "SIC score", "TIC", "TEG / ROTEM", "Reversal"]
footer: "Sources: MSD Manual, ISTH SSC DIC update 2025, ISTH harmonised DIC guidance, European trauma bleeding guideline 6th edition, Nature Reviews Disease Primers (TIC), CRASH-2, PATCH-Trauma, PROCOAG, CRYOSTAT-2, TAP, SCARLET and HALT-IT trial reports; retrieved 2026-12-26 · Educational summary, confirm with local protocol."
---

## Overview {#overview}

> [!pearl] **In 30 seconds:** Tissue factor starts clotting, thrombin drives it, fibrin finishes it. Three brakes (TFPI, antithrombin, activated protein C) hold thrombin at the wound, and plasmin clears the clot. **DIC** is thrombin generation that has escaped the wound. **TIC** is shock plus tissue injury that first bleeds and later clots. In both, treat the cause first and replace products for bleeding, not for numbers.

### Haemostasis in four steps

::: steps
- **Vessel**Reflex and mediator-driven vasospasm; collagen and tissue factor are exposed.
- **Primary haemostasis**Platelets adhere (VWF to GPIb), activate (ADP, thromboxane A₂) and aggregate (fibrinogen to GPIIb/IIIa).
- **Secondary haemostasis**Tissue factor–VIIa leads to a thrombin burst, then to cross-linked fibrin.
- **Fibrinolysis**Plasmin removes the clot once the vessel has healed.
:::

| Layer | Bleeding pattern | Test | ICU example |
| --- | --- | --- | --- |
| Primary (platelet, VWF) | Mucosal, petechiae, immediate | Platelet count, platelet function | Thrombocytopenia, aspirin, uraemia |
| Secondary (factors) | Deep, haematoma, haemarthrosis | PT, aPTT, fibrinogen | Warfarin, liver failure, haemophilia |
| Fibrinolysis | Delayed re-bleeding, diffuse ooze | LY30, ML, D-dimer | Early trauma, APL, thrombolysis |

## Coagulation factors {#factors toc="Factor list"}

| Factor | Name | Pathway | Job when active | Half-life |
| --- | --- | --- | --- | --- |
| I | Fibrinogen | Common | Forms fibrin; bridges platelets | 2–4 days |
| **II** (K) | Prothrombin | Common | Thrombin: the master enzyme | 60–72 h |
| III | Tissue factor | Extrinsic | Cofactor for VIIa; the true trigger | Cell-bound |
| IV | Calcium | All | Bridges factors to phospholipid | n/a |
| V | Proaccelerin (labile factor) | Common | Cofactor for Xa | 36 h |
| **VII** (K) | Proconvertin (stable factor) | Extrinsic | With tissue factor, activates X and IX | 4–6 h |
| VIII | Antihaemophilic factor A | Intrinsic | Cofactor for IXa; carried by VWF | 8–12 h |
| **IX** (K) | Christmas factor | Intrinsic | Tenase enzyme | 18 h |
| **X** (K) | Stuart–Prower factor | Common | Prothrombinase enzyme | 40–60 h |
| XI | Plasma thromboplastin antecedent | Intrinsic | Activates IX | 50 h |
| XII | Hageman factor | Contact | Starts the aPTT in the tube | No bleeding if absent |
| XIII | Fibrin-stabilising factor | Final step | Cross-links fibrin | 9–12 days |

(K) = vitamin K-dependent. There is no factor VI. Prekallikrein (Fletcher factor) and high-molecular-weight kininogen (Fitzgerald factor) complete the contact system.[^1][^3]
{: .small}

::: grid g2
::: card blue
#### Sort them by group

- **Vitamin K-dependent:** II, VII, IX, X, plus the anticoagulants protein C, protein S and protein Z.
- **Thrombin-sensitive:** I, V, VIII, XIII; consumed in DIC.
- **Contact group:** XII, XI, prekallikrein, kininogen.
- **Cofactors, not enzymes:** V, VIII, tissue factor.
:::

::: card teal
#### Where they are made

- The liver makes almost all of them.
- Factor VIII comes from endothelium, including liver sinusoids, so it stays **normal or high in liver failure**.
- VWF comes from endothelium and megakaryocytes and protects factor VIII.
- Factor V is also stored in platelet α-granules.
:::
:::

> [!mnemo] **Mnemonic:** 1972 for the vitamin K factors: **10, 9, 7, 2**. Factor **7** has the shortest life, so PT/INR moves first; factor **13** has the longest.

> [!pearl] **Pearl:** About 30% of normal activity of most factors is enough for haemostasis, so a mildly raised INR alone rarely explains bleeding.[^4]

## The cascade: what the lab sees {#cascade toc="Cascade"}

- **Extrinsic** pathway: tissue factor + VIIa. Tested by PT/INR.
- **Intrinsic** pathway: XII, XI, IX, VIII. Tested by aPTT.
- **Common** pathway: X, V, II, I. Prolongs both tests.
- **Tenase** (IXa + VIIIa) makes Xa. **Prothrombinase** (Xa + Va) makes thrombin. Both need calcium and phospholipid.[^1]

::: figure fig-cascade alt="Coagulation cascade: intrinsic and extrinsic pathways meet at factor X, then thrombin, fibrin and factor XIII, with thrombin feedback"
Figure 1. The classical cascade, with the test that covers each part.[^1][^2]
<svg viewBox="0 0 420 640">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<text x="125" y="16" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">INTRINSIC (aPTT)</text>
<text x="318" y="16" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">EXTRINSIC (PT)</text>
<rect x="40" y="26" width="170" height="38" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="125" y="42" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">XII, PK, HMWK</text><text x="125" y="56" font-size="11" fill="var(--ink)" text-anchor="middle">surface contact</text>
<path d="M125,64 L125,84" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="40" y="84" width="170" height="34" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="125" y="105" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">XI → XIa</text>
<path d="M125,118 L125,138" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="40" y="138" width="170" height="34" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="125" y="159" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">IX → IXa</text>
<path d="M125,172 L125,192" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="40" y="192" width="170" height="48" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="125" y="212" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">Intrinsic tenase</text><text x="125" y="228" font-size="11" fill="var(--ink)" text-anchor="middle">IXa + VIIIa + Ca²⁺ + PL</text>
<rect x="236" y="84" width="170" height="50" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/><text x="321" y="106" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Tissue factor + VIIa</text><text x="321" y="120" font-size="11" fill="var(--ink)" text-anchor="middle">vessel wall injury</text>
<path d="M236,118 L212,146" stroke="var(--muted)" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#ar)"/>
<path d="M125,240 L165,268" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M320,134 L320,250 L262,268" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="120" y="268" width="190" height="34" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="215" y="289" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">X → Xa</text>
<path d="M215,302 L215,322" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="120" y="322" width="190" height="48" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="215" y="342" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Prothrombinase</text><text x="215" y="358" font-size="11" fill="var(--ink)" text-anchor="middle">Xa + Va + Ca²⁺ + PL</text>
<path d="M215,370 L215,390" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="120" y="390" width="190" height="50" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="215" y="412" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">THROMBIN (IIa)</text><text x="215" y="426" font-size="11" fill="var(--ink)" text-anchor="middle">from prothrombin (II)</text>
<path d="M215,440 L215,462" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="120" y="462" width="190" height="36" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="215" y="484" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Fibrinogen (I) → fibrin</text>
<path d="M215,498 L215,520" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="120" y="520" width="190" height="50" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="215" y="542" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Cross-linked fibrin</text><text x="215" y="556" font-size="11" fill="var(--ink)" text-anchor="middle">XIIIa; not seen by PT, aPTT</text>
<path d="M120,415 L18,415 L18,101 L38,101" stroke="var(--orange)" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#gr)"/>
<path d="M18,216 L38,216" stroke="var(--orange)" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#gr)"/>
<path d="M18,346 L118,346" stroke="var(--orange)" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#gr)"/>
<text x="64" y="434" font-size="11" font-weight="700" fill="var(--orange)" text-anchor="middle">thrombin feedback</text>
<text x="64" y="449" font-size="11" fill="var(--orange)" text-anchor="middle">to XI, VIII, V</text>
<path d="M322,268 L334,268 L334,498 L322,498" stroke="var(--purple)" stroke-width="2" fill="none"/>
<text x="376" y="372" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">COMMON</text>
<text x="376" y="388" font-size="11" fill="var(--ink)" text-anchor="middle">PT + aPTT</text>
<text x="376" y="476" font-size="11" fill="var(--ink)" text-anchor="middle">TT tests</text>
<text x="376" y="491" font-size="11" fill="var(--ink)" text-anchor="middle">this step</text>
<rect x="10" y="588" width="400" height="42" rx="9" fill="var(--grey-l)" stroke="var(--line)"/>
<text x="210" y="605" font-size="11" fill="var(--ink)" text-anchor="middle">Dashed grey: TF–VIIa also activates IX (the in vivo bridge)</text>
<text x="210" y="621" font-size="11" fill="var(--ink)" text-anchor="middle">Dashed orange: thrombin amplifies its own production</text>
</svg>
:::

### Thrombin does five jobs

| Target | Effect |
| --- | --- |
| Fibrinogen | Fibrin monomers |
| V, VIII, XI | Amplifies its own generation |
| XIII | Cross-links fibrin |
| Platelets | Strong activation |
| Thrombomodulin | Switches sides: activates protein C (anticoagulant) and TAFI (antifibrinolytic) |

## The cell-based model: what the patient does {#cell toc="Cell-based model"}

The cascade explains the tubes; the cell-based model explains the patient. Clotting is controlled by cell surfaces, not by protein levels alone.[^4]

::: figure fig-cell alt="Cell-based model of haemostasis: initiation on a tissue factor cell, amplification on platelets, propagation on active platelets, stabilisation of fibrin"
Figure 2. Four overlapping phases on two cell surfaces.[^2][^4]
<svg viewBox="0 0 420 430">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<rect x="10" y="4" width="400" height="96" rx="10" fill="var(--card)" stroke="var(--teal)" stroke-width="1.5"/><rect x="10" y="4" width="108" height="96" rx="10" fill="var(--teal-l)"/><text x="128" y="26" font-size="13" font-weight="700" fill="var(--teal)" text-anchor="start">1  Initiation</text><text x="128" y="45" font-size="11" fill="var(--ink)" text-anchor="start">On the tissue factor-bearing cell</text><text x="128" y="61" font-size="11" fill="var(--ink)" text-anchor="start">TF–VIIa activates X and IX</text><text x="128" y="77" font-size="11" fill="var(--ink)" text-anchor="start">Xa + Va make a trace of thrombin</text><text x="128" y="93" font-size="11" fill="var(--ink)" text-anchor="start">TFPI then shuts TF–VIIa off</text>
<ellipse cx="64" cy="56" rx="40" ry="26" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="2"/><ellipse cx="58" cy="60" rx="13" ry="9" fill="var(--teal)" opacity="0.45"/><path d="M40,35 v-9" stroke="var(--orange)" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M68,30 v-9" stroke="var(--orange)" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M92,38 v-9" stroke="var(--orange)" stroke-width="4" stroke-linecap="round" fill="none"/>
<text x="64" y="95" font-size="11" font-weight="700" fill="var(--teal)" text-anchor="middle">TF cell</text>
<path d="M210,100 L210,111" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="112" width="400" height="96" rx="10" fill="var(--card)" stroke="var(--orange)" stroke-width="1.5"/><rect x="10" y="112" width="108" height="96" rx="10" fill="var(--orange-l)"/><text x="128" y="134" font-size="13" font-weight="700" fill="var(--orange)" text-anchor="start">2  Amplification</text><text x="128" y="153" font-size="11" fill="var(--ink)" text-anchor="start">On the platelet surface</text><text x="128" y="169" font-size="11" fill="var(--ink)" text-anchor="start">Trace thrombin activates platelets</text><text x="128" y="185" font-size="11" fill="var(--ink)" text-anchor="start">and factors V, VIII and XI</text><text x="128" y="201" font-size="11" fill="var(--ink)" text-anchor="start">VIII is released from VWF</text>
<polygon points="86,156 84,163 80,168 72,172 64,174 56,172 48,168 44,163 42,156 44,149 48,144 56,140 64,138 72,140 80,144 84,149" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="2" stroke-linejoin="round"/>
<text x="64" y="200" font-size="11" font-weight="700" fill="var(--orange)" text-anchor="middle">resting platelet</text>
<path d="M210,208 L210,219" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="220" width="400" height="96" rx="10" fill="var(--card)" stroke="var(--red)" stroke-width="1.5"/><rect x="10" y="220" width="108" height="96" rx="10" fill="var(--red-l)"/><text x="128" y="242" font-size="13" font-weight="700" fill="var(--red)" text-anchor="start">3  Propagation</text><text x="128" y="261" font-size="11" fill="var(--ink)" text-anchor="start">On the activated platelet</text><text x="128" y="277" font-size="11" fill="var(--ink)" text-anchor="start">IXa–VIIIa makes Xa in bulk</text><text x="128" y="293" font-size="11" fill="var(--ink)" text-anchor="start">Xa–Va makes the thrombin burst</text><text x="128" y="309" font-size="11" fill="var(--ink)" text-anchor="start">Over 95% of thrombin forms here</text>
<polygon points="84,262 91,271 78,273 75,283 64,278 53,283 50,273 37,271 44,262 37,253 50,251 53,241 64,246 75,241 78,251 91,253" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="2" stroke-linejoin="round"/>
<text x="64" y="308" font-size="11" font-weight="700" fill="var(--red)" text-anchor="middle">active platelet</text>
<path d="M210,316 L210,327" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="10" y="328" width="400" height="96" rx="10" fill="var(--card)" stroke="var(--green)" stroke-width="1.5"/><rect x="10" y="328" width="108" height="96" rx="10" fill="var(--green-l)"/><text x="128" y="350" font-size="13" font-weight="700" fill="var(--green)" text-anchor="start">4  Stabilisation</text><text x="128" y="369" font-size="11" fill="var(--ink)" text-anchor="start">Fibrin polymerises</text><text x="128" y="385" font-size="11" fill="var(--ink)" text-anchor="start">XIIIa cross-links the strands</text><text x="128" y="401" font-size="11" fill="var(--ink)" text-anchor="start">TAFI protects the clot from plasmin</text>
<path d="M26,344 L102,404" stroke="var(--green)" stroke-width="2.5" fill="none"/><path d="M24,372 L104,350" stroke="var(--green)" stroke-width="2.5" fill="none"/><path d="M30,404 L96,338" stroke="var(--green)" stroke-width="2.5" fill="none"/><path d="M22,390 L106,384" stroke="var(--green)" stroke-width="2.5" fill="none"/><path d="M50,334 L62,412" stroke="var(--green)" stroke-width="2.5" fill="none"/><path d="M84,334 L76,412" stroke="var(--green)" stroke-width="2.5" fill="none"/>
</svg>
:::

- More than 95% of thrombin forms in the propagation phase, on activated platelets.[^26]
- **Why haemophiliacs bleed with a normal PT:** TFPI rapidly shuts off tissue factor–VIIa, so bulk Xa must come from IXa–VIIIa on the platelet. Without VIII or IX there is no thrombin burst.
- **Why factor XII deficiency does not bleed:** XII is needed in the glass tube, not in the body. The aPTT is long and the patient is safe for surgery.
- **Why cold, acidotic patients ooze with a normal INR:** the laboratory warms the sample to 37 °C and adds calcium and phospholipid.

## Natural brakes {#brakes toc="Regulation"}

::: figure fig-brakes alt="Map of natural anticoagulants: TFPI, antithrombin and activated protein C blocking steps of the cascade, and plasmin lysing fibrin"
Figure 3. Where each natural anticoagulant acts.[^1][^2]
<svg viewBox="0 0 420 462">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<text x="52" y="18" font-size="11" font-weight="700" fill="var(--green)" text-anchor="middle">PROTEIN C</text>
<text x="210" y="18" font-size="11" font-weight="700" fill="var(--red)" text-anchor="middle">CASCADE</text>
<text x="362" y="18" font-size="11" font-weight="700" fill="var(--green)" text-anchor="middle">PLASMA</text>
<rect x="145" y="30" width="130" height="42" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="48" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">TF–VIIa</text><text x="210" y="62" font-size="11" fill="var(--ink)" text-anchor="middle">starts the cascade</text>
<path d="M210,72 L210,104" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="145" y="104" width="130" height="42" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="122" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">IXa–VIIIa</text><text x="210" y="136" font-size="11" fill="var(--ink)" text-anchor="middle">tenase</text>
<path d="M210,146 L210,178" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="145" y="178" width="130" height="42" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="196" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Xa–Va</text><text x="210" y="210" font-size="11" fill="var(--ink)" text-anchor="middle">prothrombinase</text>
<path d="M210,220 L210,252" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="145" y="252" width="130" height="42" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="270" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Thrombin</text><text x="210" y="284" font-size="11" fill="var(--ink)" text-anchor="middle">IIa</text>
<path d="M210,294 L210,326" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="145" y="326" width="130" height="42" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="344" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Fibrin</text><text x="210" y="358" font-size="11" fill="var(--ink)" text-anchor="middle">clot</text>
<rect x="312" y="30" width="100" height="50" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="362" y="52" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">TFPI</text><text x="362" y="66" font-size="11" fill="var(--ink)" text-anchor="middle">needs Xa</text>
<path d="M312,51 L279,51" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<path d="M330,80 L279,184" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<rect x="312" y="204" width="100" height="82" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="362" y="226" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Antithrombin</text><text x="362" y="242" font-size="11" fill="var(--ink)" text-anchor="middle">boosted by</text><text x="362" y="256" font-size="11" fill="var(--ink)" text-anchor="middle">heparan sulfate</text><text x="362" y="272" font-size="11" fill="var(--ink)" text-anchor="middle">and heparin</text>
<path d="M312,214 L279,206" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<path d="M312,270 L279,270" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<text x="362" y="302" font-size="11" fill="var(--ink)" text-anchor="middle">also IXa, XIa, XIIa</text>
<rect x="312" y="326" width="100" height="42" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="362" y="344" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Plasmin</text><text x="362" y="358" font-size="11" fill="var(--ink)" text-anchor="middle">lyses clot</text>
<path d="M312,347 L279,347" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<rect x="4" y="118" width="100" height="66" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="54" y="140" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Activated</text><text x="54" y="155" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">protein C</text><text x="54" y="170" font-size="11" fill="var(--ink)" text-anchor="middle">+ protein S</text>
<path d="M104,135 L141,128" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<path d="M104,168 L141,194" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<rect x="4" y="244" width="100" height="64" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/><text x="54" y="265" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Thrombo-</text><text x="54" y="280" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">modulin</text><text x="54" y="295" font-size="11" fill="var(--ink)" text-anchor="middle">+ EPCR</text>
<path d="M145,276 L106,276" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M54,244 L54,186" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<text x="52" y="325" font-size="11" fill="var(--ink)" text-anchor="middle">on intact</text>
<text x="52" y="340" font-size="11" fill="var(--ink)" text-anchor="middle">endothelium</text>
<rect x="10" y="388" width="400" height="62" rx="9" fill="var(--grey-l)" stroke="var(--line)"/>
<text x="210" y="407" font-size="11" font-weight="700" fill="var(--ink)" text-anchor="middle">Red bar = inhibits.  Grey arrow = activates.</text>
<text x="210" y="424" font-size="11" fill="var(--ink)" text-anchor="middle">Thrombin on thrombomodulin changes sides:</text>
<text x="210" y="440" font-size="11" fill="var(--ink)" text-anchor="middle">it stops clotting fibrinogen and activates protein C</text>
</svg>
:::

| Brake | Blocks | Needs | Lost in |
| --- | --- | --- | --- |
| TFPI | Tissue factor–VIIa and Xa | Factor Xa; protein S helps | Overwhelmed in sepsis |
| Antithrombin | Thrombin, Xa; also IXa, XIa, XIIa | Heparan sulfate or heparin | DIC, liver failure, nephrotic syndrome, asparaginase, ECMO, prolonged heparin |
| Activated protein C | Va and VIIIa | Thrombin–thrombomodulin, EPCR, free protein S | Sepsis, warfarin start, liver failure |
| Protein S | Cofactor for protein C and TFPI | Free form only (40%); 60% is bound to C4b-binding protein | Pregnancy, inflammation, vitamin K deficiency |
| Protein Z / ZPI | Xa | Calcium, phospholipid | Vitamin K deficiency |
| Intact endothelium | Platelets | Nitric oxide, prostacyclin | Sepsis, shock |

> [!pearl] **Pearl:** Heparin has no activity of its own. In antithrombin deficiency (DIC, ECMO, nephrotic syndrome) the aPTT stays low despite rising doses: this is heparin resistance. Check anti-Xa and antithrombin, or switch to a direct thrombin inhibitor.

> [!warn] **Pitfall:** Warfarin lowers protein C before it lowers prothrombin. The first days are prothrombotic, so overlap with heparin; skin necrosis is the visible form.

## The fibrinolytic system {#lysis toc="Fibrinolysis"}

::: figure fig-lysis alt="Fibrinolytic system: tPA and uPA convert plasminogen to plasmin, which lyses fibrin to D-dimer; PAI-1, antiplasmin, TAFI and tranexamic acid inhibit"
Figure 4. The fibrinolytic system with its activators and inhibitors.[^1][^5]
<svg viewBox="0 0 420 470">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<text x="62" y="18" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">ACTIVATORS</text>
<text x="210" y="18" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">PATHWAY</text>
<text x="360" y="18" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">INHIBITORS</text>
<rect x="140" y="96" width="140" height="42" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="210" y="114" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">Plasminogen</text><text x="210" y="128" font-size="11" fill="var(--ink)" text-anchor="middle">made by the liver</text>
<path d="M210,138 L210,202" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="140" y="202" width="140" height="42" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="210" y="220" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Plasmin</text><text x="210" y="234" font-size="11" fill="var(--ink)" text-anchor="middle">serine protease</text>
<path d="M210,244 L210,292" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="140" y="292" width="140" height="46" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="210" y="312" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Cross-linked fibrin</text><text x="210" y="326" font-size="11" fill="var(--ink)" text-anchor="middle">the clot</text>
<path d="M210,338 L210,378" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="110" y="378" width="200" height="50" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="210" y="400" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">FDPs + D-dimer</text><text x="210" y="414" font-size="11" fill="var(--ink)" text-anchor="middle">D-dimer = cross-linked fibrin</text>
<rect x="6" y="142" width="108" height="58" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="60" y="160" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">tPA</text><text x="60" y="175" font-size="11" fill="var(--ink)" text-anchor="middle">endothelium</text><text x="60" y="190" font-size="11" fill="var(--ink)" text-anchor="middle">works on fibrin</text>
<rect x="6" y="214" width="108" height="58" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="60" y="232" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">uPA</text><text x="60" y="247" font-size="11" fill="var(--ink)" text-anchor="middle">urinary tract</text><text x="60" y="262" font-size="11" fill="var(--ink)" text-anchor="middle">and tissues</text>
<path d="M114,170 L205,170" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M114,232 L126,232 L126,178 L205,178" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="6" y="34" width="108" height="50" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="60" y="56" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">PAI-1</text><text x="60" y="70" font-size="11" fill="var(--ink)" text-anchor="middle">platelet, vessel</text>
<path d="M60,84 L60,137" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<rect x="308" y="88" width="106" height="58" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="361" y="106" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Tranexamic acid</text><text x="361" y="121" font-size="11" fill="var(--ink)" text-anchor="middle">blocks lysine</text><text x="361" y="136" font-size="11" fill="var(--ink)" text-anchor="middle">binding sites</text>
<path d="M308,117 L284,117" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<rect x="308" y="194" width="106" height="58" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="361" y="212" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">α2-antiplasmin</text><text x="361" y="227" font-size="11" fill="var(--ink)" text-anchor="middle">mops up</text><text x="361" y="242" font-size="11" fill="var(--ink)" text-anchor="middle">free plasmin</text>
<path d="M308,223 L284,223" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<rect x="308" y="286" width="106" height="58" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="361" y="304" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">TAFI</text><text x="361" y="319" font-size="11" fill="var(--ink)" text-anchor="middle">removes lysine</text><text x="361" y="334" font-size="11" fill="var(--ink)" text-anchor="middle">docking sites</text>
<path d="M308,315 L284,315" stroke="var(--red)" stroke-width="2" fill="none" marker-end="url(#st)"/>
<text x="210" y="449" font-size="11" fill="var(--ink)" text-anchor="middle">Red bar = inhibits.  Grey arrow = activates or produces.</text>
</svg>
:::

| Player | Source | Role |
| --- | --- | --- |
| Plasminogen → plasmin | Liver | Cuts fibrin; in excess also fibrinogen, V and VIII |
| tPA | Endothelial Weibel–Palade bodies | Main activator in blood; efficient only when bound to fibrin |
| uPA | Kidney, urinary tract, tissues | Activator in excretory ducts; keeps them free of fibrin |
| PAI-1 | Endothelium, platelets, fat | Main inhibitor of tPA and uPA; an acute-phase protein |
| α₂-antiplasmin | Liver | Neutralises free plasmin; XIIIa also fixes it into the clot |
| TAFI | Liver | Removes the lysine sites where plasminogen docks |

::: grid g2
::: card purple
#### D-dimer versus FDP

- **FDP** come from fibrin or fibrinogen.
- **D-dimer** needs thrombin, XIIIa and plasmin in sequence, so it proves that cross-linked clot formed and was lysed.
- High FDP with a near-normal D-dimer points to primary fibrinogenolysis.
- D-dimer reported in FEU is about twice the value in DDU: read the units before scoring.
:::

::: card orange
#### Two directions of failure

- **Too much lysis:** early trauma, APL, thrombolysis, anhepatic phase of transplant, cardiopulmonary bypass, some obstetric haemorrhage.
- **Too little lysis:** sepsis, late trauma, severe COVID-19. PAI-1 rises and microthrombi persist.
- tPA is stored and released within minutes; PAI-1 must be synthesised, so it peaks hours later.[^5]
:::
:::

> [!info] **Drugs on this pathway:** alteplase and tenecteplase are activators. Tranexamic acid and aminocaproic acid are lysine analogues that stop plasminogen docking on fibrin. Aprotinin blocks plasmin directly.

## Reading the tests {#tests toc="PT, aPTT, TEG"}

::: figure fig-ptaptt alt="Flowchart for prolonged PT, prolonged aPTT, both prolonged, both normal with bleeding, and prolonged thrombin time"
Figure 5. Sorting an abnormal clotting screen.[^1][^6]
<svg viewBox="0 0 420 566">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<rect x="90" y="6" width="240" height="40" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/><text x="210" y="22" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Bleeding or abnormal screen</text><text x="210" y="38" font-size="11" fill="var(--ink)" text-anchor="middle">PT, aPTT, platelets, fibrinogen</text>
<path d="M210,46 L210,58 L71,58 L71,74" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M210,46 L210,58 L210,58 L210,74" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M210,46 L210,58 L349,58 L349,74" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="74" width="134" height="40" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="71" y="90" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">PT long only</text><text x="71" y="106" font-size="11" fill="var(--ink)" text-anchor="middle">factor VII</text>
<rect x="143" y="74" width="134" height="40" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="210" y="90" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">aPTT long only</text><text x="210" y="106" font-size="11" fill="var(--ink)" text-anchor="middle">VIII, IX, XI, XII</text>
<rect x="282" y="74" width="134" height="40" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="349" y="90" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Both long</text><text x="349" y="106" font-size="11" fill="var(--ink)" text-anchor="middle">X, V, II, I or many</text>
<path d="M71,114 L71,132" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M210,114 L210,132" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M349,114 L349,132" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="132" width="134" height="100" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="71" y="156" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">Think</text><text x="71" y="171" font-size="11" fill="var(--ink)" text-anchor="middle">early warfarin</text><text x="71" y="186" font-size="11" fill="var(--ink)" text-anchor="middle">mild vitamin K lack</text><text x="71" y="201" font-size="11" fill="var(--ink)" text-anchor="middle">early liver disease</text><text x="71" y="216" font-size="11" fill="var(--ink)" text-anchor="middle">VII deficiency</text>
<rect x="143" y="132" width="134" height="100" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="210" y="156" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Think</text><text x="210" y="171" font-size="11" fill="var(--ink)" text-anchor="middle">heparin</text><text x="210" y="186" font-size="11" fill="var(--ink)" text-anchor="middle">haemophilia A, B</text><text x="210" y="201" font-size="11" fill="var(--ink)" text-anchor="middle">XI or XII lack</text><text x="210" y="216" font-size="11" fill="var(--ink)" text-anchor="middle">lupus anticoagulant</text>
<rect x="282" y="132" width="134" height="100" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="349" y="156" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Think</text><text x="349" y="171" font-size="11" fill="var(--ink)" text-anchor="middle">DIC</text><text x="349" y="186" font-size="11" fill="var(--ink)" text-anchor="middle">liver failure</text><text x="349" y="201" font-size="11" fill="var(--ink)" text-anchor="middle">warfarin, vitamin K</text><text x="349" y="216" font-size="11" fill="var(--ink)" text-anchor="middle">massive bleeding</text>
<path d="M71,232 L71,250" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M210,232 L210,250" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M349,232 L349,250" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="250" width="134" height="86" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/><text x="71" y="274" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Next step</text><text x="71" y="290" font-size="11" fill="var(--ink)" text-anchor="middle">drug history</text><text x="71" y="304" font-size="11" fill="var(--ink)" text-anchor="middle">vitamin K, then</text><text x="71" y="320" font-size="11" fill="var(--ink)" text-anchor="middle">repeat PT</text>
<rect x="143" y="250" width="134" height="86" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/><text x="210" y="274" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Next step</text><text x="210" y="290" font-size="11" fill="var(--ink)" text-anchor="middle">stop heparin,</text><text x="210" y="304" font-size="11" fill="var(--ink)" text-anchor="middle">anti-Xa or TT</text><text x="210" y="320" font-size="11" fill="var(--ink)" text-anchor="middle">mixing study</text>
<rect x="282" y="250" width="134" height="86" rx="9" fill="var(--teal-l)" stroke="var(--teal)" stroke-width="1.5"/><text x="349" y="274" font-size="12" font-weight="700" fill="var(--teal)" text-anchor="middle">Next step</text><text x="349" y="290" font-size="11" fill="var(--ink)" text-anchor="middle">fibrinogen, D-dimer</text><text x="349" y="304" font-size="11" fill="var(--ink)" text-anchor="middle">platelets</text><text x="349" y="320" font-size="11" fill="var(--ink)" text-anchor="middle">factors V and VIII</text>
<text x="210" y="366" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">BOTH NORMAL BUT STILL BLEEDING</text>
<rect x="4" y="378" width="412" height="56" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="210" y="402" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Platelets, VWF, XIII, fibrinolysis or a surgical source</text><text x="210" y="418" font-size="11" fill="var(--ink)" text-anchor="middle">XIII deficiency and hyperfibrinolysis do not prolong PT or aPTT</text>
<text x="210" y="462" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">LONG THROMBIN TIME</text>
<rect x="4" y="474" width="412" height="72" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="210" y="499" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Heparin, dabigatran or a fibrinogen problem</text><text x="210" y="514" font-size="11" fill="var(--ink)" text-anchor="middle">Low or dysfunctional fibrinogen, or high FDPs</text><text x="210" y="529" font-size="11" fill="var(--ink)" text-anchor="middle">A normal TT excludes a relevant dabigatran level</text>
</svg>
:::

- **Mixing study:** aPTT corrects with normal plasma in a factor deficiency; it stays long with an inhibitor (lupus anticoagulant, acquired haemophilia).
- **Lupus anticoagulant** prolongs the aPTT but causes thrombosis, not bleeding.
- **Fibrinogen** normal is 2–4 g/L. It is an acute-phase protein, so a normal value in sepsis can hide consumption; follow the trend.
- **Late pregnancy** fibrinogen is close to 5 g/L, so 2 g/L in a bleeding mother is already severely low.
- PT and aPTT measure only the first small amount of thrombin. They miss platelets, XIII, fibrinolysis and the loss of protein C and antithrombin.

### TEG and ROTEM

::: figure fig-vha alt="Six viscoelastic traces: normal, delayed start, low fibrin trace, low amplitude from platelets, hyperfibrinolysis and fibrinolysis shutdown"
Figure 6. Six viscoelastic patterns and the product each one calls for.[^4]
<svg viewBox="0 0 420 592">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<rect x="6" y="6" width="200" height="186" rx="10" fill="var(--card)" stroke="var(--green)" stroke-width="1.5"/><text x="106" y="26" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Normal</text><text x="106" y="158" font-size="11" fill="var(--ink)" text-anchor="middle">quick start, wide, stable</text><text x="106" y="176" font-size="11" font-weight="700" fill="var(--green)" text-anchor="middle">no product needed</text>
<path d="M18,82 H198" stroke="var(--line)" stroke-width="1" stroke-dasharray="3 3" fill="none"/><path d="M20,82 L44,82 C62,82 64,46 94,46 L196,48" stroke="var(--green)" stroke-width="2.5" fill="none"/><path d="M20,82 L44,82 C62,82 64,118 94,118 L196,116" stroke="var(--green)" stroke-width="2.5" fill="none"/>
<text x="26" y="98" font-size="11" font-weight="700" fill="var(--ink)" text-anchor="middle">R</text>
<text x="62" y="46" font-size="11" font-weight="700" fill="var(--ink)" text-anchor="middle">α</text>
<text x="150" y="86" font-size="11" font-weight="700" fill="var(--ink)" text-anchor="middle">MA</text>
<rect x="214" y="6" width="200" height="186" rx="10" fill="var(--card)" stroke="var(--blue)" stroke-width="1.5"/><text x="314" y="26" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">Long R or CT</text><text x="314" y="158" font-size="11" fill="var(--ink)" text-anchor="middle">late start: factors or heparin</text><text x="314" y="176" font-size="11" font-weight="700" fill="var(--blue)" text-anchor="middle">protamine, plasma or PCC</text>
<path d="M226,82 H406" stroke="var(--line)" stroke-width="1" stroke-dasharray="3 3" fill="none"/><path d="M228,82 L304,82 C322,82 324,48 354,48 L404,50" stroke="var(--blue)" stroke-width="2.5" fill="none"/><path d="M228,82 L304,82 C322,82 324,116 354,116 L404,114" stroke="var(--blue)" stroke-width="2.5" fill="none"/>
<rect x="6" y="200" width="200" height="186" rx="10" fill="var(--card)" stroke="var(--purple)" stroke-width="1.5"/><text x="106" y="220" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Low fibrin trace (FF, FIBTEM)</text><text x="106" y="352" font-size="11" fill="var(--ink)" text-anchor="middle">flat angle, narrow clot</text><text x="106" y="370" font-size="11" font-weight="700" fill="var(--purple)" text-anchor="middle">fibrinogen or cryo</text>
<path d="M18,276 H198" stroke="var(--line)" stroke-width="1" stroke-dasharray="3 3" fill="none"/><path d="M20,276 L48,276 C69,276 72,263 108,263 L196,265" stroke="var(--purple)" stroke-width="2.5" fill="none"/><path d="M20,276 L48,276 C69,276 72,289 108,289 L196,287" stroke="var(--purple)" stroke-width="2.5" fill="none"/>
<rect x="214" y="200" width="200" height="186" rx="10" fill="var(--card)" stroke="var(--orange)" stroke-width="1.5"/><text x="314" y="220" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Low MA, normal fibrin trace</text><text x="314" y="352" font-size="11" fill="var(--ink)" text-anchor="middle">weak clot: platelets</text><text x="314" y="370" font-size="11" font-weight="700" fill="var(--orange)" text-anchor="middle">platelets</text>
<path d="M226,276 H406" stroke="var(--line)" stroke-width="1" stroke-dasharray="3 3" fill="none"/><path d="M228,276 L254,276 C270,276 272,259 300,259 L404,261" stroke="var(--orange)" stroke-width="2.5" fill="none"/><path d="M228,276 L254,276 C270,276 272,293 300,293 L404,291" stroke="var(--orange)" stroke-width="2.5" fill="none"/>
<rect x="6" y="394" width="200" height="186" rx="10" fill="var(--card)" stroke="var(--red)" stroke-width="1.5"/><text x="106" y="414" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Hyperfibrinolysis</text><text x="106" y="546" font-size="11" fill="var(--ink)" text-anchor="middle">clot forms, then melts</text><text x="106" y="564" font-size="11" font-weight="700" fill="var(--red)" text-anchor="middle">tranexamic acid</text>
<path d="M18,470 H198" stroke="var(--line)" stroke-width="1" stroke-dasharray="3 3" fill="none"/><path d="M20,470 L44,470 C59,470 62,438 88,438 C113,438 143,468 168,470 L196,470" stroke="var(--red)" stroke-width="2.5" fill="none"/><path d="M20,470 L44,470 C59,470 62,502 88,502 C113,502 143,472 168,470 L196,470" stroke="var(--red)" stroke-width="2.5" fill="none"/>
<rect x="214" y="394" width="200" height="186" rx="10" fill="var(--card)" stroke="var(--muted)" stroke-width="1.5"/><text x="314" y="414" font-size="12" font-weight="700" fill="var(--muted)" text-anchor="middle">Fibrinolysis shutdown</text><text x="314" y="546" font-size="11" fill="var(--ink)" text-anchor="middle">LY30 near zero</text><text x="314" y="564" font-size="11" font-weight="700" fill="var(--muted)" text-anchor="middle">no tranexamic acid after 3 h</text>
<path d="M226,470 H406" stroke="var(--line)" stroke-width="1" stroke-dasharray="3 3" fill="none"/><path d="M228,470 L248,470 C262,470 264,432 288,432 L404,434" stroke="var(--muted)" stroke-width="2.5" fill="none"/><path d="M228,470 L248,470 C262,470 264,508 288,508 L404,506" stroke="var(--muted)" stroke-width="2.5" fill="none"/>
</svg>
:::

| Question | TEG | ROTEM | If abnormal, give |
| --- | --- | --- | --- |
| Is the start late? | R | CT | Protamine if heparin; plasma or PCC if factors |
| Is fibrin weak? | α angle, functional fibrinogen | α angle, FIBTEM | Fibrinogen concentrate or cryoprecipitate |
| Is the clot weak? | MA | MCF | Platelets if the fibrin trace is normal |
| Does it melt? | LY30 | LI30, ML | Tranexamic acid |

> [!pearl] **Pearl:** Correct in this order: temperature, pH and calcium, then lysis, then fibrinogen, then platelets, then thrombin generation. Plasma and platelets fail if there is no fibrinogen to work on.

> [!warn] **Pitfall:** Viscoelastic tests do not detect aspirin or clopidogrel effect, VWF defects or low-molecular-weight heparin reliably. A normal trace does not exclude them.

## DIC {#dic toc="DIC"}

ISTH 2025 defines DIC as an acquired, life-threatening intravascular disorder with systemic coagulation activation, dysregulated fibrinolysis and endothelial injury that produces microthrombosis. It moves from pre-DIC to early-phase (compensated) DIC to overt DIC.[^7][^8]

::: figure fig-dic alt="DIC pathway: triggers release tissue factor, thrombin is generated systemically, and fibrinolysis is either suppressed or enhanced"
Figure 7. From trigger to thrombotic or haemorrhagic DIC.[^8][^9]
<svg viewBox="0 0 420 604">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<rect x="4" y="4" width="98" height="40" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="53" y="20" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Sepsis</text><text x="53" y="36" font-size="11" fill="var(--ink)" text-anchor="middle">PAMPs</text>
<rect x="108" y="4" width="98" height="40" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="157" y="20" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Trauma</text><text x="157" y="36" font-size="11" fill="var(--ink)" text-anchor="middle">DAMPs</text>
<rect x="212" y="4" width="98" height="40" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="261" y="20" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Cancer</text><text x="261" y="36" font-size="11" fill="var(--ink)" text-anchor="middle">APL, mucin</text>
<rect x="316" y="4" width="98" height="40" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="365" y="20" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Obstetric</text><text x="365" y="36" font-size="11" fill="var(--ink)" text-anchor="middle">AFE, abruption</text>
<path d="M53,44 L53,56 L210,56 L210,70" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M157,44 L157,56 L210,56 L210,70" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M261,44 L261,56 L210,56 L210,70" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M365,44 L365,56 L210,56 L210,70" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="50" y="70" width="320" height="48" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="90" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Tissue factor on monocytes, endothelium, tumour</text><text x="210" y="106" font-size="11" fill="var(--ink)" text-anchor="middle">NETs and platelet phospholipid amplify it</text>
<path d="M210,118 L210,136" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="50" y="136" width="320" height="48" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="156" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Systemic thrombin generation</text><text x="210" y="172" font-size="11" fill="var(--ink)" text-anchor="middle">antithrombin, protein C and TFPI are overwhelmed</text>
<path d="M130,184 L100,212" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M290,184 L320,212" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="212" width="196" height="58" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="102" y="230" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">Fibrinolysis suppressed</text><text x="102" y="245" font-size="11" fill="var(--ink)" text-anchor="middle">PAI-1 very high</text><text x="102" y="260" font-size="11" fill="var(--ink)" text-anchor="middle">sepsis pattern</text>
<rect x="220" y="212" width="196" height="58" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="318" y="230" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Fibrinolysis enhanced</text><text x="318" y="245" font-size="11" fill="var(--ink)" text-anchor="middle">plasmin very high</text><text x="318" y="260" font-size="11" fill="var(--ink)" text-anchor="middle">APL, trauma, obstetric</text>
<path d="M102,270 L102,290" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M318,270 L318,290" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="290" width="196" height="58" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="102" y="308" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">Microthrombi persist</text><text x="102" y="323" font-size="11" fill="var(--ink)" text-anchor="middle">kidney, lung, skin</text><text x="102" y="338" font-size="11" fill="var(--ink)" text-anchor="middle">ischaemia</text>
<rect x="220" y="290" width="196" height="58" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="318" y="308" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">Clots and factors lysed</text><text x="318" y="323" font-size="11" fill="var(--ink)" text-anchor="middle">fibrinogen very low</text><text x="318" y="338" font-size="11" fill="var(--ink)" text-anchor="middle">FDP and D-dimer very high</text>
<path d="M102,348 L102,368" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M318,348 L318,368" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="368" width="196" height="58" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="102" y="386" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">THROMBOTIC DIC</text><text x="102" y="401" font-size="11" fill="var(--ink)" text-anchor="middle">organ failure leads</text><text x="102" y="416" font-size="11" fill="var(--ink)" text-anchor="middle">bleeding is uncommon</text>
<rect x="220" y="368" width="196" height="58" rx="9" fill="var(--purple-l)" stroke="var(--purple)" stroke-width="1.5"/><text x="318" y="386" font-size="12" font-weight="700" fill="var(--purple)" text-anchor="middle">HAEMORRHAGIC DIC</text><text x="318" y="401" font-size="11" fill="var(--ink)" text-anchor="middle">oozing, bruising</text><text x="318" y="416" font-size="11" fill="var(--ink)" text-anchor="middle">intracranial bleed</text>
<path d="M102,426 L102,446" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M318,426 L318,446" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="446" width="412" height="58" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="464" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Consumption in both</text><text x="210" y="479" font-size="11" fill="var(--ink)" text-anchor="middle">platelets and factors fall, PT lengthens</text><text x="210" y="494" font-size="11" fill="var(--ink)" text-anchor="middle">D-dimer rises</text>
<path d="M210,504 L210,522" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="522" width="412" height="74" rx="9" fill="var(--green-l)" stroke="var(--green)" stroke-width="1.5"/><text x="210" y="540" font-size="12" font-weight="700" fill="var(--green)" text-anchor="middle">Treat the cause first</text><text x="210" y="556" font-size="11" fill="var(--ink)" text-anchor="middle">Bleeding: replace platelets, fibrinogen and plasma</text><text x="210" y="570" font-size="11" fill="var(--ink)" text-anchor="middle">Not bleeding: prophylactic heparin</text><text x="210" y="586" font-size="11" fill="var(--ink)" text-anchor="middle">Marked hyperfibrinolysis only: tranexamic acid</text>
</svg>
:::

### Triggers

- **Sepsis** and severe infection: the commonest ICU cause.
- **Trauma**, burns, heat stroke, severe pancreatitis.
- **Cancer:** acute promyelocytic leukaemia (APL), mucin-secreting adenocarcinoma.
- **Obstetric:** abruption, amniotic fluid embolism, retained dead fetus, HELLP.
- **Vascular:** aortic aneurysm, giant haemangioma.
- **Immune:** ABO-incompatible transfusion.[^13]

### Two phenotypes

| Feature | Thrombotic (suppressed lysis) | Haemorrhagic (enhanced lysis) |
| --- | --- | --- |
| Prototype | Sepsis | APL, trauma, obstetric, aortic aneurysm |
| Driver | High PAI-1 | High plasmin |
| Fibrinogen | Often normal or high | Very low |
| FDP and D-dimer | Moderately raised | Very high |
| Clinical picture | Organ failure, purpura fulminans | Oozing, intracranial bleeding |
| Heparin | Prophylactic dose; therapeutic if thrombosis dominates | Avoid while bleeding |
| Tranexamic acid | Contraindicated | Consider if marked hyperfibrinolysis |

### Scores

| Item | ISTH overt DIC 2025 | SIC (sepsis) |
| --- | --- | --- |
| Platelets (× 10⁹/L) | 50 to <100: 1; <50: 2 | 100 to <150: 1; <100: 2 |
| D-dimer | >3 × ULN: 2; >7 × ULN: 3 | Not used |
| PT | Prolonged 3 to <6 s: 1; ≥6 s: 2 | INR >1.2 to 1.4: 1; INR >1.4: 2 |
| Fibrinogen | <1 g/L: 1 | Not used |
| SOFA (4 organ items) | Not used | 1: 1; ≥2: 2 |
| **Positive** | **≥5** | **≥4, with platelets + INR >2** |

Use the ISTH score only when a known trigger is present, and repeat it daily because the trend matters more than one value. SOFA items for SIC are respiratory, cardiovascular, hepatic and renal.[^8]

::: card teal
#### Worked example

Septic shock, platelets 62 (1 point), D-dimer 8 × ULN (3 points), PT prolonged by 4 s (1 point), fibrinogen 1.8 g/L (0 points). Total 5: **overt DIC**, even though the fibrinogen is not low.
:::

> [!pearl] **Pearl:** In sepsis, screen with SIC first. It turns positive before overt DIC, and it needs only platelets, INR and SOFA.

## Managing DIC {#dicrx toc="DIC treatment"}

::: algo
- **1 · Every patient**Any phenotype => **Treat the trigger**Antibiotics and source control, deliver the fetus and placenta, ATRA at first suspicion of APL.
- **2 · Bleeding or urgent procedure**Platelets <50 × 10⁹/L => **Platelets**Keep above 50 × 10⁹/L.
- **3 · Bleeding**Fibrinogen <1.5 g/L => **Cryoprecipitate or fibrinogen concentrate**Do not rely on plasma alone for fibrinogen.
- **4 · Bleeding**PT or aPTT >1.5 × normal => **FFP 15 mL/kg**PCC is second choice for fluid overload; it lacks V, VIII and fibrinogen.
- **5 · Not bleeding**Abnormal numbers only => **No products**Platelets only if below 20–30 × 10⁹/L; add prophylactic LMWH.
- **6 · Thrombosis dominates**Limb or skin ischaemia, purpura fulminans, VTE => **Therapeutic heparin**Unfractionated heparin infusion if bleeding risk is also high.
- **7 · Marked hyperfibrinolysis with severe bleeding**Trauma, some leukaemia => **Tranexamic acid**Otherwise avoid antifibrinolytics in DIC.
:::

Thresholds follow the ISTH harmonised guidance and the international consensus.[^9][^10][^27]
{: .small}

- **Thromboprophylaxis:** LMWH until bleeding starts or platelets fall below 30 × 10⁹/L.[^10] In sepsis, LMWH is recommended over unfractionated heparin for prophylaxis.[^12]
- **Antithrombin and recombinant thrombomodulin:** the Japanese 2024 guideline recommends them for septic DIC.[^8] SCARLET showed no significant mortality benefit for thrombomodulin.[^11]
- **PCC and rFVIIa:** add thrombotic risk in DIC; not routine.
- **Monitor:** platelets, PT, fibrinogen and D-dimer every 6–12 h in active DIC.

> [!warn] **Pitfall:** Tranexamic acid in septic DIC blocks the only system still clearing microthrombi and can worsen organ failure.

## Trauma-induced coagulopathy {#tic toc="TIC"}

TIC is present on arrival in about one in four severely injured patients, often before any fluid is given. Tissue injury and shock together drive it; either one alone does much less.[^4]

::: figure fig-tic alt="Trauma-induced coagulopathy: injury and shock cause endotheliopathy, early bleeding then late clotting, with a graph of tPA and PAI-1 over 24 hours"
Figure 8. TIC from injury to late thrombosis, with the fibrinolytic time-course.[^4][^5]
<svg viewBox="0 0 420 628">
<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker><marker id="gr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--orange)"/></marker><marker id="st" viewBox="0 0 6 12" refX="3" refY="6" markerWidth="5" markerHeight="10" orient="auto"><path d="M3,0 L3,12" stroke="var(--red)" stroke-width="3" fill="none"/></marker></defs>
<rect x="4" y="4" width="130" height="44" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="69" y="22" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Tissue injury</text><text x="69" y="38" font-size="11" fill="var(--ink)" text-anchor="middle">TF, DAMPs</text>
<rect x="143" y="4" width="130" height="44" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="208" y="22" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Shock</text><text x="208" y="38" font-size="11" fill="var(--ink)" text-anchor="middle">hypoperfusion</text>
<rect x="282" y="4" width="134" height="44" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="349" y="22" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Resuscitation</text><text x="349" y="38" font-size="11" fill="var(--ink)" text-anchor="middle">dilution, cold fluid</text>
<path d="M69,48 L69,58 L150,58 L150,74" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M208,48 L208,74" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M349,48 L349,74" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="74" width="268" height="64" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="138" y="95" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">Endotheliopathy</text><text x="138" y="110" font-size="11" fill="var(--ink)" text-anchor="middle">glycocalyx shed, tPA released</text><text x="138" y="125" font-size="11" fill="var(--ink)" text-anchor="middle">protein C activated</text>
<rect x="282" y="74" width="134" height="64" rx="9" fill="var(--orange-l)" stroke="var(--orange)" stroke-width="1.5"/><text x="349" y="95" font-size="12" font-weight="700" fill="var(--orange)" text-anchor="middle">Lethal diamond</text><text x="349" y="110" font-size="11" fill="var(--ink)" text-anchor="middle">cold, acidosis, low</text><text x="349" y="125" font-size="11" fill="var(--ink)" text-anchor="middle">Ca²⁺, coagulopathy</text>
<path d="M138,138 L138,158" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<path d="M349,138 L349,148 L280,148 L280,158" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="158" width="412" height="62" rx="9" fill="var(--red-l)" stroke="var(--red)" stroke-width="1.5"/><text x="210" y="178" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">EARLY TIC: within 6 h, bleeds</text><text x="210" y="193" font-size="11" fill="var(--ink)" text-anchor="middle">fibrinogen falls first, platelets dysfunctional</text><text x="210" y="208" font-size="11" fill="var(--ink)" text-anchor="middle">thrombin generation low, fibrinolysis high</text>
<path d="M210,220 L210,240" stroke="var(--muted)" stroke-width="2" fill="none" marker-end="url(#ar)"/>
<rect x="4" y="240" width="412" height="48" rx="9" fill="var(--blue-l)" stroke="var(--blue)" stroke-width="1.5"/><text x="210" y="260" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">LATE TIC: after 24 h, clots</text><text x="210" y="276" font-size="11" fill="var(--ink)" text-anchor="middle">fibrinolysis shutdown, VTE, multiple organ failure</text>
<text x="210" y="316" font-size="12" font-weight="700" fill="var(--ink)" text-anchor="middle">FIBRINOLYSIS AFTER INJURY (schematic)</text>
<rect x="44" y="334" width="90" height="222" fill="var(--green-l)"/>
<text x="89" y="349" font-size="11" font-weight="700" fill="var(--green)" text-anchor="middle">TXA window</text>
<text x="89" y="364" font-size="11" fill="var(--green)" text-anchor="middle">0 to 3 h</text>
<path d="M44,330 V556 H410" stroke="var(--muted)" stroke-width="1.5" fill="none"/>
<path d="M44,546 C56,400 66,386 78,388 C104,392 118,500 160,532 C200,548 300,548 404,546" stroke="var(--red)" stroke-width="3" fill="none"/>
<path d="M44,548 C80,548 96,540 104,530 C140,470 160,396 200,392 C260,388 330,404 404,436" stroke="var(--blue)" stroke-width="3" fill="none"/>
<text x="138" y="410" font-size="12" font-weight="700" fill="var(--red)" text-anchor="middle">tPA</text>
<text x="250" y="380" font-size="12" font-weight="700" fill="var(--blue)" text-anchor="middle">PAI-1</text>
<text x="318" y="470" font-size="11" fill="var(--blue)" text-anchor="middle">shutdown by 12 h</text>
<text x="318" y="486" font-size="11" fill="var(--blue)" text-anchor="middle">in most patients</text>
<path d="M44,556 v5" stroke="var(--muted)" stroke-width="1.5" fill="none"/><text x="44" y="574" font-size="11" fill="var(--ink)" text-anchor="middle">0</text>
<path d="M104,556 v5" stroke="var(--muted)" stroke-width="1.5" fill="none"/><text x="104" y="574" font-size="11" fill="var(--ink)" text-anchor="middle">2</text>
<path d="M134,556 v5" stroke="var(--muted)" stroke-width="1.5" fill="none"/><text x="134" y="574" font-size="11" fill="var(--ink)" text-anchor="middle">3</text>
<path d="M192,556 v5" stroke="var(--muted)" stroke-width="1.5" fill="none"/><text x="192" y="574" font-size="11" fill="var(--ink)" text-anchor="middle">6</text>
<path d="M272,556 v5" stroke="var(--muted)" stroke-width="1.5" fill="none"/><text x="272" y="574" font-size="11" fill="var(--ink)" text-anchor="middle">12</text>
<path d="M384,556 v5" stroke="var(--muted)" stroke-width="1.5" fill="none"/><text x="384" y="574" font-size="11" fill="var(--ink)" text-anchor="middle">24</text>
<text x="224" y="592" font-size="11" fill="var(--ink)" text-anchor="middle">hours from injury</text>
<text x="210" y="614" font-size="11" font-weight="700" fill="var(--red)" text-anchor="middle">After 3 h, tranexamic acid increases bleeding deaths</text>
</svg>
:::

### Mechanisms in order of bedside importance

1. **Fibrinogen depletion:** the first factor to reach a critical level.
2. **Hyperfibrinolysis:** shock releases tPA and overwhelms PAI-1.
3. **Platelet dysfunction:** in up to half of patients, with a normal count.
4. **Endotheliopathy:** the glycocalyx sheds syndecan-1 and heparan sulfate, a possible source of autoheparinisation.
5. **Protein C activation:** cleaves Va and VIIIa; its exact weight in human TIC is still debated.
6. **Amplifiers:** each 1 °C fall cuts factor function by about 10%; a pH fall from 7.4 to 7.2 more than halves protease activity; citrate lowers calcium; crystalloid dilutes.[^4][^14]

### Early versus late TIC

| Feature | Early (within 6 h) | Late (after 24 h) |
| --- | --- | --- |
| State | Hypocoagulable | Hypercoagulable |
| Main driver | Shock | Tissue injury, inflammation |
| Fibrinolysis | High | Shut down (PAI-1) |
| Death from | Haemorrhage | VTE, organ failure, brain injury |
| Priority | Stop bleeding, TXA, fibrinogen | Start thromboprophylaxis |

### Fibrinolysis phenotypes by TEG LY30

::: dist
- Shutdown, LY30 ≤0.8% | 17 | 17% died {bg=blue}
- Physiologic, LY30 0.81–2.9% | 3 | 3% died {bg=green}
- Hyperfibrinolysis, LY30 ≥3% | 44 | 44% died {bg=red}
:::

Of 180 severely injured patients, 64% were in shutdown, 18% physiologic and 18% hyperfibrinolytic. Mortality is U-shaped: both extremes die more, early from bleeding or late from organ failure.[^15]
{: .small}

### Management

::: steps
- **Detect**PT ratio >1.2 marks TIC; >1.5 is severe. Send Clauss fibrinogen and TEG or ROTEM on arrival.
- **TXA**1 g over 10 min, then 1 g over 8 h, within 3 h of injury. Do not wait for a viscoelastic result.
- **Stop bleeding**Tourniquet, binder, damage control surgery, embolisation. Limit crystalloid.
- **Balanced products**Plasma to red cells at least 1:2 with early platelets, or fibrinogen with red cells.
- **Fibrinogen**If ≤1.5 g/L give 3–4 g concentrate or 15–20 units of cryoprecipitate.
- **Platelets**Keep >50 × 10⁹/L; >100 × 10⁹/L with traumatic brain injury.
- **Physiology**Normothermia, ionised calcium 1.1–1.3 mmol/L with calcium chloride, restore perfusion.
- **Switch**Pharmacological thromboprophylaxis within 24 h of bleeding control.
:::

All steps follow the European trauma guideline.[^14]
{: .small}

### DIC versus TIC

| Feature | DIC (septic) | Early TIC |
| --- | --- | --- |
| Trigger | Tissue factor on monocytes and endothelium | Shock plus tissue injury |
| Onset | Hours to days | Minutes |
| Microthrombi | Yes | Not a feature early |
| Fibrinolysis | Suppressed | Enhanced |
| Platelet count | Falls early | Falls late; function fails first |
| Fibrinogen | Normal or high at first | Low first |
| Tranexamic acid | No | Yes, within 3 h |
| Heparin | Prophylaxis if not bleeding | After bleeding control |

## Other coagulopathies and mimics {#other toc="Other causes"}

| Condition | PT | aPTT | Platelets | Fibrinogen | D-dimer | Clue |
| --- | --- | --- | --- | --- | --- | --- |
| DIC | ↑ | ↑ | ↓ | ↓ or normal | ↑↑ | Factor VIII low |
| Liver failure | ↑ | ↑ | ↓ | ↓ late | ↑ | Factor VIII normal or high |
| Vitamin K deficiency | ↑↑ | Normal or ↑ | Normal | Normal | Normal | Factor V normal |
| Dilution | ↑ | ↑ | ↓ | ↓ | Normal or ↑ | Crystalloid or red cells alone |
| Heparin | Normal | ↑↑ | Normal | Normal | Normal | TT very long |
| Primary hyperfibrinolysis | ↑ | ↑ | Normal | ↓↓ | Normal or ↑ | High LY30, very high FDP |
| TTP / HUS | Normal | Normal | ↓↓ | Normal | Normal or ↑ | Schistocytes; ADAMTS13 <10% in TTP |
| HIT | Normal | Normal | ↓ | Normal | ↑ | Fall on day 5–10 of heparin; clots |
| Viper bite (VICC) | ↑↑ | ↑↑ | Normal or ↓ | ↓↓ | ↑↑ | Rapid onset; clears with antivenom |

::: grid g2
::: card orange
#### Liver failure: rebalanced, not auto-anticoagulated

- Procoagulants **and** protein C, protein S and antithrombin fall together; VWF and factor VIII rise.
- INR does not predict bleeding or protect from VTE.
- No prophylactic plasma for a number; no withholding of thromboprophylaxis for a raised INR.[^13][^23]
:::

::: card green
#### Vitamin K deficiency

- Causes: broad-spectrum antibiotics, fasting, cholestasis, malabsorption, warfarin, superwarfarin rodenticide.
- INR starts to fall within 6–12 h of IV vitamin K.
- No response points to liver disease.
:::

::: card red
#### Venom-induced consumption coagulopathy

- Toxins activate factor X, prothrombin or fibrinogen **directly**, without tissue factor.
- Fibrinogen vanishes and D-dimer is very high, yet systemic microthrombi are not a feature, so it is not true DIC.[^22]
- Antivenom is the treatment; plasma does not neutralise venom. No heparin, no antifibrinolytic.
- Falling platelets, haemolysis and AKI after recovery of the INR mean thrombotic microangiopathy.
:::

::: card purple
#### ECMO and mechanical support

- High shear unfolds VWF: **acquired von Willebrand syndrome**. PT and aPTT are normal and the patient oozes.
- The circuit consumes fibrinogen, platelets and antithrombin.
- A sudden D-dimer rise with falling fibrinogen suggests a clotting oxygenator: change it.
:::
:::

### Inherited defects worth knowing

| Defect | Screen | Treatment |
| --- | --- | --- |
| Haemophilia A (VIII), B (IX) | Long aPTT | Factor VIII or IX; bypassing agent if inhibitor |
| Von Willebrand disease | Often normal, or long aPTT | Desmopressin (type 1), VWF–VIII concentrate |
| Factor VII deficiency | Long PT only | rFVIIa or VII concentrate |
| Factor XIII deficiency | **All normal**; delayed bleeding | XIII concentrate or cryoprecipitate |
| Factor V Leiden | Normal | Va resists protein C: venous thrombosis |
| Protein C, S or antithrombin deficiency | Normal | Venous thrombosis; anticoagulate |

## Drugs and products on the map {#drugs toc="Drugs and reversal"}

| Drug | Target | Monitor | Reversal |
| --- | --- | --- | --- |
| Unfractionated heparin | Antithrombin → IIa and Xa equally | aPTT, anti-Xa | Protamine 1 mg per 100 units |
| LMWH | Antithrombin → mainly Xa | Anti-Xa | Protamine: partial |
| Fondaparinux | Antithrombin → Xa only | Anti-Xa | None specific |
| Argatroban, bivalirudin | Thrombin directly | aPTT | Stop; short half-life |
| Dabigatran | Thrombin directly | TT, dilute TT | Idarucizumab 5 g |
| Apixaban, rivaroxaban, edoxaban | Xa directly | Calibrated anti-Xa | PCC 25–50 U/kg; andexanet where available |
| Warfarin | II, VII, IX, X synthesis | INR | PCC plus vitamin K 5–10 mg IV |
| Alteplase, tenecteplase | Plasminogen → plasmin | Fibrinogen | Stop; cryoprecipitate, tranexamic acid |

Andexanet alfa left the US market in December 2025 after a randomised trial showed more thrombosis (14.6% versus 6.9%); PCC is now the default for factor Xa inhibitor bleeding there.[^14][^25]
{: .small}

| Product | Contains | Does not contain |
| --- | --- | --- |
| FFP | All factors, protein C and S, antithrombin | Enough fibrinogen in a small volume |
| Cryoprecipitate | Fibrinogen, VIII, VWF, XIII | II, VII, IX, X |
| 4-factor PCC | II, VII, IX, X, protein C and S | Fibrinogen, V, VIII |
| Fibrinogen concentrate | Fibrinogen | Everything else |

> [!warn] **Pitfall:** Many 4-factor PCC products contain heparin. Do not give them in heparin-induced thrombocytopenia.

## Trials that shaped practice {#trials toc="Trials"}

::: grid g2
::: trial
tag benefit: Benefit
t: CRASH-2
meta: Tranexamic acid in bleeding trauma · Lancet 2010 · 20 211 adults, 274 hospitals
row: **P** trauma with or at risk of significant bleeding, within 8 h. **I** TXA 1 g then 1 g over 8 h. **C** placebo. **O** in-hospital death within 4 weeks.
row: **Result:** all-cause death 14.5% versus 16.0% (RR 0.91). Bleeding death fell if given within 3 h (RR 0.68 within 1 h) and rose if given after 3 h (RR 1.44).[^16][^17]
take: **Take-home:** give TXA early; never start it after 3 h.
:::

::: trial
tag neutral: Neutral
t: PATCH-Trauma
meta: Prehospital tranexamic acid · NEJM 2023 · 1310 adults at risk of TIC
row: **P** major trauma at risk of TIC. **I** prehospital TXA 1 g then 1 g over 8 h. **C** placebo. **O** survival with favourable function at 6 months.
row: **Result:** 53.7% versus 53.5% (RR 1.00). Death at 28 days was 17.3% versus 21.8%.[^18]
take: **Take-home:** early deaths fell but good functional survival did not rise.
:::

::: trial
tag harm: Harm
t: PROCOAG
meta: 4-factor PCC in trauma · JAMA 2023 · 324 patients analysed, France
row: **P** trauma at risk of massive transfusion. **I** 4F-PCC 25 IU/kg. **C** saline. **O** blood products in 24 h.
row: **Result:** 12 versus 11 units, no difference. Thromboembolism 35% versus 24%.[^19]
take: **Take-home:** no empirical PCC.
:::

::: trial
tag harm: Harm
t: TAP
meta: Empirical 4-factor PCC in trauma · J Trauma Acute Care Surg 2026 · 868 patients, stopped early
row: **P** trauma predicted to need large-volume transfusion. **I** 4F-PCC 2000 or 3000 IU. **C** placebo. **O** death at 6 h.
row: **Result:** 7.2% versus 4.1%; difference 2.8 points against PCC, 95% credible interval −0.1 to 5.8. Renal replacement was more frequent with PCC (RR 1.82).[^20]
take: **Take-home:** confirms PROCOAG; keep PCC for a proven factor deficit or anticoagulant reversal.
:::

::: trial
tag neutral: Neutral
t: CRYOSTAT-2
meta: Early empirical cryoprecipitate · JAMA 2023 · 1604 patients, UK and US
row: **P** trauma with major haemorrhage protocol activation. **I** 3 pools of cryoprecipitate (6 g fibrinogen) plus standard care. **C** standard care. **O** 28-day death.
row: **Result:** 25.3% versus 26.1%.[^21]
take: **Take-home:** replace fibrinogen when it is low, not blindly.
:::

::: trial
tag neutral: Neutral
t: SCARLET
meta: Thrombomodulin in septic coagulopathy · JAMA 2019 · 800 patients analysed, 26 countries
row: **P** sepsis-associated coagulopathy with organ failure. **I** recombinant thrombomodulin for 6 days. **C** placebo. **O** 28-day death.
row: **Result:** 26.8% versus 29.4% (P = 0.32).[^11]
take: **Take-home:** not standard care outside Japan.
:::

::: trial
tag neutral: Neutral
t: HALT-IT
meta: Tranexamic acid in GI bleeding · Lancet 2020 · 12 009 patients
row: **P** significant upper or lower GI bleeding. **I** TXA 1 g then 3 g over 24 h. **C** placebo. **O** bleeding death within 5 days.
row: **Result:** 4% versus 4%. Venous thromboembolism 0.8% versus 0.4%.[^24]
take: **Take-home:** no TXA for GI bleeding.
:::
:::

## Exam one-liners {#pitfalls toc="One-liners"}

- Factor with the shortest half-life: **VII**. Longest: **XIII**.
- Factor that separates liver failure from DIC: **VIII**.
- Factor that separates liver failure from vitamin K deficiency: **V**.
- Long aPTT with no bleeding: **XII deficiency** or **lupus anticoagulant**.
- Normal PT, aPTT, TT and platelets but delayed bleeding: **XIII deficiency**.
- First factor to fall critically in trauma: **fibrinogen**.
- Best single marker of clot formation plus lysis: **D-dimer**.
- DIC with the lowest fibrinogen and highest bleeding risk: **APL**. Start ATRA on suspicion.
- Marker of shed glycocalyx in TIC: **syndecan-1**.
- Fibrinolytic inhibitor that defines septic DIC: **PAI-1**.

> [!warn] **Pitfall:** A platelet count that has halved to 160 × 10⁹/L in septic shock is consumption, even though the number is normal. Watch the slope.

> [!warn] **Pitfall:** Correcting an INR of 1.8 with plasma before a line in a stable cirrhotic adds volume and portal pressure without lowering bleeding risk.

## Sources {#sources}

Retrieved 2026-12-26. Article metadata and abstracts from PubMed.
{: .small}

::: refs
1. [Overview of Hemostasis, MSD Manual Professional, reviewed 2025](https://www.msdmanuals.com/professional/hematology-and-oncology/hemostasis/overview-of-hemostasis)
2. [Palta S, et al. Overview of the coagulation system. Indian J Anaesth 2014;58:515-523](https://pmc.ncbi.nlm.nih.gov/articles/PMC4260295/)
3. [Screening tests and treatment of inherited coagulation deficiencies, MSD Manual Professional](https://www.msdmanuals.com/professional/multimedia/table/screening-laboratory-test-results-and-treatment-of-inherited-blood-coagulation-deficiency)
4. [Moore EE, et al. Trauma-induced coagulopathy. Nat Rev Dis Primers 2021;7:30](https://doi.org/10.1038/s41572-021-00264-3)
5. [Levy JH, Iba T. Fibrinolytic changes in critical illnesses. Juntendo Med J 2024](https://doi.org/10.14789/ejmj.JMJ24-0035-P)
6. [Coagulation abnormalities in critically ill patients, Table 2. Crit Care 2006](https://ccforum.biomedcentral.com/articles/10.1186/cc4975/tables/2)
7. [Updated definition and scoring of DIC in 2025: ISTH SSC communication. J Thromb Haemost 2025;23:2356-2362](https://www.jthjournal.org/article/S1538-7836%2825%2900220-X/fulltext)
8. [Early-phase DIC in emergency and critical care: criteria compared. JMA J 2026](https://doi.org/10.31662/jmaj.2026-0282)
9. [Wada H, et al. Harmonised ISTH guidance for diagnosis and treatment of DIC. J Thromb Haemost 2013](https://doi.org/10.1111/jth.12155)
10. [Squizzato A, et al. Supportive management strategies for DIC: international consensus. Thromb Haemost 2016;115:896-904](https://doi.org/10.1160/TH15-09-0740)
11. [Vincent JL, et al. SCARLET. JAMA 2019;321:1993-2002](https://doi.org/10.1001/jama.2019.5358)
12. [Surviving Sepsis Campaign adult guidelines 2026. Intensive Care Med](https://link.springer.com/article/10.1007/s00134-026-08361-1)
13. [Disseminated intravascular coagulation, MSD Manual Professional](https://www.msdmanuals.com/professional/hematology-and-oncology/coagulation-disorders/disseminated-intravascular-coagulation-dic)
14. [Rossaint R, et al. European trauma bleeding guideline, sixth edition. Crit Care 2023;27:80](https://doi.org/10.1186/s13054-023-04327-7)
15. [Moore HB, et al. Hyperfibrinolysis, physiologic fibrinolysis and shutdown. J Trauma Acute Care Surg 2014;77:811-817](https://doi.org/10.1097/TA.0000000000000341)
16. [CRASH-2 collaborators. Lancet 2010](https://doi.org/10.1016/S0140-6736%2810%2960835-5)
17. [CRASH-2: importance of early treatment. Lancet 2011](https://doi.org/10.1016/S0140-6736%2811%2960278-X)
18. [PATCH-Trauma. N Engl J Med 2023;389:127-136](https://doi.org/10.1056/NEJMoa2215457)
19. [Bouzat P, et al. PROCOAG. JAMA 2023](https://doi.org/10.1001/jama.2023.4080)
20. [Jansen JO, et al. TAP: early empiric 4-factor PCC in trauma. J Trauma Acute Care Surg 2026](https://doi.org/10.1097/TA.0000000000005259)
21. [Davenport R, et al. CRYOSTAT-2. JAMA 2023](https://doi.org/10.1001/jama.2023.21019)
22. [Isbister GK. Snakebite does not cause DIC. Semin Thromb Hemost 2010;36:444-451](https://doi.org/10.1055/s-0030-1254053)
23. [Lisman T, Porte RJ. Rebalanced hemostasis in liver disease. Blood 2010;116:878-885](https://doi.org/10.1182/blood-2010-02-261891)
24. [HALT-IT collaborators. Lancet 2020;395:1927-1936](https://doi.org/10.1016/S0140-6736%2820%2930848-5)
25. [AABB: factor Xa reversal agent withdrawn from US market, December 2025](https://www.aabb.org/news-resources/news/article/2025/12/23/astrazeneca-withdraws-factor-xa-reversal-agent-from-u.s.-market)
26. [Orfeo T, et al. The tissue factor requirement in blood coagulation. J Biol Chem 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1369052/)
27. [Levi M, et al. British guideline on DIC. Br J Haematol 2009](https://pubmed.ncbi.nlm.nih.gov/19222477/)
:::

## Flashcards — tap to reveal {#recall toc="Flashcards"}

::: flashcards from=items
:::
