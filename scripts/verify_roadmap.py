"""Run local roadmap checks and write honest, machine-readable evidence.

Usage: python scripts/verify_roadmap.py
Never installs packages, calls live APIs, commits, publishes or deploys.
"""
import ast
from datetime import datetime, timezone
import importlib.metadata as metadata
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "roadmap_reports"
sys.path.insert(0, str(ROOT))
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")


def present(name):
    return importlib.util.find_spec(name) is not None


def command(args, log_name, timeout=300):
    start = time.monotonic()
    try:
        result = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True,
                                text=True, encoding="utf-8", errors="replace", timeout=timeout)
        output = result.stdout + result.stderr
        status = "passed" if result.returncode == 0 else "failed"
        returncode = result.returncode
    except subprocess.TimeoutExpired:
        output, status, returncode = "Command exceeded timeout.", "failed", None
    (REPORTS/log_name).write_text(output, encoding="utf-8")
    return {"status": status, "returncode": returncode, "seconds": round(time.monotonic()-start, 2),
            "log": f"roadmap_reports/{log_name}"}


def execute_jupyter(path):
    import nbformat
    from nbclient import NotebookClient
    from jupyter_client import KernelManager
    notebook = nbformat.read(path, as_version=4)
    km = KernelManager(kernel_name="python3")
    km.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
    client = NotebookClient(notebook, km=km, timeout=240, resources={"metadata": {"path": str(path.parent)}})
    try:
        client.execute()
        status, error = "passed", None
    except Exception as exc:
        status, error = "failed", f"{type(exc).__name__}: {exc}"
    notebook.metadata["roadmap_execution"] = {"method": "nbclient Jupyter kernel", "python": sys.version.split()[0],
                                               "success": status == "passed"}
    nbformat.write(notebook, path)
    return {"status": status, "error": error, "method": "nbclient Jupyter kernel"}


def main():
    REPORTS.mkdir(exist_ok=True)
    result = {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "python": sys.version,
              "executable": sys.executable, "installation_performed": False, "notebooks": [], "checks": {}}
    required = ["numpy", "pandas", "matplotlib", "scikit-learn", "xgboost", "shap", "streamlit",
                "requests", "rasterio", "joblib", "pytest", "nbformat", "nbclient", "ipykernel", "jupyterlab",
                "python-pptx", "reportlab", "pypdf"]
    installed = {dist.metadata["Name"].lower(): dist.version for dist in metadata.distributions()}
    result["dependencies"] = {name: installed.get(name, "MISSING") for name in required}
    result["missing_dependencies"] = [name for name in required if name not in installed]
    (REPORTS/"environment-lock.txt").write_text(
        "# Observed verification environment, not a claim that all requested packages are installed.\n" +
        "\n".join(f"{name}=={version}" for name, version in sorted(installed.items())) + "\n", encoding="utf-8")
    sources = [*ROOT.glob("roadmap_utils/*.py"), *ROOT.glob("scripts/*.py"), *ROOT.glob("D7*/*.py"),
               *ROOT.glob("D76/capstone/*.py"), *ROOT.glob("D76/capstone/modules/*.py")]
    errors = []
    for path in sources:
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    result["checks"]["syntax"] = {"status": "failed" if errors else "passed", "files": len(sources), "errors": errors}
    use_jupyter = all(present(name) for name in ["nbformat", "nbclient", "ipykernel"])
    for path in sorted(ROOT.glob("D*/day*.ipynb")):
        day = int(path.parent.name[1:])
        if day < 61:
            continue
        need = {67: "xgboost", 68: "shap", 70: "rasterio"}.get(day)
        item = {"path": path.relative_to(ROOT).as_posix()}
        if need and not present(need):
            item.update(status="skipped", reason=f"Missing dependency: {need}")
        else:
            print(f"Executing {item['path']} ({'Jupyter' if use_jupyter else 'plain Python fallback'})", flush=True)
            if use_jupyter:
                item.update(execute_jupyter(path))
            else:
                item.update(command(["scripts/execute_plain_notebook.py", str(path)], f"day{day}_execution.txt"))
                item["method"] = "Sequential plain Python; not Jupyter kernel verification"
        result["notebooks"].append(item)
    result["checks"]["pytest"] = command(["-m", "pytest", "D77/day77_tests.py", "-q", "--junitxml=roadmap_reports/pytest.xml"], "pytest_output.txt")
    result["checks"]["dry_run"] = command(["D77/day77_tests.py", "--dry-run"], "dry_run_output.txt")
    result["checks"]["model_training"] = command(["D71/train_model.py"], "model_training.txt")
    if present("streamlit"):
        result["checks"]["streamlit"] = command(["scripts/check_apps.py"], "streamlit_output.txt")
    else:
        result["checks"]["streamlit"] = {"status": "skipped", "reason": "streamlit not installed; UI/runtime unverified"}
    result["checks"]["live_nasa"] = {"status": "not_run", "reason": "Offline and mocked responses used; no key or live request required"}
    result["checks"]["browser"] = {"status": "not_run", "reason": "No browser screenshot or native Office viewer check performed"}
    result["checks"]["deployment"] = {"status": "not_run", "reason": "User explicitly requested no publishing or deployment"}
    # Write before document generation so measured results can be quoted accurately.
    (REPORTS/"verification.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    if (ROOT/"scripts/build_documents.py").exists():
        result["checks"]["documents"] = command(["scripts/build_documents.py"], "documents_output.txt")
    result["checks"]["audit"] = command(["scripts/audit_workspace.py"], "audit_output.txt")
    import hashlib
    baseline = json.loads((REPORTS/"original_tracked_hashes.json").read_text(encoding="utf-8"))
    changed = [name for name, digest in baseline.items()
               if not (ROOT/name).is_file() or hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest]
    unexpected = [name for name in changed if name != "README.md"]
    result["checks"]["preserved_originals"] = {"status": "failed" if unexpected else "passed",
        "original_files_hashed": len(baseline), "changed_original_files": changed, "unexpected_changes": unexpected}
    diff = subprocess.run(["git", "diff", "--check"], cwd=ROOT, capture_output=True, text=True)
    result["checks"]["git_diff_check"] = {"status": "passed" if diff.returncode == 0 else "failed", "output": diff.stdout+diff.stderr}
    (REPORTS/"verification.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    if (ROOT/"scripts/completion_report.py").exists():
        subprocess.run([sys.executable, "scripts/completion_report.py"], cwd=ROOT, check=True)
    print(json.dumps({"notebooks": {s: sum(n["status"] == s for n in result["notebooks"]) for s in ["passed", "failed", "skipped"]},
                      "checks": {name: item["status"] for name, item in result["checks"].items()},
                      "missing_dependencies": result["missing_dependencies"]}, indent=2))
    failures = any(item["status"] == "failed" for item in result["notebooks"]) or any(
        item["status"] == "failed" for item in result["checks"].values())
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
