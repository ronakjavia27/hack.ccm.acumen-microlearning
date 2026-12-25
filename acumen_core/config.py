"""
config.py - Central configuration for paths, models, and API keys.
Edit values here to change behavior across all scripts.
"""

import os
from dotenv import load_dotenv

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_DIR = os.path.dirname(_SCRIPT_DIR)
load_dotenv(dotenv_path=os.path.join(_PROJECT_DIR, ".env"))

# =====================================================================
# DIRECTORY PATHS
# =====================================================================
PROJECT_DIR = _PROJECT_DIR
BASE_INPUT_DIR = os.path.join(PROJECT_DIR, "input_pdfs")
OUTPUT_DIR = os.path.join(PROJECT_DIR, "output_files")
PORTAL_STATIC_DIR = os.path.join(PROJECT_DIR, "portal_static")   # portal page CSS/JS served at /assets/
ABX_CARDS_DIR = os.path.join(PROJECT_DIR, "antibiotic_cards")  # Antibiotics page cards (generator output, read by portal/abx.py)
# Files that make up the deployed portal (relative to PROJECT_DIR); syncer.py --mode web stages only these.
WEB_APP_FILES = [
    "webapp_redefined.py", "webapp_google.py", "redefined_ui.py", "revamped_webapp.py",
    "portal", "portal_static", "vercel.json", ".vercelignore", "requirements.txt",
    "antibiotic_cards",
]
QUARANTINE_BASE = os.path.join(PROJECT_DIR, "quarantine")

SUB_DIRS = {
    "articles": os.path.join(BASE_INPUT_DIR, "articles"),
    "guidelines": os.path.join(BASE_INPUT_DIR, "guidelines"),
    "other": os.path.join(BASE_INPUT_DIR, "other"),
}

# =====================================================================
# TRACKER FILES
# =====================================================================
EXCEL_TRACKER_FILE = os.path.join(PROJECT_DIR, "sent_summaries.xlsx")
JSON_TRACKER_FILE = os.path.join(PROJECT_DIR, "sent_summaries.json")
REMOVED_TRACKER_FILE = os.path.join(PROJECT_DIR, "sent_summaries_removed.json")
PEARLS_JSON = os.path.join(PROJECT_DIR, "pearls.json")
PEARLS_TRACKER = os.path.join(PROJECT_DIR, "pearls_processed.xlsx")
SPECIALTIES_FILE = os.path.join(PROJECT_DIR, "specialties.txt")
ARTICLE_TYPES_FILE = os.path.join(PROJECT_DIR, "article_types.txt")
ERROR_LOG_FILE = os.path.join(PROJECT_DIR, "error_logs.txt")
FORMAT_LOG_FILE = os.path.join(PROJECT_DIR, "format_updates_log.txt")

# =====================================================================
# SUBTOPIC FILES
# =====================================================================
PENDING_SUBTOPICS_FILE = os.path.join(PROJECT_DIR, "pending_subtopics.json")
SUBTOPIC_MAPPING_FILE = os.path.join(PROJECT_DIR, "subtopic_mapping.json")

# =====================================================================
# ERROR LIST - Monthly rotation
# Format: master_error_list_YYYY-MM.txt
# =====================================================================
def get_error_list_path(year=None, month=None):
    """Return path to the error list for given year/month (defaults to current month)."""
    from datetime import datetime
    if year is None or month is None:
        now = datetime.now()
        year = now.year
        month = now.month
    return os.path.join(PROJECT_DIR, f"master_error_list_{year:04d}-{month:02d}.txt")


def get_all_error_list_paths():
    """Return all existing monthly error list files, sorted by name (newest first)."""
    import glob
    pattern = os.path.join(PROJECT_DIR, "master_error_list_*.txt")
    return sorted(glob.glob(pattern), reverse=True)


# =====================================================================
# API KEYS (loaded from .env)
# =====================================================================
PRIMARY_GEMINI_API_KEY = os.getenv("PRIMARY_GEMINI_API_KEY")
BACKUP_GEMINI_API_KEY = os.getenv("BACKUP_GEMINI_API_KEY")
CONDENSATION_GEMINI_API_KEY = os.getenv("CONDENSATION_GEMINI_API_KEY")

# Email digest (syncer.py). Gmail shows an app password in groups of four; the spaces are not part of it.
SMTP_USER = os.getenv("SMTP_USER", "").strip()
SMTP_PASS = os.getenv("SMTP_PASS", "").replace(" ", "")
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))


# =====================================================================
# PROVIDERS - OpenRouter + Gemini only (Together/DeepSeek removed)
# --llm openrouter | gemini picks the model set for BOTH passes.
# =====================================================================

# --- Pass 1: Summary extraction models ---
OPENROUTER_SUMMARY_MODEL = os.getenv("OPENROUTER_SUMMARY_MODEL", "deepseek-ai/DeepSeek-V4-Pro")
OPENROUTER_SUMMARY_FALLBACK = os.getenv("OPENROUTER_SUMMARY_FALLBACK", "") or OPENROUTER_SUMMARY_MODEL
GEMINI_SUMMARY_MODEL = os.getenv("GEMINI_SUMMARY_MODEL", "gemini-3.6-flash")

# --- Pass 2: Pearl extraction models ---
OPENROUTER_PEARLS_MODEL = os.getenv("OPENROUTER_PEARLS_MODEL", "openai/gpt-oss-20b")
OPENROUTER_PEARLS_FALLBACK = os.getenv("OPENROUTER_PEARLS_FALLBACK", "openai/gpt-oss-120b")
GEMINI_PEARLS_MODEL = os.getenv("GEMINI_PEARLS_MODEL", "gemini-3.6-flash")

# =====================================================================
# OCR / VISION MODELS
# =====================================================================
GEMINI_VISION_MODEL = os.getenv("GEMINI_VISION_MODEL", "gemini-2.0-flash")

# =====================================================================
# EXTRACTION PARAMETERS
# =====================================================================
TEMPERATURE_EXTRACTION = 0.3
TEMPERATURE_PEARLS = 0.2
MAX_TOKENS_EXTRACTION = 16384
MAX_TOKENS_PEARLS = 8192
MAX_RETRIES = 3
RETRY_DELAY = 10  # seconds
CHUNK_SIZE = 400000  # chars per chunk (~100K tokens)
CHUNK_OVERLAP = 3000  # chars of overlap

# =====================================================================
# WATCHER LOOP
# =====================================================================
POLL_INTERVAL = 5  # seconds between polling cycles
FILE_STABILITY_WAIT = 1.5  # seconds to wait for file size to stabilize

# =====================================================================
# PEARL JSON FIELDS
# =====================================================================
# =====================================================================
# FLASHCARD PATHS
# =====================================================================
FLASHCARDS_DIR = os.path.join(OUTPUT_DIR, "flashcards")           # unified store: {System}/{Subtopic}.json
FLASHCARDS_INPUT_DIR = os.path.join(PROJECT_DIR, "flashcards_input")  # ONLY input: md = authored deck, other = raw material
FLASHCARDS_LEDGER_FILE = os.path.join(PROJECT_DIR, "flashcards_ledger.json")
FLASHCARDS_INDEX_FILE = os.path.join(OUTPUT_DIR, "flashcards_index.json")   # derived master index
THEORY_MDS_DIR = os.path.join(OUTPUT_DIR, "Theory MDs")                     # theory notes rendered by portal
# Note bundles (acumen_core/note_bundle): one folder per note = topic.md + items.json + meta.json + history.jsonl.
# Top level on purpose: output_files/ is walked for *.json by eight scanners (see docs/DEPENDENCY_MAP.md).
NOTE_BUNDLES_DIR = os.getenv("NOTE_BUNDLES_DIR") or os.path.join(PROJECT_DIR, "note_bundles")
# Practical topics (Topics > Practical): same bundle format, own root so no theory scanner can see them (docs/NOTE_BUNDLE_SPEC.md).
PRACTICAL_BUNDLES_DIR = os.getenv("PRACTICAL_BUNDLES_DIR") or os.path.join(PROJECT_DIR, "practical_bundles")
# Interactive guideline pages (Guidelines): same bundle format, own root; `source_file` ties a page to its ledger row.
GUIDELINE_BUNDLES_DIR = os.getenv("GUIDELINE_BUNDLES_DIR") or os.path.join(PROJECT_DIR, "guideline_bundles")


def note_bundles_enabled():
    """NOTE_BUNDLES=1 makes the portal read note_bundles/ (default 0 = file notes only, byte-identical to before).
    Read at call time so a Vercel env change or a test toggle takes effect without a reimport."""
    return os.getenv("NOTE_BUNDLES", "0").strip().lower() in ("1", "true", "yes", "on")

THEORY_BOOKS_DIR = os.path.join(THEORY_MDS_DIR, "BOOKS")                     # chaptered "book" notes live here (excluded from classification)
THEORY_BOOKS_FOLDER = "BOOKS"                                                # reserved subfolder name for chaptered books
THEORY_PROCESSED_DIR = os.getenv("THEORY_PROCESSED_DIR", "C:/RONAK/AI Projects/ACUMEN/THEORY/processed")  # theory notes for flashcards.py theory

# =====================================================================
# DROP-FOLDER INGEST (ingest_watcher.py)
# =====================================================================
DROP_FOLDER = os.getenv("DROP_FOLDER", "")                                  # watched for new/changed .md notes
INGEST_LEDGER_FILE = os.path.join(PROJECT_DIR, "ingest_ledger.json")        # sha256 + per-step status per dropped file
INGEST_LOG_FILE = os.path.join(PROJECT_DIR, "ingest.log")                   # append-only pipeline log
INGEST_LOCK_FILE = os.path.join(PROJECT_DIR, "ingest.lock")                 # single-writer lock
INGEST_QUIET_SECONDS = int(os.getenv("INGEST_QUIET_SECONDS", "60"))         # quiet window before the batched git push
INGEST_AUTO_PUSH = os.getenv("INGEST_AUTO_PUSH", "1").strip().lower() not in ("0", "false", "no", "off")
INGEST_DELETE_SOURCE = os.getenv("INGEST_DELETE_SOURCE", "1").strip().lower() not in ("0", "false", "no", "off")  # delete the dropped file once its note is pushed
INGEST_HEARTBEAT_SECONDS = int(os.getenv("INGEST_HEARTBEAT_SECONDS", "30"))   # progress line while a step runs
# Note bundles (Phase 6). legacy = only the old .md/.html path; bundle = only <slug>.topic.md + <slug>.items.json pairs; both = either.
INGEST_MODE = (os.getenv("INGEST_MODE", "both").strip().lower() if os.getenv("INGEST_MODE", "both").strip().lower() in ("legacy", "bundle", "both") else "both")
INGEST_PAIR_WAIT = int(os.getenv("INGEST_PAIR_WAIT", "600"))                  # seconds a lone bundle file waits for its partner before one warning
INGEST_LINK = os.getenv("INGEST_LINK", "0").strip().lower() in ("1", "true", "yes", "on")   # run the LLM linker after a bundle batch (default off: no LLM for bundles)
THEORY_PEARLS_LEDGER_FILE = os.path.join(PROJECT_DIR, "theory_pearls_ledger.json")  # sha256 per theory note -> pearls extracted

# THEORY folder abbreviations -> canonical subtopic-vocab system(s)
# (used by flashcards.py tagging; composite dirs get union vocab)
THEORY_SPEC_TO_CANONICAL = {
    "CVS": ["Cardiology"],
    "RS": ["Pulmonology"],
    "Neuro": ["Neurology"],
    "Renal and Acid Base": ["Nephrology"],
    "Liver GIT Nutrition": ["Gastroenterology", "Hepatology", "Nutrition"],
    "Infectious Diseases": ["Infectious Diseases"],
    "Hematology Rheumatology Oncology": ["Hematology", "Rheumatology", "Oncology"],
    "Endocrine Miscellaneous": ["Endocrinology", "Other"],
    "Pregnancy Trauma": ["Obstetrics and Gynecology", "Trauma"],
    "Scoring Systems": ["Multisystem", "Other"],
    "Toxicology": ["Toxicology"],
    "Sepsis": ["Sepsis"],
}

CHUNK_FLASHCARD = 30000  # chars per LLM convert call
MAX_CARDS_PER_DECK = 25

# =====================================================================
# OPENROUTER CONFIG
# =====================================================================
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
# General-purpose OpenRouter model used by flashcards etc. (same as Pass 1 summary model)
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "") or OPENROUTER_SUMMARY_MODEL
TEMPERATURE_FLASHCARDS = 0.2
MAX_TOKENS_FLASHCARDS = 8192

# Dedicated flashcard-processing LLM (convert/tag/regenerate) — a cheap model so
# the flashcard layer never burns the high-end default. Override in .env:
#   FLASHCARD_LLM_MODEL="..."  FLASHCARD_LLM_API_KEY="..."  FLASHCARD_LLM_BASE_URL="..."
FLASHCARD_LLM_MODEL = os.getenv("FLASHCARD_LLM_MODEL") or os.getenv("OPENROUTER_FLASHCARD_MODEL") or OPENROUTER_MODEL
FLASHCARD_LLM_API_KEY = os.getenv("FLASHCARD_LLM_API_KEY") or OPENROUTER_API_KEY
FLASHCARD_LLM_BASE_URL = os.getenv("FLASHCARD_LLM_BASE_URL") or OPENROUTER_BASE_URL

# Flashcard front-question generator — deliberately a DIFFERENT provider/model
# than every other pipeline. Override via .env:
#   QUESTION_LLM_MODEL="..."  QUESTION_LLM_API_KEY="..."  QUESTION_LLM_BASE_URL="..."
# Defaults to the flashcard model so a single cheap FLASHCARD_LLM_MODEL covers
# convert/tag/fronts unless a dedicated question model is set.
QUESTION_LLM_MODEL = os.getenv("QUESTION_LLM_MODEL") or os.getenv("OPENROUTER_FRONTS_MODEL") or FLASHCARD_LLM_MODEL
QUESTION_LLM_API_KEY = os.getenv("QUESTION_LLM_API_KEY") or OPENROUTER_API_KEY
QUESTION_LLM_BASE_URL = os.getenv("QUESTION_LLM_BASE_URL") or OPENROUTER_BASE_URL
TEMPERATURE_QUESTION = 0.2
MAX_TOKENS_QUESTION = 256

# =====================================================================
# TRIAL CONDENSATION
# =====================================================================
# Raw ESBICM + condensed trial sets (converter input only). Archived outside output_files/ since
# 2026-12-08: the unified store (UNIFIED_TRIALS_DIR) is canonical and is edited only through trials_curation/.
# Read only by scripts/unify_trials.py (the portal no longer serves them directly).
TRIALS_RAW_DIR = os.path.join(PROJECT_DIR, "archive", "trials_raw")
CONDENSED_TRIALS_DIR = os.path.join(TRIALS_RAW_DIR, "trials_database_condensed")
ESBICM_TRIALS_DIR = os.path.join(TRIALS_RAW_DIR, "esbicm_trials")
# Unified trial store (hackccm.trial/v1) built by scripts/unify_trials.py from the two sets above + curation.
UNIFIED_TRIALS_DIR = os.path.join(OUTPUT_DIR, "trials")
UNIFIED_TRIALS_INDEX_FILE = os.path.join(UNIFIED_TRIALS_DIR, "trials_index.json")
TRIALS_CURATION_DIR = os.path.join(PROJECT_DIR, "trials_curation")
CONDENSATION_PROGRESS_FILE = os.path.join(PROJECT_DIR, "trial_condensation_progress.json")
CONDENSATION_PROMPT_FILE = os.path.join(PROJECT_DIR, "trial_condensation_prompt.md")
TRIALS_DATABASE_DIR = os.path.join(PROJECT_DIR, "trials_database")
TEMPERATURE_CONDENSATION = 0.1
MAX_TOKENS_CONDENSATION = 16384

# =====================================================================
# CROSS-LINKING (linking.py / linker.py)
# =====================================================================
RELATED_LINKS_FILE = os.path.join(OUTPUT_DIR, "related_links.json")
LINKS_LEDGER_FILE = os.path.join(PROJECT_DIR, "links_ledger.json")
LINKER_LOG_FILE = os.path.join(PROJECT_DIR, "linker.log")
# Linking uses a dedicated cheap model by default (openai/gpt-oss-20b, same as
# subtopic classification). Override via .env: LINKING_LLM_MODEL="..."
# NOTE: resolved after SUBTOPIC_LLM_MODEL below (config import order).
LINKING_LLM_MODEL = None
LINKING_TEMPERATURE = 0.1
LINKING_MAX_TOKENS = 2048
# Fixed reason labels for the LLM edge pass (UI reason filter uses these exact strings)
RELATED_REASON_LABELS = [
    "same topic",
    "guideline recommendation",
    "complementary",
    "background theory",
    "practice deck",
    "shared concept",
]

SYSTEM_TO_SPECIALTY = {
    "Neuro": "Neurology",
    "Circulatory": "Cardiology",
    "Resuscitation": "Multisystem",
    "Airway": "Pulmonology",
    "Respiratory": "Pulmonology",
    "Gastrointestinal": "Gastroenterology",
    "Nutrition": "Nutrition",
    "Liver": "Hepatology",
    "Renal": "Nephrology",
    "Haematology": "Hematology",
    "Sepsis": "Sepsis",
    "Trauma": "Trauma",
    "Endocrine": "Endocrinology",
    "Miscellaneous": "Other",
}

# Model aliases for condense_trials.py --model flag
CONDENSATION_MODELS = {
    "deepseek": os.getenv("CONDENSATION_DEEPSEEK_MODEL", "") or OPENROUTER_SUMMARY_MODEL,  # OpenRouter
    "tencent": os.getenv("CONDENSATION_TENCENT_MODEL", "tencent/hy3:free"),               # OpenRouter
    "gemini": os.getenv("GEMINI_CONDENSATION_MODEL", "gemini-3.6-flash"),                 # Gemini API
}

GEMINI_CONDENSATION_MODEL = os.getenv("GEMINI_CONDENSATION_MODEL", "gemini-3.6-flash")
CONDENSATION_TENCENT_MODEL = os.getenv("CONDENSATION_TENCENT_MODEL", "tencent/hy3:free")

# Subtopic assignment/classification model (auto Pass 1.5 in generator.py)
# OpenRouter path uses the cheap gpt-oss; Gemini path uses a flash-lite model.
# Override via .env: SUBTOPIC_LLM_MODEL="..."  GEMINI_SUBTOPIC_MODEL="..."
SUBTOPIC_LLM_MODEL = os.getenv("SUBTOPIC_LLM_MODEL", "openai/gpt-oss-20b")
GEMINI_SUBTOPIC_MODEL = os.getenv("GEMINI_SUBTOPIC_MODEL", "gemini-3.1-flash-lite")
SUBTOPIC_TEMPERATURE = 0.1
SUBTOPIC_MAX_TOKENS = 256

# =====================================================================
# PIPELINE PROFILES (see acumen_core/llm_profiles.py)
# One switch picks the provider for the WHOLE drop-folder pipeline; each task
# has its own model per provider. Existing env names keep working.
#   PIPELINE_LLM=openrouter|gemini
# Tasks: summary, pearls, flashcards, fronts, mcqs, classify, linking, subtopic
# =====================================================================
PIPELINE_LLM = (os.getenv("PIPELINE_LLM") or "openrouter").strip().lower()
if PIPELINE_LLM not in ("openrouter", "gemini"):
    PIPELINE_LLM = "openrouter"
LLM_REQUEST_TIMEOUT = int(os.getenv("LLM_REQUEST_TIMEOUT", "240"))   # seconds per OpenAI-compatible request (no 10-minute hangs)
INGEST_STEP_TIMEOUT = int(os.getenv("INGEST_STEP_TIMEOUT", "1800"))    # seconds per pipeline step subprocess
MCQ_PER_NOTE = int(os.getenv("MCQ_PER_NOTE", "8"))                    # MCQs generated per dropped note
GEMINI_OPENAI_BASE_URL = os.getenv("GEMINI_OPENAI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")

# OpenRouter profile (summary/pearls/flashcards/fronts/linking/subtopic models are defined above)
OPENROUTER_MCQ_MODEL = os.getenv("OPENROUTER_MCQ_MODEL") or FLASHCARD_LLM_MODEL
OPENROUTER_CLASSIFY_MODEL = os.getenv("OPENROUTER_CLASSIFY_MODEL") or "openai/gpt-oss-120b"

# Gemini profile
GEMINI_FLASHCARD_MODEL = os.getenv("GEMINI_FLASHCARD_MODEL") or GEMINI_SUMMARY_MODEL
GEMINI_FRONTS_MODEL = os.getenv("GEMINI_FRONTS_MODEL") or GEMINI_SUBTOPIC_MODEL
GEMINI_MCQ_MODEL = os.getenv("GEMINI_MCQ_MODEL") or GEMINI_SUMMARY_MODEL
GEMINI_CLASSIFY_MODEL = os.getenv("GEMINI_CLASSIFY_MODEL") or GEMINI_SUMMARY_MODEL

# Cross-linking cheap model: env override, else the subtopic model (fast gpt-oss).
LINKING_LLM_MODEL = os.getenv("LINKING_LLM_MODEL") or SUBTOPIC_LLM_MODEL
# Cross-linking Gemini model: env override, else the subtopic flash-lite model.
# Used when the linker runs with the Gemini provider (G/O prompt).
GEMINI_LINKING_MODEL = os.getenv("GEMINI_LINKING_MODEL") or GEMINI_SUBTOPIC_MODEL

PEARLS_JSON_FIELDS = [
    "id", "timestamp", "source_paper", "doi",
    "author", "system", "type", "pearl", "remarks", "file_name", "topic", "subtopic"
]

# =====================================================================
# EXCEL HEADERS
# =====================================================================
EXCEL_HEADERS = [
    "Serial Number", "File Name", "Paper/Guideline Name", "Primary Authors",
    "Journal Name", "DOI", "Year", "System", "Type of Article", "MD Generated",
    "Email Pushed", "Summary Saved Date", "Email Pushed Date", "Parsing Notes", "show_on_web"
]
