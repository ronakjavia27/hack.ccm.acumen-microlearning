"""Shared MCQ option-quality rules (used by mcq_generator, the console and repair scripts).

Rule: every distractor must be within OPTION_LEN_TOL characters of the correct option, so
length never gives the answer away. Put qualifiers and rationale in the explanation.
"""

OPTION_LEN_TOL = 10


def _text(o):
    return str(o.get("text", "") if isinstance(o, dict) else o).strip()


def option_length_issues(options, answer_index, tol=OPTION_LEN_TOL):
    """Return [(index, length, delta)] of distractors outside +/-tol chars of the correct option."""
    texts = [_text(o) for o in options]
    if not 0 <= answer_index < len(texts):
        return []
    ref = len(texts[answer_index])
    return [(i, len(t), len(t) - ref) for i, t in enumerate(texts)
            if i != answer_index and abs(len(t) - ref) > tol]
