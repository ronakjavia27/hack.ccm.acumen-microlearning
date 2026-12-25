# Antibiotic card generator

Source of the cards behind the Antibiotics page. The content is in the Python files; the JSON beside them is output.
A hand edit to a JSON file is lost at the next build.

```bash
python scripts/abx_cards/build.py          # rebuild and write the four portal files into antibiotic_cards/
python scripts/test_abx.py                 # check them
```

| File | Holds |
| --- | --- |
| `generator/data.py` | The 12 pilot cards and their drugs; rulings and source patches at the end |
| `generator/newbugs.py`, `newbugs2.py`, `pilotext.py`, `base.py` | The 28 later bugs and 24 later drugs |
| `generator/build.py`, `build_full.py` | Write the pilot files, then the later ones (`build_full.py` holds the later rulings) |
| `generator/blind-pilot.json`, `blind-new.json`, `blind-batch1.json`, `blind-batch2.json`, `blind-batch3.json`, `blind-batch4.json` | Answers of the blind second checks |
| `generator/rulings-24dec.json` | Rows whose difference the owner ruled on, 24 Dec 2026 (`[bug, drug, site]`) |
| `*.json` | Output. `bugs-new.json` must stay committed: the CLSI table reads it before the build rewrites it |

## What the portal gets

The pilot cards plus the bugs and drugs named in `BATCH_BUGS` and `BATCH_DRUGS` at the top of `build.py`, every
loaded bug with every loaded drug. To load a batch, add its ids there, add its drugs to `DRUG_ORDER`, list its bugs
in `_DECKS` (`portal/abx.py`) and draw its organisms (`LOOK` in `portal_static/abx.js`).

## Two files that are not in git

`generator/clsi_table.py` and `generator/clsipatch.py` come from a licensed copy of CLSI M100 (Appendix B), so they
are ignored by git and the build stops without them. The only lasting copy is in the owner's private
"Antibiotic roulette hand-off" artifact (`generator/clsi_table.py.txt`, `clsipatch.py.txt`; drop the `.txt`).
Cite CLSI on cards; do not reproduce its tables.

## Rules

- No card is signed until `signoff.by` and `signoff.on` are filled, on the owner's own word. Sign-offs live in `signoff.json` (name, date, signed ids, held ids) and `build.py` applies them to the card files, so a rebuild keeps them; the draft files stay unsigned.
- No invented figure, source or verdict. A pair with no source stays ungraded.
- No hedge wording on cards; the only caveat is "Confirm with local protocol". No doses.
