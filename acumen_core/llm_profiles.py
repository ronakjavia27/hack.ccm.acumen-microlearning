"""
llm_profiles.py - one provider switch, one model per task.

    PIPELINE_LLM=openrouter | gemini        (.env; default openrouter)

Tasks: summary, pearls, flashcards, fronts, mcqs, classify, linking, subtopic.
Each task has a model under each provider (see acumen_core/config.py and
.env.example). `llm_call()` runs any task on the chosen provider:

    openrouter -> OpenRouter chat API   (OPENROUTER_API_KEY / FLASHCARD_LLM_API_KEY)
    gemini     -> Gemini's OpenAI-compatible endpoint (PRIMARY_GEMINI_API_KEY,
                  then BACKUP_GEMINI_API_KEY on an auth/quota failure)

`preflight()` checks the keys the chosen provider needs (optionally with one
tiny live call) so a bad/missing key fails fast instead of looping.
"""

from . import config as cfg

TASKS = ("summary", "pearls", "flashcards", "fronts", "mcqs", "classify", "linking", "subtopic")

MODELS = {
    "openrouter": {
        "summary": lambda: cfg.OPENROUTER_SUMMARY_MODEL,
        "pearls": lambda: cfg.OPENROUTER_PEARLS_MODEL,
        "flashcards": lambda: cfg.FLASHCARD_LLM_MODEL,
        "fronts": lambda: cfg.QUESTION_LLM_MODEL,
        "mcqs": lambda: cfg.OPENROUTER_MCQ_MODEL,
        "classify": lambda: cfg.OPENROUTER_CLASSIFY_MODEL,
        "linking": lambda: cfg.LINKING_LLM_MODEL,
        "subtopic": lambda: cfg.SUBTOPIC_LLM_MODEL,
    },
    "gemini": {
        "summary": lambda: cfg.GEMINI_SUMMARY_MODEL,
        "pearls": lambda: cfg.GEMINI_PEARLS_MODEL,
        "flashcards": lambda: cfg.GEMINI_FLASHCARD_MODEL,
        "fronts": lambda: cfg.GEMINI_FRONTS_MODEL,
        "mcqs": lambda: cfg.GEMINI_MCQ_MODEL,
        "classify": lambda: cfg.GEMINI_CLASSIFY_MODEL,
        "linking": lambda: cfg.GEMINI_LINKING_MODEL,
        "subtopic": lambda: cfg.GEMINI_SUBTOPIC_MODEL,
    },
}

# Tasks the drop-folder pipeline itself runs (what preflight validates).
PIPELINE_TASKS = ("classify", "flashcards", "fronts", "pearls", "mcqs", "linking")


def provider(explicit=None):
    p = (explicit or cfg.PIPELINE_LLM or "openrouter").strip().lower()
    return p if p in MODELS else "openrouter"


def model_for(task, prov=None):
    return MODELS[provider(prov)][task]()


def profile(prov=None):
    prov = provider(prov)
    return {t: model_for(t, prov) for t in TASKS}


def keys_for(prov=None, task=None):
    """Ordered API keys to try for a provider (Gemini: primary then backup)."""
    prov = provider(prov)
    if prov == "gemini":
        return [k for k in (cfg.PRIMARY_GEMINI_API_KEY, cfg.BACKUP_GEMINI_API_KEY) if k]
    if task == "fronts":
        key = cfg.QUESTION_LLM_API_KEY
    elif task in ("flashcards", "mcqs", "linking"):
        key = cfg.FLASHCARD_LLM_API_KEY
    else:
        key = cfg.OPENROUTER_API_KEY
    out = []
    for k in (key, cfg.OPENROUTER_API_KEY):          # task-specific key first, then the general one
        if k and k not in out:
            out.append(k)
    return out


def base_url_for(prov=None, task=None):
    if provider(prov) == "gemini":
        return cfg.GEMINI_OPENAI_BASE_URL
    if task == "fronts":
        return cfg.QUESTION_LLM_BASE_URL or cfg.OPENROUTER_BASE_URL
    if task in ("flashcards", "mcqs", "linking"):
        return cfg.FLASHCARD_LLM_BASE_URL or cfg.OPENROUTER_BASE_URL
    return cfg.OPENROUTER_BASE_URL


def llm_call(task, system_prompt, user_prompt, prov=None, json_mode=True,
             temperature=0.2, max_tokens=8192, model=None, max_retries=None):
    """Run `task` on the chosen provider with that task's model. Returns a parsed dict
    (json_mode) or text. Raises on failure (callers decide how to degrade)."""
    from .llm import execute_openai_compat
    prov = provider(prov)
    keys = keys_for(prov, task)
    if not keys:
        need = "PRIMARY_GEMINI_API_KEY" if prov == "gemini" else "OPENROUTER_API_KEY"
        raise RuntimeError(f"No API key for provider '{prov}' (task '{task}'): set {need} in .env")
    mdl = model or model_for(task, prov)
    last = None
    for key in keys:
        try:
            return execute_openai_compat(
                system_prompt, user_prompt, api_key=key, model=mdl,
                base_url=base_url_for(prov, task), temperature=temperature,
                max_tokens=max_tokens, json_mode=json_mode, max_retries=max_retries,
            )
        except Exception as e:
            last = e
            if not is_auth_or_quota_error(e):
                break          # a different key won't help (bad prompt/JSON/etc.)
    raise last


def is_auth_or_quota_error(err):
    """Errors where trying the BACKUP key is worthwhile (bad key, no credit, rate limit)."""
    m = str(err).lower()
    return is_hard_auth_error(err) or any(t in m for t in (
        "429", "rate limit", "quota", "resource_exhausted", "too many requests"))


def is_hard_auth_error(err):
    """Errors that will NOT fix themselves: bad/missing key, no credit, unknown model.
    Rate limits are deliberately excluded (they are ordinary, retryable attempts)."""
    m = str(err).lower()
    if any(t in m for t in (
            "401", "403", "invalid api key", "api key not valid", "incorrect api key",
            "unauthorized", "permission denied", "no api key", "no cookie auth",
            "402", "insufficient credit", "insufficient_quota", "payment required", "billing")):
        return True
    return "model" in m and any(t in m for t in ("not found", "does not exist", "no endpoints", "not a valid model", "404"))


def preflight(prov=None, tasks=PIPELINE_TASKS, live=True):
    """Return (problems, warnings). Problems block start-up: a missing key, a missing
    Gemini SDK, or a live call that fails with a HARD error (bad key / no credit / unknown
    model). Timeouts, 429s, empty replies and network errors are only warnings, so a flaky
    connection at boot (e.g. Task Scheduler before Wi-Fi) never stops a healthy setup."""
    prov = provider(prov)
    problems, warnings = [], []
    for t in tasks:
        if not keys_for(prov, t):
            need = "PRIMARY_GEMINI_API_KEY" if prov == "gemini" else "OPENROUTER_API_KEY"
            problems.append(f"[{prov}] task '{t}' has no API key ({need})")
    if prov == "gemini":
        try:
            import google.genai  # noqa: F401  (pearls + linker use the native SDK)
        except Exception:
            problems.append("[gemini] the 'google-genai' package is not installed (pip install google-genai)")
    if problems or not live:
        return problems, warnings
    checked = set()
    for t in tasks:
        mdl = model_for(t, prov)
        if (prov, mdl) in checked:
            continue
        checked.add((prov, mdl))
        try:
            llm_call(t, "Reply with the single word: ok", "ping", prov=prov, json_mode=False,
                     max_tokens=256, temperature=0.0, max_retries=1)
        except Exception as e:
            msg = f"[{prov}] task '{t}' model '{mdl}': {str(e)[:160]}"
            (problems if is_hard_auth_error(e) else warnings).append(msg)
    return problems, warnings
