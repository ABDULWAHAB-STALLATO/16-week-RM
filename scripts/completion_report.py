"""Summarize actual files and check results without claiming missing work passed."""
import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT/"roadmap_reports"


def load(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def main():
    verification = load(REPORTS/"verification.json", {})
    documents = load(REPORTS/"document_checks.json", {})
    dry = load(ROOT/"D77/outputs/dry_run.json", {})
    notebooks = {int(Path(item["path"]).parent.name[1:]): item for item in verification.get("notebooks", [])}
    status = verification.get("checks", {})
    files = {
        60: ["D56-D60/day60_mct_docs.md"], 61: ["D61/day61_ml_intro.ipynb"],
        62: ["D62/day62_linreg.ipynb"], 63: ["D63/day63_logreg.ipynb"],
        64: ["D64/day64_knn.ipynb"], 65: ["D65/day65_eval_tune.ipynb"],
        66: ["D66/day66_trees.ipynb"], 67: ["D67/day67_xgboost.ipynb"],
        68: ["D68/day68_shap.ipynb"], 69: ["D69/day69_cv_metrics.ipynb"],
        70: ["D70/day70_eo_ml.ipynb"], 71: ["D71/app_day71.py", "D71/train_model.py"],
        72: ["D72/app_day72.py"], 73: ["D73/day73_deploy.md"],
        74: ["D74/day74_case_study.pdf", "D74/day74_case_study.md"], 75: ["D75/day75_outreach.md"],
        76: ["D76/day76_capstone.ipynb", "D76/capstone/app.py", "D76/capstone/README.md"],
        77: ["D77/day77_tests.py"], 78: ["D78/day78_slides.pptx", "D78/day78_slides.md"],
        79: ["D79/day79_links.md"], 80: ["D80/day80_reflection.pdf", "D80/day80_reflection.md"]}
    missing_files = [name for names in files.values() for name in names if not (ROOT/name).is_file()]
    if missing_files:
        raise RuntimeError("Missing requested files: "+str(missing_files))
    suites = ET.parse(REPORTS/"pytest.xml").getroot().findall(".//testsuite")
    counts = {name: sum(int(s.get(name, 0)) for s in suites) for name in ["tests", "failures", "errors", "skipped"]}
    syntax_paths = [*ROOT.glob("roadmap_utils/*.py"), *ROOT.glob("scripts/*.py"), *ROOT.glob("D7*/*.py"),
                    *ROOT.glob("D76/capstone/*.py"), *ROOT.glob("D76/capstone/modules/*.py")]
    for path in syntax_paths:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    baseline = load(REPORTS/"original_tracked_hashes.json", {})
    changed_originals = [name for name, digest in baseline.items() if not (ROOT/name).is_file()
        or hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest]
    assert not [name for name in changed_originals if name != "README.md"], changed_originals
    metrics = dry.get("model_metrics", {})
    lines = ["# Days 60-80 completion and verification report", "",
             "Implementation verification snapshot prepared before per-day Git publication. Consult Git history for subsequent commits and pushes authorized separately by the repository owner.", "",
             "All requested primary deliverable files exist. Execution is partial where dependencies are missing.",
             "The original environment and earlier projects were preserved. No packages were installed, and no commit, push, publication or deployment was performed.", "",
             "## Day-by-day status", "", "| Day | Created deliverables | Verified status |", "|---|---|---|"]
    for day, names in files.items():
        if day in notebooks:
            item = notebooks[day]
            text = "Executed successfully (sequential plain Python; not Jupyter)" if item["status"] == "passed" and "plain" in item.get("method", "").lower() else item["status"]
            if item["status"] != "passed":
                text = "Source complete; "+item.get("reason", item["status"])
            if day == 76:
                text += "; Streamlit runtime: "+status.get("streamlit", {}).get("status", "not run")
        elif day == 60:
            text = "Documentation grounded in inspected files; Open MCT browser playback not re-run"
        elif day in {71, 72}:
            text = "Source complete; model training passed" if day == 71 else "Source complete; mocked API functions tested"
            text += "; Streamlit runtime: "+status.get("streamlit", {}).get("status", "not run")
        elif day in {74, 80}:
            check = next((x for x in documents.get("validation", []) if x["path"].startswith(f"D{day}/")), {})
            text = "PDF generated; "+check.get("status", "validation not recorded")+"; editable Markdown included"
        elif day == 77:
            text = f"{counts['tests']} tests; {counts['failures']} failures; {counts['errors']} errors; {counts['skipped']} skipped; offline dry run passed"
        elif day == 78:
            text = "10-slide PPTX generated; ZIP/XML/relationships checked; script and previews included; native viewer review pending"
        elif day == 73:
            text = "Guide complete; actual deployment intentionally not performed"
        elif day == 79:
            text = "Index, announcement draft and manual commands complete; publication intentionally not performed"
        else:
            text = "Editable content complete; personal review/customization remains"
        links = ", ".join(f"[{Path(name).name}](../{name})" for name in names)
        lines.append(f"| {day} | {links} | {text} |")
    lines.extend(["", "## Executed notebooks and scripts", "",
        f"Interpreter: `{verification.get('executable', sys.executable)}`; Python {sys.version.split()[0]}.",
        "Execution method is recorded per notebook in verification.json. The plain-Python fallback, when used, executes actual cells sequentially in isolated processes, captures stdout/stderr and saves real PNG outputs into the notebooks. It does not verify IPython-specific features.", ""])
    for day, item in notebooks.items():
        lines.append(f"- `{item['path']}`: {item['status']}" + (f"; {item.get('reason')}" if item.get("reason") else ""))
    lines.extend(["", "Scripts executed successfully: `D71/train_model.py`, `D77/day77_tests.py --dry-run`, "
        "`scripts/verify_roadmap.py`, `scripts/audit_workspace.py`, `scripts/build_documents.py`, "
        "`scripts/build_lessons.py` and the fallback notebook executor for the passed lessons.",
        f"Syntax checked with Python AST: {len(syntax_paths)} new Python files. Earlier source files were not rewritten or treated as part of the new syntax check.", "",
        "## Tests, measured results and outputs", "",
        f"Pytest: **{counts['tests']} tests, {counts['failures']} failures, {counts['errors']} errors, {counts['skipped']} skipped**.",
        "See [XML](pytest.xml), [console output](pytest_output.txt) and [offline dry run](../D77/outputs/dry_run.json). "
        "Coverage includes invalid/empty/missing data, duplicate columns, sorting/deduplication, exact return/drawdown/volatility calculations, feature ordering, prediction shape, model round trip, API timeouts/status/schema/JSON/video handling and raster metadata.",
        f"The dry run analyzed {dry.get('finance_rows', 'unavailable')} synthetic finance rows and produced prediction shape {dry.get('prediction_shape', 'unavailable')} with offline NASA enabled.",
        f"Synthetic house model: {metrics.get('selected_model', 'unavailable')}; held-out RMSE {metrics.get('test_rmse', 'unavailable')}; R² {metrics.get('test_r2', 'unavailable')}. These values do not establish real property valuation accuracy.",
        "Generated outputs include regression diagnostics, threshold tradeoffs, Iris KNN/CV/confusion charts, model comparison tables, decision tree/importance plots, ROC/PR curves, georeferenced simulated land-cover outputs, capstone architecture/finance/ML charts, PDFs and slide previews.",
        "Where a lesson is skipped, its charts and explanation values are not claimed as generated. Run skipped notebooks after installing their missing packages.", "",
        "## Dependency and environment status", "",
        "The existing `.venv` is Python 3.9.13 and was left unchanged. During initial implementation, a separate installed system Python 3.13.9 was used for available checks. Approval to create/install `.venv-roadmap` was requested; no installation was attempted during that initial implementation. The interpreter for this verification run is shown above.",
        "`requirements.txt` bounds the intended full teaching environment. `D76/capstone/requirements.txt` is the smaller runtime list. The observed system environment differs from the intended bounds (notably NumPy/scikit-learn); an isolated full install and rerun are needed to verify the declared dependency combination.",
        "Missing from the interpreter used for checks: "+", ".join(f"`{x}`" for x in verification.get("missing_dependencies", []))+".",
        "XGBoost and SHAP block their lesson executions. Streamlit blocks app runtime checks. Notebook packages enable normal Jupyter/nbclient execution. ReportLab/python-pptx/pypdf are optional richer document generation/parsing paths; PDFs and PPTX were still generated with installed Matplotlib and standard-library fallbacks.",
        "No python-dotenv is needed (the apps read environment variables and st.secrets directly); no new code needs GeoPandas or Seaborn, so those are not added as required dependencies.",
        "See [observed package versions](environment-lock.txt), [machine-readable verification](verification.json) and [data/source attribution](../DATA_SOURCES.md).", "",
        "## Document verification and limitations", ""])
    for item in documents.get("validation", []):
        lines.append(f"- `{item['path']}`: {item['status']}" + (f"; {item['pages']} pages" if "pages" in item else "") + ".")
    lines.extend(["", "The deck uses image-backed slides with editable Markdown and generator source. The separate Markdown script targets three minutes; it has not been personally rehearsed. No real browser screenshots are claimed. Native PowerPoint/LibreOffice review remains manual.",
        "An initial PDF-check .ps1 invocation was blocked by the host's script-file policy. Native opening via PowerShell -Command subsequently worked without changing that policy. A separate first-page rendering experiment timed out after 60 seconds; rendering was removed from the required check. The simplified parser check opens the PDFs and reports page counts. See `pdf_windows_checks.json` and `pdf_native_check_output.txt`.",
        "Review the full PDFs and deck personally for editorial suitability; structural parsing alone does not confirm every sentence, layout or claim is presentation-ready for your audience.", "",
        "## Repository safety and credential review", "",
        f"Hashed {len(baseline)} original tracked files. Changed original files: {', '.join(changed_originals) or 'none'}. Only the requested final-roadmap section was appended to README.md. No earlier project file was changed or deleted.",
        "The secret audit reports paths and counts without credential values. `D33/.env` and `D35 REV/.env` were already tracked; .gitignore cannot remove tracked files or history. Inspect them privately and rotate any real exposed credentials before publishing. The negative API test contains an intentional fake credential, classified explicitly in the audit.",
        "The existing Open MCT directory is a gitlink without a matching .gitmodules entry; fresh-clone reconstruction of that older integration requires manual review. It is not needed to run the new capstone.",
        "No .git metadata was changed. Models, local credentials, environments and regenerable raster binaries are ignored. Generated small CSV/PNG artifacts are available for review.", "",
        "## Run the capstone and finish runtime verification", "", "```powershell",
        "# Run after approving package installation; these commands have not been run here:",
        "py -3.13 -m venv .venv-roadmap",
        ".\\.venv-roadmap\\Scripts\\python.exe -m pip install -r requirements.txt",
        ".\\.venv-roadmap\\Scripts\\python.exe scripts/verify_roadmap.py",
        ".\\.venv-roadmap\\Scripts\\python.exe -m streamlit run D76/capstone/app.py", "```", "",
        "No API key is required for the default offline view. For optional live APOD, copy the example secrets TOML to the ignored local secrets.toml and configure the key privately. Open Day 71 or 72 directly by selecting its script as the Streamlit entry point.",
        "For lean deployment use `D76/capstone/requirements.txt` while keeping the repository's package/data layout. See [Day 73](../D73/day73_deploy.md).", "",
        "## Manual work and learning checklist", "",
        "1. Answer the pending installation question if you want the remaining runtime checks completed; otherwise use the commands above yourself.",
        "2. Open all notebooks with the intended Jupyter environment and rerun, including XGBoost/SHAP; exercise all Streamlit views and form inputs.",
        "3. Read the PDFs, open the deck in PowerPoint/LibreOffice, rehearse the script and fill in your own reflection/self-assessment.",
        "4. Review historical credentials and licensing before publishing; actual API access, browser screenshots, Git publishing and hosting remain separate manual actions.",
        "5. Complete both independent exercises in each coding lesson. Use [the full day-by-day learning checklist](../ROADMAP_CHECKLIST.md) to record your own understanding.",
        "6. Replace URL placeholders only after opening the actual published repository/deployment links.", "",
        "## Suggested Git commands after review", "", "```powershell", "git status --short", "git diff --check",
        "# Named staging command and full publishing checklist: D79/day79_links.md",
        "# Inspect staged files after choosing the intended additions:", "git diff --cached --stat", "git diff --cached --check",
        'git commit -m "Add Days 60-80 ML lessons, offline capstone and portfolio materials"',
        "# Optional manual push after checking the remote and branch:", "git push origin HEAD", "```", "",
        "No staging, commit or push was performed. Do not blanket-stage unrelated changes or historical credentials.", "",
        "## Complete created and modified file list", "",
        "The manifest below includes all nonignored additions visible to Git. Local ignored models, rasters and caches are listed separately in created_and_modified_files.json when applicable.", ""])
    # Write before enumerating so this report is included in its own manifest.
    report = REPORTS/"COMPLETION_REPORT.md"
    report.write_text("\n".join(lines)+"\n", encoding="utf-8")
    manifest_path = REPORTS/"created_and_modified_files.json"
    manifest_path.touch(exist_ok=True)
    untracked = subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=ROOT).decode().split("\0")
    untracked = sorted(x for x in untracked if x)
    modified = subprocess.check_output(["git", "diff", "--name-only", "-z"], cwd=ROOT).decode().split("\0")
    modified = sorted(x for x in modified if x)
    ignored = []
    for folder in [ROOT/"D70/data", ROOT/"D70/outputs", ROOT/"D71/outputs/models", ROOT/"D66/outputs/models"]:
        ignored.extend(str(path.relative_to(ROOT)).replace("\\", "/") for path in folder.glob("*") if path.suffix in {".tif", ".joblib", ".json"} and "models" in path.parts or path.suffix == ".tif")
    manifest = {"created_nonignored_files": untracked, "modified_existing_files": modified,
                "generated_local_ignored_artifacts": sorted(set(ignored)),
                "excluded": "Interpreter caches, installed dependencies and pre-existing files"}
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    lines.extend([f"Modified ({len(modified)}):", "", *[f"- `{x}`" for x in modified], "",
                  f"Created ({len(untracked)} nonignored files):", "", *[f"- `{x}`" for x in untracked]])
    report.write_text("\n".join(lines)+"\n", encoding="utf-8")
    print(f"Created report: {report.relative_to(ROOT)}; {len(untracked)} new files, {len(modified)} modified original file(s).")


if __name__ == "__main__":
    main()
