/* Line drawings for the Practical tiles (Topics > Practical). One per tile, keyed by the tile title (bundle `system`).
   viewBox 0 0 120 90. Strokes and fills come from CSS (.art in redefined.css): class "f" = pale tint, "g" = deeper tint, "w" = paper.
   A tile whose title is not listed (new or renamed in the console) falls back to "_". They are pictograms, not teaching figures. */
window.PRACTICAL_ART={
'Laryngoscopy & Intubation Adjuncts':
 '<rect class="f" x="74" y="8" width="17" height="47" rx="4"/><path d="M74 13h17M78 19v29M82.500 19v29M87 19v29M74 51h17"/><path class="g" d="M72 55h21v11H72z"/>'+
 '<path class="f" d="M72 58C56 60 38 57 22 45c-2-1.500-4 .5-2.500 2.500C31 62 51 69 72 66z"/><path d="M72 62C56 63 42 60 31 53"/><circle class="w" cx="39" cy="56" r="2.200"/>',
'Supraglottic Airways & Tubes':
 '<path class="f" d="M40 62C50 53 64 38 71 20l10 4C74 44 62 59 50 69z"/><path class="w" d="M70 14l14 5-3 8-14-5z"/><path d="M71.500 9l12 4.500-1.500 4.500-12-4.500z"/>'+
 '<path class="g" d="M13 66c0-11 11-19 23-17 11 2 17 9 15 18-2 10-12 15-23 14-9-1-15-7-15-15z"/><path class="w" d="M21 66c0-6 7-11 15-10 6 1 10 5 9 11-1 6-7 9-14 8-6-.5-10-4-10-9z"/><path d="M29 59l-2 14M35 58l-2 16M41 60l-3 12"/>'+
 '<path d="M52 66c14 8 28 8 40 0"/><ellipse class="f" cx="99" cy="62" rx="8" ry="5"/><path d="M106.500 60l6-2"/>',
'Airway Adjuncts & Rescue':
 '<path class="f" d="M58 24h15c4 0 6 3 6 6v20c0 5-3 9-7 11l-2 7h-8l-2-7c-4-2-7-6-7-11V29c0-3 2-5 5-5z"/><path class="g" d="M57 9h17v15H57z"/><path d="M61 9V5h9v4M79 33l9-6"/><circle class="w" cx="66" cy="37" r="4.500"/><path d="M53 49h-7v-5"/>'+
 '<path d="M66 68c0 12-9 16-19 14-15-3-28-14-27-30 1-13 14-18 20-9 4 7-1 13-7 12"/><path d="M66 68v3"/>',
'Oxygen Delivery & Manual Ventilation':
 '<path class="f" d="M43 41c1-14 12-22 27-22 14 0 23 9 23 22s-9 22-23 22c-15 0-26-8-27-22z"/><path d="M54 25c-4 10-4 22 0 32M64 20c-4 13-4 29 0 42M76 20c4 13 4 29 0 42M86 26c3 9 3 21 0 30"/>'+
 '<path class="g" d="M31 34h12v14H31z"/><path d="M35 34v-8h5v8"/><path class="f" d="M26 26c-12 3-18 9-18 15s6 12 18 15c3 1 5-1 5-4V30c0-3-2-5-5-4z"/><path d="M14 33c-2 5-2 11 0 16"/>'+
 '<path d="M93 41h6"/><path class="w" d="M99 33c8-2 13 1 13 8s-5 10-13 8z"/><path d="M96 46c0 14-8 26-22 32"/>',
'Neuromonitoring':
 '<path class="f" d="M30 47c-2-19 11-34 31-34 19 0 32 13 31 31 0 11-6 18-14 19H45c-8-1-14-7-15-16z"/><path d="M61 13v50M45 25c6 1 8 7 4 12M39 44c6-3 11 0 12 6M54 52c-3 2-4 6-3 11M77 25c-6 1-8 7-4 12M83 44c-6-3-11 0-12 6M68 52c3 2 4 6 3 11"/>'+
 '<path class="g" d="M76 5l7 3-3 7-7-3z"/><path d="M76.500 13.500L70 30"/><path d="M10 80h22l4-4 5 4 4-15 5 11 4-6 4 10 4-15 5 11 4-6 4 10h35"/>',
'Pleural, Airway & GI-Bleeding Procedures':
 '<path class="f" d="M37 58h48v20a4 4 0 0 1-4 4H41a4 4 0 0 1-4-4z"/><path d="M41 26h40a4 4 0 0 1 4 4v48a4 4 0 0 1-4 4H41a4 4 0 0 1-4-4V30a4 4 0 0 1 4-4z"/><path class="g" d="M43 18h36v8H43z"/>'+
 '<path class="w" d="M52 12v58h5V12"/><path d="M54.500 12C54 5 44 4 34 8c-9 4-15 3-22-1"/><path d="M69 32V10h16"/><path d="M37 58h15M57 58h28"/><circle cx="63" cy="66" r="1.800"/><circle cx="67" cy="60.500" r="1.300"/><circle cx="60.500" cy="73" r="1.300"/><path d="M79 40h6M81 47h4M79 54h6"/>',
'Vascular, Neuraxial & Enteral Access':
 '<path class="f" d="M50 20h42c5 0 8 3 8 8v5c0 5-3 8-8 8H50z"/><path class="g" d="M42 23h8v15h-8z"/><path class="f" d="M76 41h16l5 26c.6 3-1 5-4 5H82c-2 0-4-1-4-4z"/><path d="M75 47c-4 0-5 4-3 8"/><path d="M88 26h6M56 26v9M62 26v9M68 26v9"/>'+
 '<path class="w" d="M34 26h8v9h-8z"/><path d="M34 30.500H15l-5 0M15 29l-5 1.500 5 1.500"/><path class="f" d="M8 16c5 9 5 20 0 29M2 14c4 10 4 23 0 33"/>',
'Point-of-Care Lab & Metabolic Monitoring':
 '<rect class="f" x="14" y="10" width="92" height="58" rx="6"/><rect class="w" x="21" y="17" width="78" height="44" rx="3"/><path class="g" d="M44 39c6-1 10-14 22-15 12-.5 18 4 26 10v10c-8 6-14 10.500-26 10-12-1-16-14-22-15z"/><path d="M26 39h18"/><path d="M44 39c6-1 10-14 22-15 12-.5 18 4 26 10M44 39c6 1 10 14 22 15 12 .5 18-4 26-10"/>'+
 '<path d="M50 68l-3 12M70 68l3 12M38 80h44"/>',
'Pressure & Temperature Management':
 '<path class="f" d="M29 14a7 7 0 0 1 14 0v38a14 14 0 1 1-14 0z"/><circle class="g" cx="36" cy="64" r="8"/><path d="M36 56V28M43 20h5M43 28h5M43 36h5M43 44h5"/>'+
 '<circle class="f" cx="83" cy="42" r="23"/><circle class="w" cx="83" cy="42" r="17"/><path d="M71 49a14 14 0 1 1 24 0M83 42l8-9"/><circle cx="83" cy="42" r="1.800"/><path d="M83 65v7c0 6-6 8-14 8H58"/>',
'Infusion, Feeding & Warming Devices':
 '<rect class="f" x="16" y="36" width="88" height="40" rx="6"/><rect class="w" x="24" y="44" width="36" height="17" rx="2"/><path d="M29 52.500h13M46 52.500h8"/><circle class="g" cx="72" cy="52" r="4"/><circle class="g" cx="86" cy="52" r="4"/><path d="M68 66h24M26 68h30"/>'+
 '<path class="w" d="M34 16h40v14H34z"/><path class="g" d="M34 16h24v14H34z"/><path d="M58 16v14M58 23h32M90 15v16M34 20h-6v6h6M28 23H14C8 23 7 27 7 32v24M74 12v22M42 16v4M48 16v4M54 16v4"/><path d="M90 31v5M95 36V19h-5"/>',
'Invasive Pressure Monitoring':
 '<rect class="f" x="10" y="12" width="100" height="56" rx="6"/><rect class="w" x="17" y="19" width="86" height="42" rx="3"/><path class="g" d="M22 54h4c3 0 4-26 7-26 4 0 5 13 8 15 2-1.500 3-1.500 5 0 3 3 5 9 8 11h3c3 0 4-26 7-26 4 0 5 13 8 15 2-1.500 3-1.500 5 0 3 3 5 9 8 11h5"/>'+
 '<path d="M45 68v8M75 68v8M34 78h52"/>',
'Cardiac Output Monitors':
 '<path d="M18 10v64h90"/><path class="g" d="M28 74c7 0 9-6 12-22 4-21 8-34 15-34 9 0 12 20 20 34 6 11 14 18 27 22z"/><path d="M14 22h4M14 38h4M14 54h4M40 74v4M62 74v4M84 74v4"/><path d="M55 18v56" stroke-dasharray="3 4"/>',
'Tissue Oxygenation & Ultrasound':
 '<path class="g" d="M47 5h26c3 0 5 2 5 5l-3 14H45l-3-14c0-3 2-5 5-5z"/><path class="f" d="M45 24h30l7 8c-13 7-31 7-44 0z"/><path d="M60 5V1"/><path class="f" d="M39 39c13 6 29 6 42 0l18 34c-24 14-54 14-78 0z"/><path d="M33 51c17 8 37 8 54 0M27 62c21 10 45 10 66 0"/><path class="w" d="M52 64c0-5 5-8 10-7s8 5 6 9-6 5-10 4-6-3-6-6z"/>',
'ECMO & Mechanical Circulatory Support':
 '<path class="g" d="M84 12l18 18-18 18-18-18z"/><path d="M75 30h18M79 25h10M79 35h10"/><circle class="f" cx="38" cy="58" r="17"/><circle class="w" cx="38" cy="58" r="5"/><path d="M38 53c1-5 5-7 10-6M43 58c5 1 7 5 6 10M38 63c-1 5-5 7-10 6M33 58c-5-1-7-5-6-10"/>'+
 '<path d="M8 14c0 26 2 44 13 44M38 41c0-14 10-11 28-11M102 30c10 0 11 12 11 22v28"/><path d="M8 20l-3 4h6zM113 72l-3-4h6z"/><path d="M84 12V5h10"/>',
'Defibrillation & Pacing':
 '<path d="M46 16v-4c0-3 2-5 5-5h28c3 0 5 2 5 5v4"/><rect class="f" x="30" y="16" width="70" height="50" rx="7"/><rect class="w" x="37" y="23" width="38" height="25" rx="3"/><path d="M41 37h6l3-8 4 14 3-6h14"/><circle class="g" cx="87" cy="30" r="5.500"/><path d="M82 45h11M82 51h11M38 56h36"/>'+
 '<path d="M30 54H20c-6 0-7 4-7 9v3"/><path class="g" d="M5 66h17c2 0 3 1 3 3v12c0 2-1 3-3 3H5c-2 0-3-1-3-3V69c0-2 1-3 3-3z"/><path d="M15 69l-5 7h6l-4 6"/>',
'Renal Replacement & Blood Purification':
 '<rect class="f" x="45" y="20" width="30" height="50"/><path d="M52 20v50M57 20v50M63 20v50M68 20v50"/><path class="g" d="M42 11h36v9H42zM42 70h36v9H42z"/><path class="w" d="M75 25h9v7h-9zM75 58h9v7h-9z"/>'+
 '<path d="M60 11V6c0-5-6-5-14-5H30C20 1 18 8 18 16v56M60 79v4c0 5-5 5-12 5H30"/><path d="M84 28.500h9c8 0 9 5 9 11V48M84 61.500h9"/><path class="g" d="M94 48h16v17c0 5-3 8-8 8s-8-3-8-8z"/>',
'Viva Toolkit':
 '<path class="f" d="M30 14h48a5 5 0 0 1 5 5v58a5 5 0 0 1-5 5H30a5 5 0 0 1-5-5V19a5 5 0 0 1 5-5z"/><path class="g" d="M43 9h22v10H43z"/><path d="M34 33l3 3 6-6M34 48l3 3 6-6M34 63l3 3 6-6M50 33h23M50 48h16M50 63h10"/>'+
 '<circle class="w" cx="85" cy="64" r="17"/><path d="M85 53v11l7 5M81 43h8M85 43v4"/>',
_:'<path class="f" d="M12 34h96l-8 34a6 6 0 0 1-6 5H26a6 6 0 0 1-6-5z"/><path d="M8 34h104M34 34l22-22M40 34l20-20M56 12l4 2M70 34V18h14v16M77 18v-8"/>'
};
