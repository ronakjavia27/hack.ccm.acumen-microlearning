"""Projection of a note bundle's items into the stores the portal and the console already read.

The bundle (`items.json`) is the source of truth; this module makes the three legacy stores agree with it:

    cards   -> output_files/flashcards/{System}/{subtopic-slug}.json   (data.bundle_uid / key / bundle_sha)
    MCQs    -> output_files/mcqs/{System}/{Subtopic}.json              (bundle_uid / key / bundle_sha)
    pearls  -> pearls.json                                             (bundle_uid / key / bundle_sha)

Rules (plan 3.7):
  * Ownership = a store item carries this bundle's `bundle_uid`. Only owned items are ever removed.
  * An existing store item whose id equals a bundle item id is CLAIMED: stamped with the three bundle keys,
    its text taken from the bundle, its placement kept (a card only moves when the item names a `subtopic`).
  * Console-edit protection: `bundle_sha` is the hash of the item's projected content. If an owned store item
    no longer matches its recorded hash (someone edited it in the console), it is HELD (reported as a
    conflict) and left alone, unless the bundle's content equals the store's.
  * A store MCQ with status "rejected" is never revived; the status of an existing MCQ is never changed.
  * Items not in the bundle, and store items owned by nobody, are never touched.
  * Idempotent: planning twice yields zero operations; nothing is written unless something changed.
  * Items the bundle dropped are removed (owned items only); a plan that would remove more than 30% of a
    bundle's owned items (and more than 5) is refused unless `allow_churn`.

Everything works on in-memory copies first (`plan_bundle`), so `--dry-run` shows the exact diff and `apply`
writes only the files that changed (atomic temp+rename per file). No network, no LLM. Pipeline-side module
(not imported by the portal).
"""

import copy
import hashlib
import json
import os
import re
from datetime import datetime
from uuid import uuid4

KINDS = ("cards", "mcqs", "pearls")
CHURN_MIN = 5
CHURN_FRAC = 0.30


# --------------------------------------------------------------------------- targets
class Targets:
    """Where the three stores live. `is_real` = the repo's own stores (the flashcard index is rebuilt then)."""

    def __init__(self, flashcards_dir, mcqs_dir, pearls_path, is_real=False):
        self.flashcards_dir, self.mcqs_dir, self.pearls_path, self.is_real = flashcards_dir, mcqs_dir, pearls_path, is_real


def real_targets():
    from acumen_core import config as cfg
    return Targets(cfg.FLASHCARDS_DIR, os.path.join(cfg.OUTPUT_DIR, "mcqs"), cfg.PEARLS_JSON, is_real=True)


# --------------------------------------------------------------------------- helpers
def _sha(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def card_content(c):
    return {"front": (c.get("front") or "").strip(), "back": (c.get("back") or "").strip(), "tags": list(c.get("tags") or [])}


def mcq_content(q):
    return {"stem": q.get("stem"), "options": [{"key": o.get("key"), "text": o.get("text")} for o in q.get("options") or []],
            "answer": q.get("answer"), "explanation": q.get("explanation"), "pearl": q.get("pearl") or None,
            "difficulty": q.get("difficulty"), "tags": list(q.get("tags") or [])}


def pearl_content(p):
    return {"pearl": p.get("pearl") if "pearl" in p else p.get("text"), "topic": p.get("topic") or ""}


def _slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-") or "card"


def _safe_name(s):
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", str(s or "General")).strip(" .")
    return s or "General"


def _now():
    return datetime.now().isoformat(timespec="seconds")


def _atomic_write(path, obj):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp-%d" % os.getpid()
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def _read(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return default


def note_info(meta):
    leg = meta.get("legacy") or {}
    kind = "guideline" if meta.get("kind") == "guideline" else "theory"
    rel = (meta.get("source_file") if kind == "guideline" else None) or leg.get("rel") or meta["uid"]   # guideline items point at its source file
    alias_rels = {a.get("rel") for a in (leg.get("aliases") or []) if isinstance(a, dict) and a.get("rel")}
    return {"uid": meta["uid"], "slug": meta.get("slug"), "rev": meta.get("rev", 0), "title": meta.get("title") or meta.get("slug"),
            "system": meta.get("system") or "General", "subtopic": meta.get("subtopic") or "General", "rel": rel,
            "alias_rels": alias_rels, "kind": kind}


def _same_note_ref(old, info):
    """True when a store reference (source.ref / source_file / file_name) already means this note or one retired into it."""
    if not old or old == info["rel"]:
        return False
    return old in info["alias_rels"] or os.path.basename(str(old)) == os.path.basename(info["rel"])


# --------------------------------------------------------------------------- store state
class State:
    """In-memory copy of the three stores with dirty tracking; everything a plan mutates lives here."""

    def __init__(self, targets):
        self.t = targets
        self.card_files = {}                    # path -> data
        self.card_loc = {}                      # card id -> path
        self.mcq_files = {}
        self.mcq_loc = {}
        self.pearls = _read(targets.pearls_path, [])
        self.dirty_cards, self.dirty_mcqs, self.pearls_dirty = set(), set(), False
        self.deleted_card_files = set()
        self._load()

    def _load(self):
        for base, files, loc in ((self.t.flashcards_dir, self.card_files, self.card_loc), (self.t.mcqs_dir, self.mcq_files, self.mcq_loc)):
            key = "cards" if base == self.t.flashcards_dir else "questions"
            if not os.path.isdir(base):
                continue
            for system in sorted(os.listdir(base)):
                sd = os.path.join(base, system)
                if not os.path.isdir(sd):
                    continue
                for fn in sorted(os.listdir(sd)):
                    if not fn.endswith(".json"):
                        continue
                    p = os.path.join(sd, fn)
                    d = _read(p, None)
                    if not isinstance(d, dict):
                        continue
                    files[p] = d
                    for it in d.get(key) or []:
                        if it.get("id") and it["id"] not in loc:
                            loc[it["id"]] = p
        self.pearl_idx = {str(p.get("id")): p for p in self.pearls if p.get("id") is not None}

    # --- cards
    def card_path(self, system, subtopic):
        return os.path.join(self.t.flashcards_dir, system, _slugify(subtopic or "General")[:60] + ".json")

    def get_card(self, cid):
        p = self.card_loc.get(cid)
        if not p:
            return None, None
        for c in self.card_files[p].get("cards") or []:
            if c.get("id") == cid:
                return p, c
        return p, None

    def put_card(self, card, path):
        d = self.card_files.get(path)
        if d is None:
            d = {"id": "%s/%s" % (card["system"], card["subtopic"]), "system": card["system"], "subtopic": card["subtopic"],
                 "cards": [], "card_count": 0, "created_at": _now()}
            self.card_files[path] = d
        cards = d.setdefault("cards", [])
        for i, c in enumerate(cards):
            if c.get("id") == card["id"]:
                cards[i] = card
                break
        else:
            cards.append(card)
        self.card_loc[card["id"]] = path
        self.dirty_cards.add(path)

    def drop_card(self, cid):
        p = self.card_loc.pop(cid, None)
        if p:
            d = self.card_files[p]
            d["cards"] = [c for c in d.get("cards") or [] if c.get("id") != cid]
            self.dirty_cards.add(p)

    # --- mcqs
    def get_mcq(self, qid):
        p = self.mcq_loc.get(qid)
        if not p:
            return None, None
        for q in self.mcq_files[p].get("questions") or []:
            if q.get("id") == qid:
                return p, q
        return p, None

    def put_mcq(self, q, path, system=None, subtopic=None):
        d = self.mcq_files.get(path)
        if d is None:
            d = {"system": system, "subtopic": subtopic, "questions": []}
            self.mcq_files[path] = d
        qs = d.setdefault("questions", [])
        for i, x in enumerate(qs):
            if x.get("id") == q["id"]:
                qs[i] = q
                break
        else:
            qs.append(q)
        self.mcq_loc[q["id"]] = path
        self.dirty_mcqs.add(path)

    def drop_mcq(self, qid):
        p = self.mcq_loc.pop(qid, None)
        if p:
            d = self.mcq_files[p]
            d["questions"] = [q for q in d.get("questions") or [] if q.get("id") != qid]
            self.dirty_mcqs.add(p)

    def next_pearl_id(self):
        n = 0
        for p in self.pearls:
            s = str(p.get("id", ""))
            if s.isdigit():
                n = max(n, int(s))
        return str(n + 1)


# --------------------------------------------------------------------------- plan
class Plan:
    def __init__(self, info):
        self.info = info
        self.ops = []                           # {"kind","op","id","key","detail"}
        self.conflicts = []
        self.items = None                       # items dict with ids assigned (deep copy)
        self.refused = None

    def op(self, kind, op, item_id, key, detail=""):
        self.ops.append({"kind": kind, "op": op, "id": item_id, "key": key, "detail": detail})

    def counts(self):
        out = {}
        for o in self.ops:
            out.setdefault(o["kind"], {}).setdefault(o["op"], 0)
            out[o["kind"]][o["op"]] += 1
        return out

    def changed(self):
        return bool(self.ops)


def _plan_cards(st, info, items, plan, now):
    uid = info["uid"]
    desired = {}
    for c in items.get("cards") or []:
        if c.get("deck") is False:
            continue
        desired[c["key"]] = c
    keep_ids = set()
    for key, c in desired.items():
        cid = c.get("id")
        content = card_content(c)
        sha = _sha(content)
        path, cur = (st.get_card(cid) if cid else (None, None))
        if cur is not None:
            d = cur.get("data") or {}
            owner = d.get("bundle_uid")
            if owner and owner != uid:
                plan.conflicts.append({"kind": "cards", "id": cid, "key": key, "why": "id owned by bundle %s" % owner})
                keep_ids.add(cid)
                continue
            new = copy.deepcopy(cur)
            new["front"], new["back"] = content["front"], content["back"]
            if content["tags"]:
                new["tags"] = content["tags"]
            sha = _sha(card_content(new))
            if owner == uid and d.get("bundle_sha") and _sha(card_content(cur)) != d["bundle_sha"] and _sha(card_content(cur)) != sha:
                plan.conflicts.append({"kind": "cards", "id": cid, "key": key, "why": "edited in the console since the last projection"})
                keep_ids.add(cid)
                continue
            nd = dict(d)
            if (cur.get("source") or "") != "bundle":
                nd.setdefault("legacy_source", cur.get("source"))
            nd["bundle_uid"], nd["key"], nd["bundle_sha"] = uid, key, sha
            if c.get("tier"):
                nd.setdefault("tier", c["tier"])      # an existing tier (e.g. "authored") is kept: it is engine metadata, not content
            new["data"] = nd
            new["source"] = "bundle"
            if _same_note_ref(cur.get("source_file"), info) or not cur.get("source_file"):
                new["source_file"] = info["rel"]
            target = path
            if c.get("subtopic"):
                from acumen_core.flashcards import canonical_subtopic
                sub = canonical_subtopic(cur.get("system") or info["system"], c["subtopic"])
                if sub != cur.get("subtopic"):
                    new["subtopic"] = sub
                    target = st.card_path(new["system"], sub)
            if new == cur and target == path:
                keep_ids.add(cid)
                continue
            new["updated_at"] = now
            if target != path:
                st.drop_card(cid)
            st.put_card(new, target)
            plan.op("cards", "move" if target != path else "update", cid, key,
                    "claimed" if owner != uid else ("text" if (cur.get("front"), cur.get("back")) != (new["front"], new["back"]) else "restamp"))
            keep_ids.add(cid)
            continue
        # new card
        from acumen_core.flashcards import canonical_subtopic
        cid = cid or str(uuid4())
        c["id"] = cid
        sub = canonical_subtopic(info["system"], c.get("subtopic") or info["subtopic"])
        card = {"id": cid, "slug": _slugify(content["front"]), "front": content["front"], "back": content["back"],
                "system": info["system"], "subtopic": sub, "tags": content["tags"],
                "data": {"original_subtopic": sub, "tier": c.get("tier"), "bundle_uid": uid, "key": key, "bundle_sha": sha},
                "source": "bundle", "source_file": info["rel"], "status": "active", "edit_history": [],
                "created_at": now, "updated_at": now}
        st.put_card(card, st.card_path(info["system"], sub))
        plan.op("cards", "add", cid, key, "%s/%s" % (info["system"], sub))
        keep_ids.add(cid)
    # owned cards that left the bundle
    for p, d in list(st.card_files.items()):
        for cur in list(d.get("cards") or []):
            if (cur.get("data") or {}).get("bundle_uid") == uid and cur.get("id") not in keep_ids:
                st.drop_card(cur["id"])
                plan.op("cards", "remove", cur["id"], (cur.get("data") or {}).get("key"), "no longer in the bundle")


def _plan_mcqs(st, info, items, plan, now):
    uid = info["uid"]
    keep_ids = set()
    for m in items.get("mcqs") or []:
        key, qid = m["key"], m.get("id")
        content = mcq_content(m)
        sha = _sha(content)
        path, cur = (st.get_mcq(qid) if qid else (None, None))
        if cur is not None:
            owner = cur.get("bundle_uid")
            if owner and owner != uid:
                plan.conflicts.append({"kind": "mcqs", "id": qid, "key": key, "why": "id owned by bundle %s" % owner})
                keep_ids.add(qid)
                continue
            new = copy.deepcopy(cur)
            for k in ("stem", "answer", "explanation", "difficulty"):
                new[k] = content[k]
            new["options"] = [dict(o) for o in content["options"]]
            if content["pearl"]:
                new["pearl"] = content["pearl"]
            if content["tags"]:
                new["tags"] = content["tags"]
            sha = _sha(mcq_content(new))
            if owner == uid and cur.get("bundle_sha") and _sha(mcq_content(cur)) != cur["bundle_sha"] and _sha(mcq_content(cur)) != sha:
                plan.conflicts.append({"kind": "mcqs", "id": qid, "key": key, "why": "edited in the console since the last projection"})
                keep_ids.add(qid)
                continue
            new["bundle_uid"], new["key"], new["bundle_sha"] = uid, key, sha
            src = dict(new.get("source") or {})
            if _same_note_ref(src.get("ref"), info):
                src["ref"] = info["rel"]
                new["source"] = src
            if new == cur:
                keep_ids.add(qid)
                continue
            st.put_mcq(new, path)
            plan.op("mcqs", "update", qid, key, "claimed" if owner != uid else "text")
            keep_ids.add(qid)
            continue
        qid = qid or str(uuid4())
        m["id"] = qid
        q = {"id": qid, "stem": content["stem"], "options": content["options"], "answer": content["answer"],
             "explanation": content["explanation"], "difficulty": content["difficulty"], "tags": content["tags"],
             "source": {"kind": info["kind"], "ref": info["rel"], "title": info["title"]},
             "status": m.get("status") or "published", "created_at": now, "origin": "bundle",
             "bundle_uid": uid, "key": key, "bundle_sha": sha}
        if content["pearl"]:
            q["pearl"] = content["pearl"]
        path = os.path.join(st.t.mcqs_dir, _safe_name(info["system"]), _safe_name(info["subtopic"]) + ".json")
        st.put_mcq(q, path, info["system"], info["subtopic"])
        plan.op("mcqs", "add", qid, key, "%s/%s" % (info["system"], info["subtopic"]))
        keep_ids.add(qid)
    for p, d in list(st.mcq_files.items()):
        for cur in list(d.get("questions") or []):
            if cur.get("bundle_uid") == uid and cur.get("id") not in keep_ids:
                st.drop_mcq(cur["id"])
                plan.op("mcqs", "remove", cur["id"], cur.get("key"), "no longer in the bundle")


def _plan_pearls(st, info, items, plan, now):
    uid = info["uid"]
    keep_ids = set()
    stamp = datetime.now().strftime("%d-%m-%Y %H:%M")
    for p in items.get("pearls") or []:
        key, pid = p["key"], (str(p["id"]) if p.get("id") is not None else None)
        content = pearl_content(p)
        sha = _sha(content)
        cur = st.pearl_idx.get(pid) if pid else None
        if cur is not None:
            owner = cur.get("bundle_uid")
            if owner and owner != uid:
                plan.conflicts.append({"kind": "pearls", "id": pid, "key": key, "why": "id owned by bundle %s" % owner})
                keep_ids.add(pid)
                continue
            new = dict(cur)
            new["pearl"] = content["pearl"]
            if content["topic"]:
                new["topic"] = content["topic"]
            sha = _sha(pearl_content(new))
            if owner == uid and cur.get("bundle_sha") and _sha(pearl_content(cur)) != cur["bundle_sha"] and _sha(pearl_content(cur)) != sha:
                plan.conflicts.append({"kind": "pearls", "id": pid, "key": key, "why": "edited in the console since the last projection"})
                keep_ids.add(pid)
                continue
            new["bundle_uid"], new["key"], new["bundle_sha"] = uid, key, sha
            if _same_note_ref(cur.get("file_name"), info):
                new["file_name"] = info["rel"]
            if new == cur:
                keep_ids.add(pid)
                continue
            cur.clear()
            cur.update(new)
            st.pearls_dirty = True
            plan.op("pearls", "update", pid, key, "claimed" if owner != uid else "text")
            keep_ids.add(pid)
            continue
        pid = pid or st.next_pearl_id()
        p["id"] = pid
        row = {"id": pid, "timestamp": stamp, "source_paper": info["title"], "doi": "", "author": "", "system": info["system"],
               "type": "Guideline" if info["kind"] == "guideline" else "Theory", "pearl": content["pearl"], "remarks": "", "file_name": info["rel"], "topic": content["topic"],
               "subtopic": info["subtopic"], "bundle_uid": uid, "key": key, "bundle_sha": sha}
        st.pearls.append(row)
        st.pearl_idx[pid] = row
        st.pearls_dirty = True
        plan.op("pearls", "add", pid, key)
        keep_ids.add(pid)
    kept = []
    for r in st.pearls:
        if r.get("bundle_uid") == uid and str(r.get("id")) not in keep_ids:
            plan.op("pearls", "remove", str(r.get("id")), r.get("key"), "no longer in the bundle")
            st.pearls_dirty = True
            st.pearl_idx.pop(str(r.get("id")), None)
        else:
            kept.append(r)
    st.pearls[:] = kept


def owned_counts(st, uid):
    n = 0
    for d in st.card_files.values():
        n += sum(1 for c in d.get("cards") or [] if (c.get("data") or {}).get("bundle_uid") == uid)
    for d in st.mcq_files.values():
        n += sum(1 for q in d.get("questions") or [] if q.get("bundle_uid") == uid)
    n += sum(1 for p in st.pearls if p.get("bundle_uid") == uid)
    return n


def plan_bundle(st, meta, items, allow_churn=False):
    """Mutate `st` (in memory) so it agrees with the bundle; return the Plan. `items` is deep-copied; the copy
    with ids assigned is `plan.items` (the caller persists it in the bundle)."""
    info = note_info(meta)
    plan = Plan(info)
    plan.items = copy.deepcopy(items)
    now = _now()
    before = owned_counts(st, info["uid"])
    _plan_cards(st, info, plan.items, plan, now)
    _plan_mcqs(st, info, plan.items, plan, now)
    _plan_pearls(st, info, plan.items, plan, now)
    removed = sum(1 for o in plan.ops if o["op"] == "remove")
    if not allow_churn and removed > CHURN_MIN and before and removed > CHURN_FRAC * before:
        plan.refused = "E-CHURN: %d of %d owned items would be removed (pass allow_churn)" % (removed, before)
    return plan


def apply_state(st):
    """Write every changed file atomically; returns the list of written paths. Rebuilds the flashcard index when
    the targets are the repo's real stores."""
    written = []
    for p in sorted(st.dirty_cards):
        d = st.card_files[p]
        if d.get("cards"):
            d["card_count"] = len(d["cards"])
            d["updated_at"] = _now()
            d["id"] = "%s/%s" % (d.get("system"), d.get("subtopic"))
            _atomic_write(p, d)
        elif os.path.exists(p):
            os.remove(p)
        written.append(p)
    for p in sorted(st.dirty_mcqs):
        d = st.mcq_files[p]
        d["updated_at"] = _now()
        if d.get("questions"):
            _atomic_write(p, d)
        elif os.path.exists(p):
            os.remove(p)
        written.append(p)
    if st.pearls_dirty:
        _atomic_write(st.t.pearls_path, st.pearls)
        written.append(st.t.pearls_path)
    if st.dirty_cards and st.t.is_real:
        from acumen_core.flashcards import rebuild_flashcards_index
        rebuild_flashcards_index()
    st.dirty_cards, st.dirty_mcqs, st.pearls_dirty = set(), set(), False
    return written


def project_bundles(store, uids, targets, dry_run=True, allow_churn=False, persist_ids=True):
    """Project the given bundle uids (in order) onto `targets`. Returns (plans, written_paths).
    Persisting ids writes the updated items back into the bundle (Store.write, action "ids") before the stores
    are touched, so a crash can never leave store items whose ids the bundle does not know."""
    st = State(targets)
    plans = []
    for uid in uids:
        b = store.load(uid)
        plan = plan_bundle(st, b["meta"], b["items"], allow_churn=allow_churn)
        plans.append(plan)
        if plan.refused:
            return plans, []
    written = []
    if dry_run:
        return plans, written
    if persist_ids:
        for plan in plans:
            b = store.load(plan.info["uid"])
            if _ids_changed(b["items"], plan.items):
                store.write(plan.info["uid"], dict(b["meta"]), b["topic"], plan.items, "ids", "ids assigned by projection")
    written = apply_state(st)
    return plans, written


def _ids_changed(old, new):
    for k in KINDS:
        a = {x["key"]: x.get("id") for x in old.get(k) or []}
        b = {x["key"]: x.get("id") for x in new.get(k) or []}
        if a != b:
            return True
    return False
