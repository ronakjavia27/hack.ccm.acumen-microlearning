---
name: architecture-audit
description: Audit hack.CCM for undocumented dependencies, broken data flows, inconsistent calculations, duplicated business logic, outdated documentation, and features that no longer match docs/ARCHITECTURE.md. Read-only by default; reports findings and proposes doc fixes. Use periodically or before large changes. Accepts an optional scope (e.g. "portal", "pipelines", "console", "docs", "data").
---

# architecture-audit

**Read-only.** Do not change application code. You may update the `docs/` files and `PROJECT_STATUS.md` only if the user asks (or approves) after seeing findings. Never push.

Scope = the argument if given, else all checks. Report each finding as: **ID · severity · evidence (`file:line`, command output) · documented claim (if any) · suggested fix**. Mark anything you could not verify as "unverified". Do not report guesses as facts.

## Check 1 — Undocumented / stale dependencies
Rebuild the import graph and diff it against `docs/DEPENDENCY_MAP.md` §1:
```bash
python3 - <<'EOF'
import ast,glob,os
mods=[f for p in ('*.py','acumen_core/*.py','portal/*.py','dashboard/*.py','dashboard/modules/*.py') for f in glob.glob(p)]
local={os.path.splitext(os.path.basename(m))[0] for m in mods}|{'acumen_core','portal','dashboard'}
for m in sorted(mods):
    deps=set()
    for n in ast.walk(ast.parse(open(m).read())):
        if isinstance(n,ast.Import): deps|={a.name for a in n.names if a.name.split('.')[0] in local}
        elif isinstance(n,ast.ImportFrom):
            if n.level: deps.add('.'*n.level+(n.module or ''))
            elif n.module and n.module.split('.')[0] in local: deps.add(n.module)
    print(m,'->',sorted(deps))
EOF
```
Also check non-import couplings: subprocess calls (`grep -n "subprocess\|\[PY," ingest_watcher.py dashboard/modules/theory.py`), `legacy.`/`revamped_webapp.` attribute use, KV key prefixes (`grep -rnE "kv_(get|set|scan|delete)\(|_kv_(get|set)\(|_user_data\(" --include=*.py .`), env vars (`grep -rnE "getenv|environ" --include=*.py .` vs `.env.example` and AGENTS.md), and Node deps in `package.json` vs actual imports.

## Check 2 — Broken data flows
For each contract in `docs/DEPENDENCY_MAP.md` §2, confirm producer output matches consumer expectations using real files:
- Theory note `rel` ↔ MCQ `source.ref` ↔ flashcard `source_file` ↔ pearl `file_name` ↔ related-link ids: every MCQ with `source.kind=="theory"` must point to an existing note; every deck/pearl system+subtopic should exist in `subtopics.json`.
- Duplicate theory note file names across folders (note `id` collision).
- MCQ files: valid schema, answer in options, option-length gate (`acumen_core/mcq_quality.py`), no dangling reports.
- Ledger consistency: ledger entries whose outputs are missing; outputs with no ledger entry (expected for `origin:"seed"`).
- Routes the SPA calls (`grep -o "/api/[a-z/-]*" portal_static/redefined.js`) all exist in the app (`TestClient` route table), and bootstrap keys read by `D.*` in JS exist in `redefined_bootstrap`.
- Import-order and route-copy rules (`webapp_google` before `redefined_ui`).
- Files referenced in `config.py`, `Dockerfile`, `vercel.json`, `.vercelignore` that do not exist (`ls`).
Use `KV_LOCAL=1` and `TestClient(webapp_redefined.app)` for live checks; never contact production KV.

## Check 3 — Inconsistent calculations
Compare each engine in `docs/ARCHITECTURE.md` §7 across its implementations:
- Streak: `redefined.js streak()` (local date) vs `redefined_ui.redefined_admin_user` (UTC).
- Due/mastered/accuracy: JS `deckStats`, `mcqTotals` vs the admin summary.
- Feature gating: `portal/auth._user_has_feature` vs `redefined_ui._has_feature` vs `dashboard/modules/accounts.py` (flag lists, defaults).
- Digest/pearl-of-day selection schemes; progress key caps (`PROGRESS_LIMITS`) vs client assumptions.
- Taxonomy rule: `portal/loaders.load_theory_notes` vs `dashboard/modules/theory.py`.
- Any constant duplicated (grep the literal): option-length tolerance, limits, specialty lists (`SYSTEM_TO_SPECIALTY`, `THEORY_SPEC_TO_CANONICAL`, `subtopics.json` keys, CLAUDE/AGENTS lists).
Where behaviour differs, show both snippets and state which one users actually see.

## Check 4 — Duplicated business logic
Search for repeated implementations: atomic JSON writers (`tracking`, `dashboard/storage`, `kv`), hashing/idempotency ledgers, LLM-call wrappers, markdown/title extraction, HTML landing pages (`revamped_webapp.LANDING_HTML` vs `webapp_google`), pearl loading/filtering (`portal/content` vs `redefined_ui`). Report duplicates that must change together; do not recommend refactors beyond that.

## Check 5 — Outdated documentation
Diff docs against reality:
- Every file named in `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `docs/*` exists (`ls`), and every top-level `*.py` is mentioned somewhere.
- CLI flags in docs vs `argparse` definitions (`python <script> --help`).
- Route lists in docs vs the live route table.
- Counts in `PROJECT_STATUS.md` snapshot vs disk.
- Domain/URL, env var, and model-name claims vs `config.py` and `.env.example`.
- `docs/FEATURES.md` rows vs routes/views actually present (`VIEWS` keys in `redefined.js`, `router` decorators).

## Check 6 — Features that no longer match the documented architecture
For each feature ID in `docs/FEATURES.md`, confirm: the route/view/command exists, the gate flag is as documented, the data sources are as documented, and no new feature exists that lacks an ID. List orphan code (routes/modules with no documented feature and no caller).

## Check 7 — Risk register refresh
Re-verify each risk R1…Rn in `PROJECT_STATUS.md` (still present? evidence still accurate?) and add new ones. Security-sensitive findings (secrets, auth) must be reported with the location only — never reproduce secret values.

## Output
1. Summary table: check → #findings by severity.
2. Findings list (format above), highest severity first.
3. "Doc updates proposed" — exact edits per file.
4. "Could not verify" list.
Ask whether to apply the doc updates; if approved, update `docs/*`, `PROJECT_STATUS.md`, and add a `docs/CHANGELOG.md` entry (type: docs). Code fixes go through the `feature-change` skill.
