"""Plain-assert tests for syncer.py (no pytest, no network). Builds a bare 'origin', a 'cloud' clone
(what Claude in the cloud changes) and a 'laptop' clone in a temp folder, then runs syncer.py as a
subprocess against the laptop.   python scripts/test_syncer.py [-k name]
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SYNCER = os.path.join(ROOT, "syncer.py")
ENV = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t",
           GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


def sh(cwd, *args, check=True):
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, env=ENV)
    assert not check or p.returncode == 0, (args, p.stderr)
    return p.stdout.strip()


def write(repo, rel, text):
    full = os.path.join(repo, *rel.split("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def read(repo, rel):
    with open(os.path.join(repo, *rel.split("/")), encoding="utf-8", newline="") as f:
        return f.read()


def exists(repo, rel):
    return os.path.exists(os.path.join(repo, *rel.split("/")))


def commit(repo, msg="c"):
    sh(repo, "add", "-A")
    sh(repo, "commit", "-q", "-m", msg)


class World:
    """origin (bare) + cloud + laptop, all on branch 'work'."""
    def __init__(self):
        self.tmp = tempfile.mkdtemp(prefix="syncer-test-")
        self.origin = os.path.join(self.tmp, "origin.git")
        self.cloud = os.path.join(self.tmp, "cloud")
        self.laptop = os.path.join(self.tmp, "laptop")
        sh(self.tmp, "init", "-q", "--bare", "-b", "work", self.origin)
        sh(self.tmp, "clone", "-q", self.origin, self.cloud)
        sh(self.cloud, "checkout", "-q", "-b", "work")
        write(self.cloud, "a.txt", "line1\nline2\nline3\nline4\nline5\n")
        write(self.cloud, "keep.txt", "keep\n")
        write(self.cloud, "runtime.log", "log v1\n")
        write(self.cloud, "sub/dir/x.py", "x = 1\n")
        write(self.cloud, "Theory MDs/n note.md", "# note\n")
        write(self.cloud, ".gitignore", "*.tmp\n")
        commit(self.cloud, "init")
        sh(self.cloud, "push", "-q", "-u", "origin", "work")
        sh(self.tmp, "clone", "-q", "-b", "work", self.origin, self.laptop)

    def cloud_push(self, msg="cloud"):
        commit(self.cloud, msg)
        sh(self.cloud, "push", "-q", "origin", "work")

    def run(self, *args, repo=None, stdin=None):
        target = repo or self.laptop
        p = subprocess.run([sys.executable, SYNCER, "--repo", target, *args], capture_output=True, text=True,
                           env=ENV, input=stdin if stdin is not None else "", timeout=120)
        out = p.stdout + p.stderr
        # safety net: a test must never run against the real repository
        assert f"Repo: {os.path.realpath(target)}" in out.replace("\\", "/") or f"Repo: {target}" in out, ("syncer ran on the wrong repo", out[:300])
        return p.returncode, out

    def origin_head(self):
        return sh(self.origin, "rev-parse", "work")

    def backups(self):
        b = os.path.join(self.laptop, ".sync_backup")
        found = {}
        if os.path.isdir(b):
            for d, _, fs in os.walk(b):
                for f in fs:
                    full = os.path.join(d, f)
                    found[os.path.relpath(full, b).split(os.sep, 1)[1].replace(os.sep, "/")] = open(full, encoding="utf-8").read()
        return found

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def world(fn):
    def wrapper():
        w = World()
        try:
            fn(w)
        finally:
            w.close()
    wrapper.__name__ = fn.__name__
    return wrapper


def ok(rc, out):
    assert rc == 0, (rc, out)


@test
@world
def pull_fast_forwards_and_reports(w):
    write(w.cloud, "a.txt", "changed\n")
    write(w.cloud, "new.txt", "new\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "a.txt") == "changed\n" and exists(w.laptop, "new.txt"), out
    rc, out = w.run("pull")
    ok(rc, out)
    assert "Already up to date" in out


@test
@world
def pull_removes_files_the_cloud_deleted(w):
    os.remove(os.path.join(w.cloud, "keep.txt"))
    shutil.rmtree(os.path.join(w.cloud, "sub"))
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert not exists(w.laptop, "keep.txt") and not exists(w.laptop, "sub/dir/x.py"), out


@test
@world
def pull_cloud_deleted_file_you_modified_is_backed_up(w):
    write(w.laptop, "sub/dir/x.py", "x = 'my local edit'\n")
    write(w.laptop, "unrelated.txt", "mine\n")           # untracked work must survive
    shutil.rmtree(os.path.join(w.cloud, "sub"))
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert not exists(w.laptop, "sub/dir/x.py"), out
    assert w.backups().get("sub/dir/x.py") == "x = 'my local edit'\n", (w.backups(), out)
    assert read(w.laptop, "unrelated.txt") == "mine\n"
    assert sh(w.laptop, "status", "--porcelain").count("U") == 0


@test
@world
def pull_cloud_adds_file_that_exists_untracked_locally(w):
    write(w.laptop, "new.txt", "local different\n")
    write(w.laptop, "same.txt", "identical\n")
    write(w.cloud, "new.txt", "cloud version\n")
    write(w.cloud, "same.txt", "identical\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "new.txt") == "cloud version\n" and read(w.laptop, "same.txt") == "identical\n", out
    b = w.backups()
    assert b.get("new.txt") == "local different\n" and "same.txt" not in b, b


@test
@world
def pull_cloud_adds_file_that_exists_locally_but_ignored(w):
    write(w.laptop, "cache.tmp", "local ignored\n")
    write(w.cloud, "cache.tmp", "cloud forced\n")
    sh(w.cloud, "add", "-f", "cache.tmp")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "cache.tmp") == "cloud forced\n" and w.backups().get("cache.tmp") == "local ignored\n", out


@test
@world
def pull_keeps_local_copy_of_files_cloud_stopped_tracking(w):
    write(w.laptop, "runtime.log", "log v1\nlocal appended line\n")
    sh(w.cloud, "rm", "-q", "--cached", "runtime.log")
    write(w.cloud, ".gitignore", "*.tmp\n*.log\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "runtime.log") == "log v1\nlocal appended line\n", out
    assert "runtime.log" not in sh(w.laptop, "ls-files")
    assert sh(w.laptop, "status", "--porcelain") == "", sh(w.laptop, "status", "--porcelain")


@test
@world
def pull_keeps_unmodified_ignored_file_too(w):
    sh(w.cloud, "rm", "-q", "runtime.log")
    write(w.cloud, ".gitignore", "*.tmp\n*.log\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "runtime.log") == "log v1\n", out


@test
@world
def pull_reapplies_non_overlapping_local_edits(w):
    write(w.laptop, "keep.txt", "keep + my edit\n")
    write(w.cloud, "a.txt", "cloud change\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "keep.txt") == "keep + my edit\n" and read(w.laptop, "a.txt") == "cloud change\n"
    assert sh(w.laptop, "stash", "list") == ""


@test
@world
def pull_conflicting_local_edit_cloud_wins_and_local_is_backed_up(w):
    write(w.laptop, "a.txt", "line1\nLOCAL\nline3\nline4\nline5\n")
    write(w.cloud, "a.txt", "line1\nCLOUD\nline3\nline4\nline5\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "a.txt") == "line1\nCLOUD\nline3\nline4\nline5\n", out
    assert "LOCAL" in w.backups().get("a.txt", ""), (w.backups(), out)
    assert "<<<<" not in read(w.laptop, "a.txt")
    assert sh(w.laptop, "diff", "--name-only", "--diff-filter=U") == ""


@test
@world
def pull_diverged_conflicting_commit_aborts_cleanly(w):
    write(w.laptop, "a.txt", "line1\nLOCAL\nline3\nline4\nline5\n")
    commit(w.laptop, "local commit")
    local_head = sh(w.laptop, "rev-parse", "HEAD")
    write(w.laptop, "keep.txt", "dirty edit\n")
    write(w.cloud, "a.txt", "line1\nCLOUD\nline3\nline4\nline5\n")
    w.cloud_push()
    rc, out = w.run("pull")
    assert rc == 3 and "a.txt" in out, (rc, out)
    assert sh(w.laptop, "rev-parse", "HEAD") == local_head
    assert read(w.laptop, "keep.txt") == "dirty edit\n"
    assert not os.path.exists(os.path.join(w.laptop, ".git", "rebase-merge"))
    assert sh(w.laptop, "stash", "list") == ""
    rc, out = w.run("pull", "--cloud-wins")           # -X ours on rebase = prefer the cloud side
    ok(rc, out)
    assert read(w.laptop, "a.txt") == "line1\nCLOUD\nline3\nline4\nline5\n", out


@test
@world
def pull_diverged_without_conflict_rebases(w):
    write(w.laptop, "keep.txt", "laptop commit\n")
    commit(w.laptop, "local")
    write(w.cloud, "a.txt", "cloud\n")
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "a.txt") == "cloud\n" and read(w.laptop, "keep.txt") == "laptop commit\n"
    assert sh(w.laptop, "rev-list", "--count", "origin/work..HEAD") == "1"


@test
@world
def pull_collision_plus_other_dirty_edits_in_one_go(w):
    write(w.laptop, "keep.txt", "my tracked edit\n")
    write(w.laptop, "brand.txt", "my untracked version\n")
    write(w.laptop, "mine/only.txt", "never in cloud\n")
    write(w.cloud, "brand.txt", "cloud brand\n")
    os.remove(os.path.join(w.cloud, "a.txt"))
    w.cloud_push()
    rc, out = w.run("pull")
    ok(rc, out)
    assert read(w.laptop, "keep.txt") == "my tracked edit\n" and read(w.laptop, "mine/only.txt") == "never in cloud\n", out
    assert read(w.laptop, "brand.txt") == "cloud brand\n" and not exists(w.laptop, "a.txt")
    assert w.backups().get("brand.txt") == "my untracked version\n" and sh(w.laptop, "stash", "list") == ""


@test
@world
def pull_merge_strategy_creates_merge_commit(w):
    write(w.laptop, "keep.txt", "laptop commit\n")
    commit(w.laptop, "local")
    write(w.cloud, "a.txt", "cloud\n")
    w.cloud_push()
    rc, out = w.run("pull", "--merge")
    ok(rc, out)
    assert len(sh(w.laptop, "log", "-1", "--format=%P").split()) == 2, out


@test
@world
def pull_removes_stale_index_lock(w):
    write(w.cloud, "a.txt", "cloud\n")
    w.cloud_push()
    lock = os.path.join(w.laptop, ".git", "index.lock")
    open(lock, "w").close()
    old = time.time() - 3600
    os.utime(lock, (old, old))
    rc, out = w.run("pull")
    ok(rc, out)
    assert "stale index.lock" in out and not os.path.exists(lock) and read(w.laptop, "a.txt") == "cloud\n", out


@test
@world
def fresh_index_lock_is_not_removed(w):
    lock = os.path.join(w.laptop, ".git", "index.lock")
    open(lock, "w").close()
    rc, out = w.run("pull")
    assert rc == 2 and os.path.exists(lock), (rc, out)


@test
@world
def pull_dry_run_changes_nothing(w):
    write(w.cloud, "a.txt", "cloud\n")
    w.cloud_push()
    before = sh(w.laptop, "rev-parse", "HEAD")
    rc, out = w.run("pull", "--dry-run")
    ok(rc, out)
    assert sh(w.laptop, "rev-parse", "HEAD") == before and "dry-run" in out


@test
@world
def push_uploads_local_changes(w):
    write(w.laptop, "a.txt", "from laptop\n")
    write(w.laptop, "added.txt", "added\n")
    before = w.origin_head()
    rc, out = w.run("push", "--yes", "-m", "laptop work")
    ok(rc, out)
    assert w.origin_head() != before and sh(w.origin, "log", "-1", "--format=%s", "work") == "laptop work", out
    rc, out = w.run("push", "--yes")
    ok(rc, out)
    assert "Nothing to upload" in out


@test
@world
def push_is_rejected_when_cloud_is_newer(w):
    write(w.cloud, "a.txt", "cloud edit\n")
    w.cloud_push()
    cloud_tip = w.origin_head()
    write(w.laptop, "a.txt", "laptop edit\n")
    rc, out = w.run("push", "--yes")                 # --yes must NOT approve pulling newer cloud changes
    assert rc == 2 and "NEWER" in out and "a.txt" in out, (rc, out)
    assert w.origin_head() == cloud_tip
    assert read(w.laptop, "a.txt") == "laptop edit\n"     # nothing committed/changed locally either
    assert sh(w.laptop, "log", "--oneline", "-1", "--format=%s") == "init"


@test
@world
def push_pull_first_merges_then_uploads(w):
    write(w.cloud, "a.txt", "cloud edit\n")
    w.cloud_push()
    write(w.laptop, "keep.txt", "laptop edit\n")
    rc, out = w.run("push", "--yes", "--pull-first", "-m", "both")
    ok(rc, out)
    sh(w.cloud, "pull", "-q", "origin", "work")
    assert read(w.cloud, "a.txt") == "cloud edit\n" and read(w.cloud, "keep.txt") == "laptop edit\n", out


@test
@world
def push_asks_before_deleting_and_refuses_without_confirmation(w):
    os.remove(os.path.join(w.laptop, "keep.txt"))
    before = w.origin_head()
    rc, out = w.run("push", stdin="")                # no terminal, no --yes -> cancelled
    assert rc == 2 and "DELETED" in out and w.origin_head() == before, (rc, out)
    assert sh(w.laptop, "log", "-1", "--format=%s") == "init"
    rc, out = w.run("push", "--yes", "-m", "drop keep")
    ok(rc, out)
    assert "keep.txt" not in sh(w.origin, "ls-tree", "-r", "--name-only", "work")


@test
@world
def push_mass_deletion_needs_explicit_flag(w):
    for i in range(6):
        write(w.cloud, f"bulk/f{i}.txt", "x\n")
    w.cloud_push()
    w.run("pull")
    shutil.rmtree(os.path.join(w.laptop, "bulk"))
    before = w.origin_head()
    rc, out = w.run("push", "--yes", "--max-deletions", "3")
    assert rc == 2 and "--allow-mass-delete" in out and w.origin_head() == before, (rc, out)
    rc, out = w.run("push", "--yes", "--max-deletions", "3", "--allow-mass-delete")
    ok(rc, out)


@test
@world
def push_to_main_is_refused(w):
    sh(w.laptop, "checkout", "-q", "-b", "main")
    write(w.laptop, "a.txt", "x\n")
    rc, out = w.run("push", "--yes")
    assert rc == 2 and "main" in out, (rc, out)


@test
@world
def push_blocks_secret_files_and_keys(w):
    write(w.laptop, ".env", "OPENROUTER_API_KEY=abc\n")
    before = w.origin_head()
    rc, out = w.run("push", "--yes")
    assert rc == 2 and ".env" in out and w.origin_head() == before, (rc, out)
    assert sh(w.laptop, "diff", "--cached", "--name-only") == "", "files must be unstaged again"
    os.remove(os.path.join(w.laptop, ".env"))
    write(w.laptop, "mail.py", "SMTP_" + "PASSWORD = '" + "abcd1234efgh5678" + "'\n")
    rc, out = w.run("push", "--yes")
    assert rc == 2 and "mail password" in out and "abcd1234" not in out, (rc, out)
    os.remove(os.path.join(w.laptop, "mail.py"))
    write(w.laptop, ".env.example", "OPENROUTER_API_KEY=your_key_here\n")
    rc, out = w.run("push", "--yes")
    ok(rc, out)                                       # .env.example is allowed


@test
@world
def push_dry_run_changes_nothing(w):
    write(w.laptop, "a.txt", "x\n")
    before = w.origin_head()
    rc, out = w.run("push", "--dry-run")
    ok(rc, out)
    assert w.origin_head() == before and sh(w.laptop, "log", "-1", "--format=%s") == "init"


@test
@world
def running_watcher_blocks_sync(w):
    write(w.laptop, "ingest.lock", '{"pid": %d, "start": 0}' % os.getpid())
    rc, out = w.run("pull")
    assert rc == 2 and "ingest_watcher" in out, (rc, out)
    rc, out = w.run("pull", "--ignore-watcher")
    ok(rc, out)


@test
@world
def refuses_while_a_merge_is_in_progress_and_detached_head(w):
    open(os.path.join(w.laptop, ".git", "MERGE_HEAD"), "w").write(sh(w.laptop, "rev-parse", "HEAD") + "\n")
    rc, out = w.run("pull")
    assert rc == 2 and "merge" in out, (rc, out)
    os.remove(os.path.join(w.laptop, ".git", "MERGE_HEAD"))
    sh(w.laptop, "checkout", "-q", "--detach")
    rc, out = w.run("pull")
    assert rc == 2 and "detached" in out, (rc, out)


@test
@world
def status_and_sync_commands(w):
    write(w.cloud, "a.txt", "cloud\n")
    w.cloud_push()
    write(w.laptop, "keep.txt", "laptop\n")
    rc, out = w.run("status")
    ok(rc, out)
    assert "1 to download" in out and "1 uncommitted" in out, out
    rc, out = w.run("sync", "--yes", "-m", "via sync")
    ok(rc, out)
    assert sh(w.origin, "log", "-1", "--format=%s", "work") == "via sync" and read(w.laptop, "a.txt") == "cloud\n", out


def main():
    only = sys.argv[sys.argv.index("-k") + 1] if "-k" in sys.argv else None
    failed = 0
    run = [t for t in TESTS if not only or only in t.__name__]
    for t in run:
        try:
            t()
            print("ok  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            failed += 1
            print("FAIL", t.__name__, "->", repr(e)[:900])
    print(f"{len(run)} tests, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
