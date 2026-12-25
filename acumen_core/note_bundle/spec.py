"""Note-bundle dialect 1: every constant, limit and error code in one place (stdlib only).

The validator, parser, renderer and the chat skill's generated validator all import from here,
so a limit changes in exactly one file. Human-readable contract: docs/NOTE_BUNDLE_SPEC.md.
"""

DIALECT = 1
HEADER_TAG = "hcm-bundle"

# ---------------------------------------------------------------- identity
UID_ALPHABET = "abcdefghjkmnpqrstvwxyz23456789"      # no look-alikes (0/o, 1/l/i)
UID_LEN = 8
SLUG_RE = r"^[a-z0-9][a-z0-9-]{2,63}$"
KEY_RE = r"^[a-z][a-z0-9-]{1,63}$"                    # item keys: c-… q-… p-… by convention, not enforced
SECTION_ID_RE = r"^[a-z][a-z0-9-]{0,47}$"
TEMPLATES = ("v1", "v2", "p1", "g1") # p1 = practical pages: topic.css + topic.p1.css addendum; g1 = guideline pages: topic.css + topic.g1.css + g1.js
DEFAULT_TEMPLATE = "v2"
# Taxonomy. Theory notes are filed by classify_theory.py with free-form subtopics (only 14 of the 78 existing notes
# use acumen_core/subtopics.json), so: the SYSTEM must be a known one (vocabulary systems + these), and the
# SUBTOPIC only has to be a safe folder / deck file name (it becomes a path on the Windows ingest PC).
EXTRA_SYSTEMS = ("General", "Cardiothoracic")
# Practical bundles (kind "practical") live in their own store root (PRACTICAL_BUNDLES_DIR). Their `system` is a free tile
# name (any safe name), `order` is a required integer sort key, a page may be one table (waived thin gate) and items are
# optional (item minimums waived; any item present still obeys the item rules).
KINDS = ("practical", "guideline")      # absent kind = theory
PRACTICAL_MIN_WORDS = 50
PRACTICAL_MIN_SECTIONS = 1
ORDER_MAX = 999999
# Guideline bundles (kind "guideline") live in GUIDELINE_BUNDLES_DIR and open from the Guidelines list. `source_file` is the
# permanent key: the file name of the guideline PDF, matched to the saved ledger row by its stem. Item rules are the theory ones.
GUIDELINE_REQUIRED = ("source_file", "year")
GUIDELINE_KEYS = ("source_file", "year", "doi", "search_hint")
SUMMARY_SECTION = "bottom"               # first section of a guideline: its `> [!pearl]` line is the statement in the page head
# The number exactly as the guideline prints it ("Rec 13", "Rec 4.2.1", "Rec 10A", "BPA 3", "GPS 2", "CQ 5"). "Item 7" = position on
# this page, for a guideline that prints no numbers: the label must never look like an official one.
REC_META_RE = r"^(Rec|BPA|GPS|CQ|Statement|Item) ([0-9A-Z][0-9A-Za-z.-]{0,11})$"
REC_STRENGTHS = ("Strong", "Conditional", "Weak", "Moderate", "Best practice advice", "Best practice statement", "Ungraded")
NUMBERS_MAX = 4
SAFE_NAME_RE = r"^[^\x00-\x1f/\\:*?\"<>|]{2,80}$"

# ---------------------------------------------------------------- size and count limits
MAX_TOPIC_BYTES = 250 * 1024
MAX_ITEMS_BYTES = 400 * 1024
MIN_TOPIC_WORDS = 150
MIN_SECTIONS = 3
CARD_COUNT = (15, 60)                    # deck cards (deck != false)
MCQ_MIN = 6
PEARL_MIN = 8
CARD_FRONT_MAX = 200
CARD_FRONT_MIN_WORDS = 4
CARD_FRONT_MIN_WORDS_IMPERATIVE = 3
CARD_BACK = {"recall": (30, 400), "concept": (150, 700)}
CARD_MEGA_LABELS = 3                     # a back with this many **Label:** segments is a template-filled mega-card (E-CARD-MEGA)
MCQ_LENGTH_TELL_MAX = 0.5                # warn when the correct option is the strictly longest in more than this share of MCQs
# editorial meta-text: wording that talks about "the source note" / "the note" as if the learner had seen another document
META_PATTERNS = (
    r"\b(?:user'?s?|the)\s+source\s+note\b",
    r"\bsource\s+notes?\b",
    r"\bcorrections?\s+to\s+the\s+(?:source\s+)?note\b",
    r"\bthe\s+(?:source\s+)?note\s+(?:says|states|gives|lists|uses|claims|describes|mentions|reports|quotes|groups|grades|cites|presents|advises)\b",
    r"\b(?:per|as\s+stated\s+in|according\s+to)\s+the\s+(?:source\s+)?note\b",
    r"\b(?:the|this)\s+source\s+(?:states|says|reports|describes|recommends|specifies|lists|notes|gives|defines)\b",
    r"\bcould\s+not\s+be\s+(?:matched|confirmed)\s+(?:to|against|with)\s+a\s+source\b",
    r"\bnot\s+confirmed\s+against\s+(?:a\s+)?sources?\b",
)
CARD_BACK_MIN_WORDS = 5
CARD_DUP_JACCARD = 0.8
CONCEPT_SHARE_MIN = 0.25
MCQ_OPTIONS = (4, 5)
MCQ_OPTION_LEN_TOL = 10                  # wrong options within +/- this many chars of the right one
MCQ_EXPL_MIN = 30
PEARL_LEN = (15, 500)
EVIDENCE_LEN = (20, 300)
CHURN_MAX = 0.30                         # share of existing item keys that may disappear in one update
DIFFICULTIES = ("easy", "medium", "hard")
TIERS = ("recall", "concept", "authored")
CARD_BACK_AUTHORED_MAX = 900             # tier "authored": a Q/A pair kept as the author wrote it
# Same lists as flashcard_engine.py (front_problem), so a card the engine accepts the validator accepts.
IMPERATIVES = ("define", "list", "name", "explain", "describe", "compare", "outline", "state", "give",
               "differentiate", "distinguish", "enumerate", "contrast", "classify", "calculate", "interpret")
QUESTION_WORDS = ("what", "which", "how", "when", "why", "who", "where", "does", "do", "is", "are", "can",
                  "should", "in", "at", "for", "if", "after", "during")

# ---------------------------------------------------------------- markup
DIRECTIVES = ("grid", "card", "steps", "algo", "formula", "trial", "refs", "tabs", "tab", "kv", "dist",
              "div", "flashcards", "html", "figure", "ask", "numbers")
CALLOUTS = ("pearl", "warn", "info", "mnemo")
# Attribute names an author may put in a `{: ...}` line or a section/table spec. Anything else is E-ATTR.
ATTR_ALLOW = ("style", "tw-style", "title", "colspan", "toc", "lang")
URL_SCHEMES = ("http://", "https://", "mailto:", "#")
FRONTMATTER_KEYS = ("title", "h1", "subtitle", "system", "subtopic", "chips", "footer", "template", "date_added", "kind", "order") + GUIDELINE_KEYS
FRONTMATTER_REQUIRED = ("title", "h1", "subtitle", "system", "subtopic", "chips", "footer")

# ---------------------------------------------------------------- error codes
# severity: E = reject the bundle, W = report only
CODES = {
    # structure
    "E-HDR": ("E", "header line missing, malformed, or the two files disagree (slug/uid/rev/dialect)"),
    "E-DIALECT": ("E", "unsupported dialect number"),
    "E-JSON": ("E", "items.json is not valid JSON"),
    "E-FM": ("E", "frontmatter grammar (one `key: <JSON>` per line between two --- fences)"),
    "E-KIND": ("E", "kind must be \"practical\" or \"guideline\" (or absent for theory) and must match the store the note is ingested into"),
    "E-ORDER": ("E", "a practical note needs `order` as an integer 0-999999 (sort key inside the Practical area); theory notes have none"),
    "E-GL-SOURCE": ("E", "a guideline needs `source_file` (the PDF's file name) and `year`; one source_file can belong to one guideline only"),
    "E-GL-SUMMARY": ("E", "a guideline must start with `## Bottom line {#bottom ...}` holding a `> [!pearl]` summary line"),
    "E-GL-REC": ("E", "a recommendation (`::: trial`) needs a strength tag, a statement (`t:`) and a unique number (`meta: Rec 12`, `Rec 4.2`, `BPA 3`, `GPS 1`, `CQ 2`, `Statement 5`; `Item 7` when the guideline prints none)"),
    "E-GL-NUM": ("E", "`::: numbers` lines read `- value | what it is | Rec 12` (at most 4) and must point to a recommendation on the page"),
    "W-GL-NUM": ("W", "no `::: numbers` block, or a value is not in the recommendation it points to"),
    "W-GL-GAP": ("W", "recommendation numbers have gaps: check that none was left out of the source"),
    "E-SLUG": ("E", "slug is not lowercase-hyphen 3-64 chars, or already used by another bundle"),
    "E-UID-UNKNOWN": ("E", "uid in the header does not exist in the store (update of an unknown note)"),
    "E-STALE": ("E", "rev in the header is not the stored rev (someone edited since you exported)"),
    "E-SECTION-DUP": ("E", "two sections share an id"),
    "E-SECTION-ID": ("E", "section heading must be `## Title {#id}` with a valid id"),
    "E-DIRECTIVE": ("E", "unknown, unclosed or misplaced `:::` directive / callout"),
    "E-TABLE": ("E", "malformed table (separator row, ragged rows)"),
    "E-INLINE": ("E", "malformed inline markup (unbalanced emphasis, bad link/span)"),
    "E-URL": ("E", "link target not allowed (only http(s), mailto and #anchors)"),
    "E-ATTR": ("E", "attribute not in the allow-list"),
    "E-RAW": ("E", "raw `::: html` block not allowed here"),
    "E-SIZE": ("E", "file larger than the limit"),
    "E-FIG": ("E", "`::: figure` block malformed, or its SVG uses a forbidden element/attribute/URL (script, style, image, href, on*, ...)"),
    "E-FIG-COLOUR": ("E", "figure colour is not a palette token (use var(--teal), var(--red-l), ... or a hex that equals a light-theme token)"),
    "E-FIG-ALT": ("E", "figure needs alt=\"...\" (3-200 characters) describing what it shows"),
    "E-FIG-SIZE": ("E", "figure too large (40 KB, 4000 elements, 8 per note) or its viewBox is outside 200-1200 wide / 3:1 tall"),
    "W-FIG-SMALLTEXT": ("W", "figure text renders below 9 px on a 390 px wide phone: raise font-size or shorten labels"),
    "W-FIG-CAPTION": ("W", "figure has no caption line before the <svg>"),
    "W-NORMALISED": ("W", "BOM / CRLF / NUL normalised"),
    # taxonomy
    "E-TAXON": ("E", "system is not a known system, or subtopic is not a safe folder/file name"),
    "W-TAXON": ("W", "subtopic is not in acumen_core/subtopics.json: a new folder/deck will be created"),
    "E-CARD-SUBTOPIC": ("E", "card subtopic is not a safe deck file name"),
    # topic quality
    "E-THIN": ("E", "topic too thin (words / sections)"),
    "W-NO-CITES": ("W", "topic has no [^N] citations"),
    "E-CITE": ("E", "[^N] used but no matching entry in the refs list"),
    # cards
    "E-CARD-FRONT": ("E", "card front is not a real question"),
    "E-CARD-BACK": ("E", "card back too short/long, bare, a pasted table, or repeats the question"),
    "E-CARD-DUP": ("E", "duplicate card front"),
    "E-CARD-COUNT": ("E", "number of deck cards outside the allowed range"),
    "E-CARD-PAGE": ("E", "`::: flashcards from=items` needs at least one card with page=true (and vice versa)"),
    "W-CONCEPT-SHARE": ("W", "less than 25% concept-tier cards"),
    "E-CARD-MEGA": ("E", "card back has 3+ **Label:** segments (template-filled mega-card): one fact or one reasoning step per card, answer first"),
    "E-META": ("E", "editorial meta-text (\"source note\", \"the note says\", \"Correction to the source note\", \"The source states\"): write the fact itself"),
    # MCQs
    "E-MCQ-OPTS": ("E", "options: 4-5 unique, answer must be one of the keys"),
    "E-MCQ-LEN": ("E", "a wrong option is more than 10 characters longer/shorter than the right one"),
    "E-MCQ-NOTA": ("E", "'all/none of the above' option"),
    "E-MCQ-EXPL": ("E", "explanation too short"),
    "E-MCQ-DUP": ("E", "duplicate stem"),
    "E-MCQ-COUNT": ("E", "too few MCQs"),
    "W-MCQ-ANSWER-SPREAD": ("W", "answer letters are badly unbalanced"),
    "W-MCQ-LENGTH-TELL": ("W", "the correct option is the longest in more than half of the MCQs"),
    # pearls
    "E-PEARL-LEN": ("E", "pearl length"),
    "E-PEARL-DUP": ("E", "duplicate pearl"),
    "E-PEARL-COUNT": ("E", "too few pearls"),
    # grounding
    "E-EVIDENCE": ("E", "evidence quote is missing, wrong length, or not verbatim inside the item's section"),
    "E-NUM": ("E", "a number in a card back / pearl / correct option does not appear in the topic text"),
    "W-NUM": ("W", "a number in an explanation or distractor does not appear in the topic text"),
    # identity / churn
    "E-ITEM": ("E", "item is not an object, or required field missing / wrong type"),
    "E-KEY-DUP": ("E", "duplicate item key within a kind"),
    "E-KEY-RENAME": ("E", "an existing item id now appears under a different key"),
    "E-CHURN": ("E", "too many existing items dropped in one update"),
    "E-SECTION": ("E", "item.section is not a section id of topic.md"),
    "W-NEW": ("W", "items added"),
    "W-DROP": ("W", "items dropped"),
}


def severity(code):
    return CODES[code][0]
