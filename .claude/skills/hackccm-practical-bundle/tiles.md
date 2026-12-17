# Practical tiles, order bands and slugs

Snapshot of the 86 pages ingested from the five DrNB-viva table-station files. The live list is the console **Bundles** view (filter Kind = practical); this file only records the conventions. Re-derive it from `practical_bundles/*/meta.json` if it looks stale.

## Conventions

* **Tile** = the bundle's `system` string. Pages with the same `system` share a tile; renaming a tile = changing `system:` in every page of it (console: edit each page, Preview, Save).
* **`order`** = `tile * 100 + position`. Tile bands are 100-1799 (tile 1 = 100-199 ... tile 17 = 1700-1799). `00` is a part-intro / comparison page that should sort first; instruments start at `01`. Keep orders unique inside a tile; leave gaps (use 5, 10, 15...) only if you expect to insert pages.
* **Slug** = `pr-<group>-<page>` (lowercase, hyphens): `pr-ecmo-iabp`. Groups used so far: `airway`, `neuro`, `mon`, `haemo`, `ecmo` (the five source files). Toolkit pages end in `-approach` / `-rapid`. A new topic picks a short group (e.g. `pr-icu-...`) and keeps it for the whole set. The slug is permanent once ingested (the page id comes from the generated `uid`, but the slug is how an update finds its page).
* **New tile** = a new `system` value and the next free band (18 -> 1800-1899). The tile appears in the portal as soon as one page exists.

## Current tiles

| Tile | Band | Pages (order: slug) |
|---|---|---|
| 1. Laryngoscopy & Intubation Adjuncts | 100-199 | 100: `pr-airway-common-ground`, 101: `pr-airway-mac`, 102: `pr-airway-miller`, 103: `pr-airway-mccoy`, 104: `pr-airway-vl`, 105: `pr-airway-bougie`, 106: `pr-airway-das` |
| 2. Supraglottic Airways & Tubes | 200-299 | 200: `pr-airway-sga-compared`, 201: `pr-airway-lma`, 202: `pr-airway-igel`, 203: `pr-airway-ett`, 204: `pr-airway-trach` |
| 3. Airway Adjuncts & Rescue | 300-399 | 301: `pr-airway-cuff`, 302: `pr-airway-fob`, 303: `pr-airway-cric`, 304: `pr-airway-aintree` |
| 4. Oxygen Delivery & Manual Ventilation | 400-499 | 401: `pr-airway-o2map`, 402: `pr-airway-venturi`, 403: `pr-airway-nrb`, 404: `pr-airway-hfnc`, 405: `pr-airway-mapleson`, 406: `pr-airway-ambu` |
| 5. Neuromonitoring | 500-599 | 501: `pr-neuro-icp`, 502: `pr-neuro-pbto2`, 503: `pr-neuro-sjvo2`, 504: `pr-neuro-tcd`, 505: `pr-neuro-eeg`, 506: `pr-neuro-pupil`, 507: `pr-neuro-mmm` |
| 6. Pleural, Airway & GI-Bleeding Procedures | 600-699 | 601: `pr-neuro-drain`, 602: `pr-neuro-uwsd`, 603: `pr-neuro-pdt`, 604: `pr-neuro-sb` |
| 7. Vascular, Neuraxial & Enteral Access | 700-799 | 701: `pr-neuro-picc`, 702: `pr-neuro-io`, 703: `pr-neuro-lp`, 704: `pr-neuro-peg` |
| 8. Point-of-Care Lab & Metabolic Monitoring | 800-899 | 801: `pr-mon-vha`, 802: `pr-mon-act`, 803: `pr-mon-abg`, 804: `pr-mon-ic` |
| 9. Pressure & Temperature Management | 900-999 | 901: `pr-mon-iap`, 902: `pr-mon-ttm` |
| 10. Infusion, Feeding & Warming Devices | 1000-1099 | 1001: `pr-mon-pump`, 1002: `pr-mon-ent`, 1003: `pr-mon-rapidinf`, 1004: `pr-mon-warmer`, 1005: `pr-mon-bair` |
| 11. Invasive Pressure Monitoring | 1100-1199 | 1101: `pr-haemo-aline`, 1102: `pr-haemo-cvc`, 1103: `pr-haemo-pac` |
| 12. Cardiac Output Monitors | 1200-1299 | 1201: `pr-haemo-comap`, 1202: `pr-haemo-fr`, 1203: `pr-haemo-picco`, 1204: `pr-haemo-flotrac`, 1205: `pr-haemo-lidco`, 1206: `pr-haemo-odm`, 1207: `pr-haemo-nicom` |
| 13. Tissue Oxygenation & Ultrasound | 1300-1399 | 1301: `pr-haemo-scvo2`, 1302: `pr-haemo-pocus` |
| 14. ECMO & Mechanical Circulatory Support | 1400-1499 | 1401: `pr-ecmo-ecmo`, 1402: `pr-ecmo-iabp`, 1403: `pr-ecmo-impella`, 1404: `pr-ecmo-mcs` |
| 15. Defibrillation & Pacing | 1500-1599 | 1501: `pr-ecmo-defib`, 1502: `pr-ecmo-tcp`, 1503: `pr-ecmo-tvp` |
| 16. Renal Replacement & Blood Purification | 1600-1699 | 1600: `pr-ecmo-rrt-physics`, 1601: `pr-ecmo-crrt`, 1602: `pr-ecmo-filters`, 1603: `pr-ecmo-cath`, 1604: `pr-ecmo-sled`, 1605: `pr-ecmo-pd`, 1606: `pr-ecmo-tpe`, 1607: `pr-ecmo-hp`, 1608: `pr-ecmo-rca` |
| 17. Viva Toolkit | 1700-1799 | 1701: `pr-airway-approach`, 1702: `pr-airway-rapid`, 1703: `pr-neuro-approach`, 1704: `pr-neuro-rapid`, 1705: `pr-mon-approach`, 1706: `pr-mon-rapid`, 1707: `pr-haemo-approach`, 1708: `pr-haemo-rapid`, 1709: `pr-ecmo-approach`, 1710: `pr-ecmo-rapid` |
