"""Apply the reviewed per-day Git plan, pushing each commit before the next.

Default: read-only preview. --apply writes Git metadata and pushes to the
explicit remote/branch recorded in the plan. No force-push, reset or deletion.
Run only when the repository owner has authorized publication.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "roadmap_reports/git_commit_plan.json"


def git(*args):
    import os
    environment = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never")
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                            encoding="utf-8", errors="replace", env=environment, timeout=180)
    if result.returncode:
        raise RuntimeError(f"git {args[0]} failed: {(result.stderr or result.stdout).strip()}")
    return result.stdout.strip()


def names(*args):
    return set(x for x in git(*args, "-z").split("\0") if x)


def remote_head(plan):
    response = git("ls-remote", "--heads", plan["remote"], plan["branch"])
    rows = [line.split() for line in response.splitlines() if line.strip()]
    expected_ref = "refs/heads/" + plan["branch"]
    matches = [row[0] for row in rows if len(row) == 2 and row[1] == expected_ref]
    if len(matches) != 1:
        raise RuntimeError("Expected exactly one matching remote branch.")
    return matches[0]


def check_file(plan, name):
    path = (ROOT / name).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise RuntimeError(f"Missing or unsafe planned path: {name}")
    expected = plan["sha256"].get(name)
    if expected and hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError(f"File changed since review: {name}")


def main(apply=False):
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    steps = plan["commits"]
    all_files = [name for step in steps for name in step["files"]]
    if len(all_files) != len(set(all_files)):
        raise RuntimeError("A file appears in multiple commits.")
    if git("branch", "--show-current") != plan["branch"]:
        raise RuntimeError("The checked-out branch differs from the reviewed plan.")
    if git("remote", "get-url", plan["remote"]) != plan["remote_url"]:
        raise RuntimeError("The remote URL differs from the reviewed plan.")
    if git("rev-parse", "HEAD") != plan["starting_commit"]:
        raise RuntimeError("HEAD changed since the plan was prepared; review remaining work before resuming.")
    staged = names("diff", "--cached", "--name-only")
    if staged:
        # Resume only our own failed pre-commit validation, never arbitrary staged work.
        old_journal = Path(git("rev-parse", "--absolute-git-dir")) / "roadmap_daily_publish.json"
        previous = json.loads(old_journal.read_text(encoding="utf-8")) if old_journal.exists() else {}
        if (staged != set(steps[0]["files"]) or previous.get("commits") != []
                or previous.get("starting_commit") != plan["starting_commit"]):
            raise RuntimeError("The index contains staged work not owned by this interrupted publication attempt.")
    pending = staged | names("diff", "--name-only") | names("ls-files", "--others", "--exclude-standard")
    if pending != set(all_files):
        raise RuntimeError(f"Pending files differ from plan. Extra: {sorted(pending-set(all_files))}; missing: {sorted(set(all_files)-pending)}")
    for name in all_files:
        check_file(plan, name)
    git("diff", "--check")
    print(f"Reviewed {len(steps)} commits and {len(all_files)} files for {plan['remote']}/{plan['branch']}.", flush=True)
    for i, step in enumerate(steps, 1):
        print(f"{i:02}. {step['message']} ({len(step['files'])} files)", flush=True)
    if not apply:
        print("Preview only. No Git metadata or remote state changed.", flush=True)
        return
    if remote_head(plan) != plan["starting_commit"]:
        raise RuntimeError("The remote moved since review. No commit or push was attempted.")
    git_directory = Path(git("rev-parse", "--absolute-git-dir"))
    journal_path = git_directory / "roadmap_daily_publish.json"
    journal = {"started_utc": datetime.now(timezone.utc).isoformat(), "remote_url": plan["remote_url"],
               "branch": plan["branch"], "starting_commit": plan["starting_commit"], "commits": []}

    def save_journal():
        journal_path.write_text(json.dumps(journal, indent=2), encoding="utf-8")

    save_journal()
    try:
        for number, step in enumerate(steps, 1):
            previous_head = git("rev-parse", "HEAD")
            if remote_head(plan) != previous_head:
                raise RuntimeError("The remote changed unexpectedly; stopping without rewriting history.")
            for name in step["files"]:
                check_file(plan, name)
            git("add", "--", *step["files"])
            if names("diff", "--cached", "--name-only") != set(step["files"]):
                raise RuntimeError("Staged paths do not match the current day's reviewed file list.")
            git("diff", "--cached", "--check")
            git("commit", "-m", step["message"])
            commit_hash = git("rev-parse", "HEAD")
            record = {"step": number, "day": step.get("day"), "message": step["message"],
                      "commit": commit_hash, "files": step["files"], "pushed": False}
            journal["commits"].append(record)
            save_journal()
            print(f"COMMITTED {number}/{len(steps)} {commit_hash[:8]} {step['message']}", flush=True)
            git("push", plan["remote"], f"HEAD:refs/heads/{plan['branch']}")
            if remote_head(plan) != commit_hash:
                raise RuntimeError("Remote verification did not match the pushed commit; stopping.")
            record.update(pushed=True, verified_utc=datetime.now(timezone.utc).isoformat())
            save_journal()
            print(f"PUSHED AND VERIFIED {number}/{len(steps)} {commit_hash[:8]}", flush=True)
        journal["completed_utc"] = datetime.now(timezone.utc).isoformat()
        journal["final_head"] = git("rev-parse", "HEAD")
        journal["working_tree_clean"] = not bool(git("status", "--porcelain"))
        save_journal()
        print(json.dumps({"commits_pushed": len(steps), "daily_commits": sum(step.get("day") is not None for step in steps),
                          "final_head": journal["final_head"], "working_tree_clean": journal["working_tree_clean"],
                          "journal": str(journal_path)}, indent=2), flush=True)
    except Exception as exc:
        journal["error"] = str(exc)
        save_journal()
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Commit and push the reviewed plan; requires owner authorization")
    main(parser.parse_args().apply)
