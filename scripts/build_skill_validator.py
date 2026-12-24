#!/usr/bin/env python3
"""Build the chat skill's single-file validator from the repo's own note_bundle sources.

    python scripts/build_skill_validator.py            # (re)write validate_bundle.py + dialect.md in .claude/skills/hackccm-{note,practical,guideline}-bundle/
    python scripts/build_skill_validator.py --check    # exit 1 if the committed file is stale (CI / pre-commit)
    python scripts/build_skill_validator.py --zip      # also write dist/hackccm-note-bundle.zip and hackccm-guideline-bundle.zip for claude.ai upload
    python scripts/build_skill_validator.py --plugin-zip   # also write dist/hackccm-notes-bundle-plugin.zip: the plugin layout
                                                       # (.claude-plugin/plugin.json + skills/hackccm-notes-bundle/) that updates
                                                       # the installed "hackccm-notes-bundle" plugin in Claude chat

The generated file embeds spec.py, svg.py, parse.py, render.py, plain.py and validate.py UNCHANGED (zlib+base64, with
sha256 per module) plus the subtopic vocabulary, and loads them as a private package at run time. So the
skill's validator and the ingester's validator are the same code, not a re-implementation, and
scripts/test_note_bundle.py fails if the committed copy is not exactly what this script produces.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import sys
import zipfile
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "acumen_core", "note_bundle")
SKILL = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle")
OUT = os.path.join(SKILL, "validate_bundle.py")
PSKILL = os.path.join(ROOT, ".claude", "skills", "hackccm-practical-bundle")     # same validator + dialect, practical guidance
POUT = os.path.join(PSKILL, "validate_bundle.py")
GSKILL = os.path.join(ROOT, ".claude", "skills", "hackccm-guideline-bundle")     # same validator + dialect, guideline guidance and tool
GOUT = os.path.join(GSKILL, "validate_bundle.py")
ORDER = ("spec", "svg", "parse", "render", "plain", "validate")      # dependency order

TEMPLATE = '''#!/usr/bin/env python3
"""GENERATED FILE - do not edit. Built by scripts/build_skill_validator.py from the hack.CCM repo.

Validates a note bundle (topic.md + items.json) with EXACTLY the code the ingester runs (dialect %(dialect)d).
Pure standard library; runs in Claude's code sandbox, on Windows, anywhere with Python 3.8+.

    python validate_bundle.py topic.md items.json          # exit 0 = accepted, 1 = rejected
    python validate_bundle.py topic.md items.json --json   # machine-readable report
    python validate_bundle.py --init my-new-slug           # the two correct first lines for a NEW note
    python validate_bundle.py --explain E-EVIDENCE         # what a code means
    python validate_bundle.py --codes                      # every code with its meaning
    python validate_bundle.py --vocab                      # known systems and their subtopics
    python validate_bundle.py --hashes                     # sha256 of each embedded module (drift check)
"""
import base64
import hashlib
import json
import sys
import types
import zlib

DIALECT = %(dialect)d
_MODULES = [
%(modules)s
]
_VOCAB = json.loads(%(vocab)r)


def _load():
    pkg = types.ModuleType("hcm_bundle_skill")
    pkg.__path__ = []
    sys.modules["hcm_bundle_skill"] = pkg
    for name, sha, blob in _MODULES:
        src = zlib.decompress(base64.b64decode(blob)).decode("utf-8")
        if hashlib.sha256(src.encode("utf-8")).hexdigest() != sha:
            raise SystemExit("embedded module %%s is corrupted (hash mismatch); re-download validate_bundle.py" %% name)
        mod = types.ModuleType("hcm_bundle_skill." + name)
        mod.__package__ = "hcm_bundle_skill"
        mod.__file__ = "<hcm_bundle_skill/%%s.py>" %% name
        sys.modules[mod.__name__] = mod
        setattr(pkg, name, mod)
        exec(compile(src, mod.__file__, "exec"), mod.__dict__)
    pkg.validate.VOCAB_OVERRIDE = _VOCAB
    return pkg


def _read(path):
    with open(path, "rb") as f:
        raw = f.read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as ex:
        raise SystemExit("%%s is not UTF-8 text (%%s). Save the file as UTF-8." %% (path, ex))


def main(argv):
    pkg = _load()
    spec, parse, validate = pkg.spec, pkg.parse, pkg.validate
    if "--hashes" in argv:
        for name, sha, _ in _MODULES:
            print("%%-10s %%s" %% (name, sha))
        return 0
    if "--codes" in argv:
        for c, (sev, d) in spec.CODES.items():
            print("%%-22s %%s  %%s" %% (c, sev, d))
        return 0
    if "--explain" in argv:
        c = argv[argv.index("--explain") + 1]
        if c not in spec.CODES:
            print("unknown code %%r" %% c)
            return 1
        print("%%s (%%s): %%s" %% (c, "rejects the bundle" if spec.CODES[c][0] == "E" else "warning only", spec.CODES[c][1]))
        return 0
    if "--vocab" in argv:
        for s in sorted(_VOCAB):
            print("%%s: %%s" %% (s, "; ".join(_VOCAB[s])))
        print("also allowed systems: %%s" %% ", ".join(spec.EXTRA_SYSTEMS))
        return 0
    if "--init" in argv:
        slug = argv[argv.index("--init") + 1]
        print(parse.make_header(slug))
        print('{"_bundle": "%%s", "uid": null, "rev": 0, "dialect": %%d,' %% (slug, spec.DIALECT))
        return 0
    files = [a for a in argv if not a.startswith("--")]
    if len(files) != 2:
        print(__doc__)
        return 2
    rep = validate.validate_bundle(_read(files[0]), _read(files[1]), mode="chat")
    if "--json" in argv:
        print(json.dumps(rep.as_dict(), ensure_ascii=False, indent=1))
    else:
        print(rep.render())
        st = rep.stats
        print("topic: %%s words, %%s sections | cards %%s, mcqs %%s, pearls %%s" %% (
            st.get("words"), st.get("sections"), st.get("cards"), st.get("mcqs"), st.get("pearls")))
        print("RESULT: %%s" %% ("OK - ready to drop in the DROP folder" if rep.ok else "REJECTED (%%d error(s)) - fix and run again" %% len(rep.errors)))
    return 0 if rep.ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
'''


def build():
    mods = []
    for name in ORDER:
        src = open(os.path.join(PKG, name + ".py"), encoding="utf-8", newline="").read().replace("\r\n", "\n")
        sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
        blob = base64.b64encode(zlib.compress(src.encode("utf-8"), 9)).decode("ascii")
        wrapped = "\n".join("        " + repr(blob[i:i + 96]) for i in range(0, len(blob), 96))
        mods.append("    (%r, %r, (\n%s\n    ))," % (name, sha, wrapped.replace("        ", "        ", 1)))
    vocab = json.load(open(os.path.join(ROOT, "acumen_core", "subtopics.json"), encoding="utf-8"))
    sys.path.insert(0, ROOT)
    from acumen_core.note_bundle import spec
    # adjacent string literals inside (...) concatenate, so each blob is one string
    return TEMPLATE % {"dialect": spec.DIALECT, "modules": "\n".join(mods),
                       "vocab": json.dumps(vocab, ensure_ascii=False, sort_keys=True)}


DIALECT_OUT = os.path.join(SKILL, "dialect.md")
PDIALECT_OUT = os.path.join(PSKILL, "dialect.md")
GDIALECT_OUT = os.path.join(GSKILL, "dialect.md")
DIALECT_HEAD = """# HCM-Markdown dialect 1: grammar reference

GENERATED from `docs/NOTE_BUNDLE_SPEC.md` (sections 1-6 and 8) by `scripts/build_skill_validator.py`. Do not edit.
The validator (`validate_bundle.py`) is the authority: if this page and the validator disagree, the validator wins.

"""


def build_dialect():
    """Sections 1-6 and 8 of the spec doc, verbatim, so the skill's grammar reference cannot drift from the repo."""
    doc = open(os.path.join(ROOT, "docs", "NOTE_BUNDLE_SPEC.md"), encoding="utf-8", newline="").read().replace("\r\n", "\n")
    parts = re.split(r"(?m)^(?=## \d+\. )", doc)
    keep = [x.rstrip() + "\n" for x in parts if re.match(r"## (1|2|3|4|5|6|8)\. ", x)]
    assert len(keep) == 7, "spec doc sections changed; update build_dialect()"
    return DIALECT_HEAD + "\n".join(keep)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--zip", action="store_true")
    ap.add_argument("--plugin-zip", action="store_true")
    a = ap.parse_args()
    text = build()
    dtext = build_dialect()
    if a.check:
        stale = 0
        for path, want in ((OUT, text), (DIALECT_OUT, dtext), (POUT, text), (PDIALECT_OUT, dtext), (GOUT, text), (GDIALECT_OUT, dtext)):
            cur = open(path, encoding="utf-8", newline="").read() if os.path.exists(path) else ""
            if cur != want:
                print("STALE: %s differs from the repo sources; run python scripts/build_skill_validator.py" % os.path.relpath(path, ROOT))
                stale = 1
        if not stale:
            print("up to date")
        return stale
    os.makedirs(SKILL, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", os.path.relpath(OUT, ROOT), "(%d bytes)" % len(text.encode("utf-8")))
    with open(DIALECT_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(dtext)
    print("wrote", os.path.relpath(DIALECT_OUT, ROOT))
    for path, body in ((POUT, text), (PDIALECT_OUT, dtext), (GOUT, text), (GDIALECT_OUT, dtext)):   # identical validator + grammar in every skill
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(body)
        print("wrote", os.path.relpath(path, ROOT))
    if a.zip:
        dist = os.path.join(ROOT, "dist")
        os.makedirs(dist, exist_ok=True)
        for folder in (SKILL, GSKILL):
            name = os.path.basename(folder)
            zp = os.path.join(dist, name + ".zip")
            with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
                for dp, dn, fn in os.walk(folder):
                    dn[:] = sorted(d for d in dn if d != "__pycache__")
                    for n in sorted(fn):
                        p = os.path.join(dp, n)
                        zi = zipfile.ZipInfo(os.path.join(name, os.path.relpath(p, folder)).replace(os.sep, "/"), (2026, 1, 1, 0, 0, 0))
                        zi.compress_type = zipfile.ZIP_DEFLATED
                        zi.external_attr = 0o644 << 16
                        z.writestr(zi, open(p, "rb").read())
            print("wrote", os.path.relpath(zp, ROOT))
    if a.plugin_zip:
        print("wrote", os.path.relpath(write_plugin_zip(), ROOT))
    return 0


PLUGIN_NAME = "hackccm-notes-bundle"
PLUGIN_VERSION = "1.1.0"


def write_plugin_zip():
    """dist/hackccm-notes-bundle-plugin.zip, same layout as the installed plugin (zip root = plugin root); the skill is
    the repo skill with its name/heading set to the plugin's skill name. Deterministic (fixed timestamps)."""
    dist = os.path.join(ROOT, "dist")
    os.makedirs(dist, exist_ok=True)
    zp = os.path.join(dist, "hackccm-notes-bundle-plugin.zip")
    skill_md = open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8", newline="").read()
    fm = skill_md.split("---", 2)[1]
    desc = re.search(r"(?m)^description: (.*)$", fm).group(1).strip()
    skill_md = skill_md.replace("name: hackccm-note-bundle", "name: " + PLUGIN_NAME, 1).replace("# hackccm-note-bundle", "# " + PLUGIN_NAME, 1)
    manifest = json.dumps({"name": PLUGIN_NAME, "version": PLUGIN_VERSION, "description": desc}, ensure_ascii=False, indent=2) + "\n"
    files = [(".claude-plugin/plugin.json", manifest.encode("utf-8"))]
    for dp, dn, fn in os.walk(SKILL):
        dn[:] = sorted(d for d in dn if d != "__pycache__")
        for n in sorted(fn):
            p = os.path.join(dp, n)
            rel = os.path.relpath(p, SKILL).replace(os.sep, "/")
            data = skill_md.encode("utf-8") if rel == "SKILL.md" else open(p, "rb").read()
            files.append(("skills/%s/%s" % (PLUGIN_NAME, rel), data))
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(files):
            zi = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, data)
    return zp


if __name__ == "__main__":
    sys.exit(main())
