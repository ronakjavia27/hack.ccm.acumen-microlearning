"""Bundle store: one folder per note under NOTE_BUNDLES_DIR (stdlib only).

    <root>/<uid>/topic.md      the note (dialect 1)
    <root>/<uid>/items.json    cards[], mcqs[], pearls[]  (ids filled in by the ingester)
    <root>/<uid>/meta.json     identity, taxonomy, legacy ids, hashes
    <root>/<uid>/history.jsonl append-only log, one line per accepted change

There is no registry file: the set of meta.json files IS the registry (nothing to drift). A write builds
the new folder next to the old one and swaps it in with renames, so a reader never sees half a bundle and
a crash leaves either the old or the new folder, never a mix.
"""

import hashlib
import json
import os
import secrets
import shutil
import time
from datetime import datetime, timezone

from . import spec

_CACHE = {}          # root -> (signature, [meta, ...])


def default_root():
    try:
        from acumen_core import config
        return config.NOTE_BUNDLES_DIR
    except Exception:                                    # noqa: BLE001 - copy of this package outside the repo
        return os.environ.get("NOTE_BUNDLES_DIR") or os.path.join(os.getcwd(), "note_bundles")


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical_items(items_dict):
    """items.json as stored: stable key order inside the header, 1-space indent, trailing newline."""
    return json.dumps(items_dict, ensure_ascii=False, indent=1) + "\n"


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def practical_root():
    try:
        from acumen_core import config
        return config.PRACTICAL_BUNDLES_DIR
    except Exception:                                    # noqa: BLE001 - copy of this package outside the repo
        return os.environ.get("PRACTICAL_BUNDLES_DIR") or os.path.join(os.getcwd(), "practical_bundles")


def guideline_root():
    try:
        from acumen_core import config
        return config.GUIDELINE_BUNDLES_DIR
    except Exception:                                    # noqa: BLE001 - copy of this package outside the repo
        return os.environ.get("GUIDELINE_BUNDLES_DIR") or os.path.join(os.getcwd(), "guideline_bundles")


ROOTS = {"theory": default_root, "practical": practical_root, "guideline": guideline_root}


class Store:
    """One bundle root. `kind` is "theory" (default), "practical" or "guideline": the validator refuses a note whose
    frontmatter `kind` does not match (E-KIND), so a page can never land in another kind's store."""

    def __init__(self, root=None, kind="theory"):
        self.kind = kind
        self.root = os.path.abspath(root or ROOTS[kind]())

    # ------------------------------------------------------------------ read
    def _dirs(self):
        if not os.path.isdir(self.root):
            return []
        return sorted(d for d in os.listdir(self.root)
                      if not d.startswith(".") and os.path.isfile(os.path.join(self.root, d, "meta.json")))

    def scan(self):
        """All metas, cached in-process and invalidated when a meta.json changes (mtime+size signature)."""
        dirs = self._dirs()
        sig = tuple((d, os.stat(os.path.join(self.root, d, "meta.json")).st_mtime_ns,
                     os.stat(os.path.join(self.root, d, "meta.json")).st_size) for d in dirs)
        hit = _CACHE.get(self.root)
        if hit and hit[0] == sig:
            return hit[1]
        metas = []
        for d in dirs:
            try:
                with open(os.path.join(self.root, d, "meta.json"), encoding="utf-8") as f:
                    m = json.load(f)
            except (OSError, ValueError):
                continue
            if m.get("uid") == d:
                metas.append(m)
        _CACHE[self.root] = (sig, metas)
        return metas

    def find_by_slug(self, slug):
        for m in self.scan():
            if m.get("slug") == slug:
                return m["uid"]
        return None

    def exists(self, uid):
        return os.path.isfile(os.path.join(self.root, uid, "meta.json"))

    def load(self, uid):
        """-> {"meta","topic","items"(dict)} or None. `items` is the parsed items.json (header keys included)."""
        d = os.path.join(self.root, uid)
        try:
            with open(os.path.join(d, "meta.json"), encoding="utf-8") as f:
                meta = json.load(f)
            with open(os.path.join(d, "topic.md"), encoding="utf-8") as f:
                topic = f.read()
            with open(os.path.join(d, "items.json"), encoding="utf-8") as f:
                items = json.load(f)
        except (OSError, ValueError):
            return None
        return {"meta": meta, "topic": topic, "items": items}

    def history(self, uid):
        p = os.path.join(self.root, uid, "history.jsonl")
        if not os.path.isfile(p):
            return []
        out = []
        with open(p, encoding="utf-8") as f:
            for ln in f:
                if ln.strip():
                    try:
                        out.append(json.loads(ln))
                    except ValueError:
                        pass
        return out

    # ------------------------------------------------------------------ identity
    def new_uid(self):
        existing = {m["uid"] for m in self.scan()}
        for kind in ROOTS:                                # ids stay unique across the theory, practical and guideline roots
            try:
                other = Store(kind=kind)
                if kind != self.kind and other.root != self.root:
                    existing |= {m["uid"] for m in other.scan()}
            except Exception:                             # noqa: BLE001
                pass
        for _ in range(1000):
            uid = "".join(secrets.choice(spec.UID_ALPHABET) for _ in range(spec.UID_LEN))
            if uid not in existing and not os.path.exists(os.path.join(self.root, uid)):
                return uid
        raise RuntimeError("could not find a free uid")

    # ------------------------------------------------------------------ write
    def write(self, uid, meta, topic_text, items_dict, action, note=""):
        """Atomically (re)place the bundle folder and append a history line. Returns the new meta.

        `meta` must already carry uid/slug/rev; hashes, timestamps and counts are filled in here.
        The caller has validated everything first: this method never half-writes."""
        os.makedirs(self.root, exist_ok=True)
        items_text = canonical_items(items_dict)
        meta = dict(meta)
        meta.update({"uid": uid, "dialect": spec.DIALECT, "topic_sha": sha256_text(topic_text),
                     "items_sha": sha256_text(items_text), "updated_at": now_iso(),
                     "counts": {k: len(items_dict.get(k, [])) for k in ("cards", "mcqs", "pearls")}})
        meta.setdefault("created_at", meta["updated_at"])
        prev_hist = os.path.join(self.root, uid, "history.jsonl")
        hist = ""
        if os.path.isfile(prev_hist):
            with open(prev_hist, encoding="utf-8") as f:
                hist = f.read()
        entry = {"ts": meta["updated_at"], "rev": meta["rev"], "action": action, "counts": meta["counts"],
                 "topic_sha": meta["topic_sha"][:12], "items_sha": meta["items_sha"][:12], "note": note}
        tmp = os.path.join(self.root, ".tmp-%s-%s" % (uid, secrets.token_hex(4)))
        os.makedirs(tmp)
        try:
            for name, text in (("topic.md", topic_text), ("items.json", items_text),
                               ("meta.json", json.dumps(meta, ensure_ascii=False, indent=1, sort_keys=True) + "\n"),
                               ("history.jsonl", hist + json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n")):
                with open(os.path.join(tmp, name), "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
                    f.flush()
                    os.fsync(f.fileno())
            final = os.path.join(self.root, uid)
            old = None
            if os.path.isdir(final):
                old = os.path.join(self.root, ".old-%s-%s" % (uid, secrets.token_hex(4)))
                os.rename(final, old)
            try:
                os.rename(tmp, final)
            except OSError:
                if old:
                    os.rename(old, final)                 # put the previous version back
                raise
            if old:
                shutil.rmtree(old, ignore_errors=True)
        finally:
            if os.path.isdir(tmp):
                shutil.rmtree(tmp, ignore_errors=True)
        _CACHE.pop(self.root, None)
        return meta

    def cleanup_stale(self, max_age_s=3600):
        """Remove .tmp-/.old- folders left by a crashed write (older than max_age_s)."""
        n = 0
        if not os.path.isdir(self.root):
            return 0
        for d in os.listdir(self.root):
            if d.startswith((".tmp-", ".old-")):
                p = os.path.join(self.root, d)
                if time.time() - os.path.getmtime(p) > max_age_s:
                    shutil.rmtree(p, ignore_errors=True)
                    n += 1
        return n
