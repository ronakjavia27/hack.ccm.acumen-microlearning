# Changelog

Chronological record of **meaningful** changes (features, behaviour, data contracts, infra, docs structure). Newest first. Trivial typo/CSS tweaks do not belong here; use `git log` for those.

**Entry format** (copy for each change):

```
## YYYY-MM-DD — <short title>
- **Type:** feature | fix | refactor | data | infra | docs | security
- **Features:** P-xx, C-xx, G-xx (IDs from FEATURES.md)
- **Summary:** what changed and why (1-3 lines)
- **Files:** key paths
- **Dependencies checked:** upstream/downstream features reviewed (from DEPENDENCY_MAP.md)
- **Verification:** what was run / observed
- **Docs updated:** which docs changed
- **Follow-ups:** open items, migrations, risks (IDs from PROJECT_STATUS.md)
```

---

## 2026-12-07 — Establish dependency-aware documentation and change-management system
- **Type:** docs
- **Features:** all (inventory only; no application code changed)
- **Summary:** Audited the repo against the code and added `docs/ARCHITECTURE.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, this changelog, `PROJECT_STATUS.md`, and two skills (`feature-change`, `architecture-audit`). Root `CLAUDE.md` now makes dependency analysis, regression checks and doc updates mandatory.
- **Files:** `CLAUDE.md`, `PROJECT_STATUS.md`, `docs/*`, `.claude/skills/*`
- **Dependencies checked:** n/a (documentation only)
- **Verification:** import graph generated from the AST; routes enumerated by grep; SPA API calls grep-verified; row counts taken from disk.
- **Docs updated:** all of the above. `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt` deliberately left untouched; known drift is logged as R12.
- **Follow-ups:** security and drift items R1-R14 in `PROJECT_STATUS.md`; none were fixed in this change.

---

## Earlier history (reconstructed from `git log`, high level)

| Date (commit) | Change |
|---|---|
| 2026-12-04 (`93beb72`) | Pearls: full set cached in browser (IndexedDB, `pearl_ver`); pearl card pill/source text fixes |
| 2026-12 (`314d521`) | Skeuomorphic flashcard index card + deck stack; Today activity-monitor trace |
| 2026-12 (`bf2eb77`, `bfa6df3`) | MCQs: option-length equalisation (±10 chars) in generator and console; rewrote the 201 seeded questions |
| 2026-12 (`3d50d9f` … `fc26cfc`) | Hand-seeded MCQ set (201 questions across theory notes), per-system commits |
| 2026-08-07 | Related-links cross-linker (backup `backups/pre_related_links_2026-08-07`) |
| 2026-07-08 | "Major revamp" snapshot (`backups/20260708_…`) |

For anything older use `git log --follow <path>`.
