"""Note bundles: one note = topic.md (HCM-Markdown, dialect 1) + items.json (cards, MCQs, pearls).

Stdlib only so the Vercel portal and the chat skill can import it. Nothing here is wired into the portal,
the ingester or the console yet (see docs/NOTE_BUNDLE_SPEC.md for the contract and the migration phases).

    parse     normalise, headers, frontmatter, sections, attribute grammar, plain-text units
    render    topic + items -> the interactive HTML page (strict; raises RenderError)
    plain     topic -> plain markdown (word counts, print, search, linker excerpt)
    validate  validate_bundle(topic_text, items_text, mode, store) -> Report
    store     Store: one folder per note, atomic writes, history
    spec      every constant, limit and error code
"""
from .spec import DIALECT  # noqa: F401
