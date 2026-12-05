"""Redacted inventory and secret audit. Never prints matched credential values."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "roadmap_reports"
EXCLUDED = {".git", ".venv", ".venv-roadmap", "node_modules", "__pycache__", ".pytest_cache", ".ipynb_checkpoints"}


def audit():
    REPORTS.mkdir(exist_ok=True)
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
              for name in tracked if name and (ROOT/name).is_file()}
    baseline = REPORTS / "original_tracked_hashes.json"
    if not baseline.exists():
        baseline.write_text(json.dumps(hashes, indent=2), encoding="utf-8")
    paths = []
    # os.walk prunes heavy dependencies while retaining the complete source tree.
    import os
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED)
        for name in sorted(files):
            path = Path(folder)/name
            paths.append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size})
    (REPORTS / "workspace_inventory.json").write_text(json.dumps(paths, indent=2), encoding="utf-8")
    findings = []
    credential = re.compile(r"(?im)(?:api[_-]?key|token|secret|password)\s*[=:]\s*['\"]?([A-Za-z0-9_\-]{20,})")
    for entry in paths:
        path = ROOT/entry["path"]
        if path.suffix not in {".py", ".json", ".jsonl", ".env", ".toml", ".md", ".ipynb", ".js"}:
            continue
        if entry["bytes"] > 3_000_000 or "roadmap_reports" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            continue
        hits = len(credential.findall(text))
        if hits:
            findings.append({"path": entry["path"], "possible_secret_assignments": hits,
                             "tracked": entry["path"] in hashes,
                             "classification": "Intentional fake negative-test credential" if entry["path"] == "D77/day77_tests.py" else "Review privately"})
    report = {"scope": "Current source files excluding environments, Git history, binaries and >3 MB files",
              "method": "Heuristic credential assignment scan; not a guarantee of absence",
              "findings": findings,
              "tracked_environment_files": [p for p in tracked if p.endswith(".env")],
              "action": "Do not copy keys into output. Rotate exposed credentials; manually review tracked .env files and history."}
    (REPORTS / "secret_audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    audit()
