#!/usr/bin/env python3
"""Sign every learner and admin out once, by deleting login sessions only.

    python scripts/sign_out_everyone.py          # count the sessions, change nothing
    python scripts/sign_out_everyone.py --yes    # delete them

Accounts, progress, bookmarks and settings are not touched (scripts/clear_auth_kv.py deletes accounts: do not
use it for this). Uses the KV_* keys from .env, or the local file when KV_LOCAL=1.
"""
import argparse
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from acumen_core.kv import KVUnavailable, kv_backend, kv_delete, kv_scan  # noqa: E402

PREFIX = "auth:session:"


def main():
    ap = argparse.ArgumentParser(description="Delete every login session, nothing else.")
    ap.add_argument("--yes", action="store_true", help="really delete (default: only count)")
    args = ap.parse_args()
    print("Database:", kv_backend()["backend"])
    try:
        keys = [k for k in kv_scan(PREFIX + "*") if k.startswith(PREFIX)]
        print(f"{len(keys)} login sessions found")
        if not args.yes:
            print("Nothing changed. Run again with --yes to sign everyone out.")
            return 0
        with ThreadPoolExecutor(max_workers=10) as pool:
            list(pool.map(kv_delete, keys))
        left = [k for k in kv_scan(PREFIX + "*") if k in set(keys)]
    except KVUnavailable as e:
        print(f"[X] {e}. Some sessions may remain: run it again.")
        return 1
    print(f"{len(keys) - len(left)} deleted, {len(left)} left")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
