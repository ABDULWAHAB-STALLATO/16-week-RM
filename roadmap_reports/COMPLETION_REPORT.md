# Days 60-80 completion and verification report

Implementation verification snapshot prepared before per-day Git publication. Consult Git history for subsequent commits and pushes authorized separately by the repository owner.

All requested primary deliverable files exist. Execution is partial where dependencies are missing.
The original environment and earlier projects were preserved. No packages were installed, and no commit, push, publication or deployment was performed.

## Day-by-day status

| Day | Created deliverables | Verified status |
|---|---|---|
| 60 | [day60_mct_docs.md](../D56-D60/day60_mct_docs.md) | Documentation grounded in inspected files; Open MCT browser playback not re-run |
| 61 | [day61_ml_intro.ipynb](../D61/day61_ml_intro.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 62 | [day62_linreg.ipynb](../D62/day62_linreg.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 63 | [day63_logreg.ipynb](../D63/day63_logreg.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 64 | [day64_knn.ipynb](../D64/day64_knn.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 65 | [day65_eval_tune.ipynb](../D65/day65_eval_tune.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 66 | [day66_trees.ipynb](../D66/day66_trees.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 67 | [day67_xgboost.ipynb](../D67/day67_xgboost.ipynb) | Source complete; Missing dependency: xgboost |
| 68 | [day68_shap.ipynb](../D68/day68_shap.ipynb) | Source complete; Missing dependency: shap |
| 69 | [day69_cv_metrics.ipynb](../D69/day69_cv_metrics.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 70 | [day70_eo_ml.ipynb](../D70/day70_eo_ml.ipynb) | Executed successfully (sequential plain Python; not Jupyter) |
| 71 | [app_day71.py](../D71/app_day71.py), [train_model.py](../D71/train_model.py) | Source complete; model training passed; Streamlit runtime: skipped |
| 72 | [app_day72.py](../D72/app_day72.py) | Source complete; mocked API functions tested; Streamlit runtime: skipped |
| 73 | [day73_deploy.md](../D73/day73_deploy.md) | Guide complete; actual deployment intentionally not performed |
| 74 | [day74_case_study.pdf](../D74/day74_case_study.pdf), [day74_case_study.md](../D74/day74_case_study.md) | PDF generated; Opened with native Windows.Data.Pdf parser; editable Markdown included |
| 75 | [day75_outreach.md](../D75/day75_outreach.md) | Editable content complete; personal review/customization remains |
| 76 | [day76_capstone.ipynb](../D76/day76_capstone.ipynb), [app.py](../D76/capstone/app.py), [README.md](../D76/capstone/README.md) | Executed successfully (sequential plain Python; not Jupyter); Streamlit runtime: skipped |
| 77 | [day77_tests.py](../D77/day77_tests.py) | 47 tests; 0 failures; 0 errors; 0 skipped; offline dry run passed |
| 78 | [day78_slides.pptx](../D78/day78_slides.pptx), [day78_slides.md](../D78/day78_slides.md) | 10-slide PPTX generated; ZIP/XML/relationships checked; script and previews included; native viewer review pending |
| 79 | [day79_links.md](../D79/day79_links.md) | Index, announcement draft and manual commands complete; publication intentionally not performed |
| 80 | [day80_reflection.pdf](../D80/day80_reflection.pdf), [day80_reflection.md](../D80/day80_reflection.md) | PDF generated; Opened with native Windows.Data.Pdf parser; editable Markdown included |

## Executed notebooks and scripts

Interpreter: `C:\Users\Lenovo\miniconda3\python.exe`; Python 3.13.9.
Execution method is recorded per notebook in verification.json. The plain-Python fallback, when used, executes actual cells sequentially in isolated processes, captures stdout/stderr and saves real PNG outputs into the notebooks. It does not verify IPython-specific features.

- `D61/day61_ml_intro.ipynb`: passed
- `D62/day62_linreg.ipynb`: passed
- `D63/day63_logreg.ipynb`: passed
- `D64/day64_knn.ipynb`: passed
- `D65/day65_eval_tune.ipynb`: passed
- `D66/day66_trees.ipynb`: passed
- `D67/day67_xgboost.ipynb`: skipped; Missing dependency: xgboost
- `D68/day68_shap.ipynb`: skipped; Missing dependency: shap
- `D69/day69_cv_metrics.ipynb`: passed
- `D70/day70_eo_ml.ipynb`: passed
- `D76/day76_capstone.ipynb`: passed

Scripts executed successfully: `D71/train_model.py`, `D77/day77_tests.py --dry-run`, `scripts/verify_roadmap.py`, `scripts/audit_workspace.py`, `scripts/build_documents.py`, `scripts/build_lessons.py` and the fallback notebook executor for the passed lessons.
Syntax checked with Python AST: 26 new Python files. Earlier source files were not rewritten or treated as part of the new syntax check.

## Tests, measured results and outputs

Pytest: **47 tests, 0 failures, 0 errors, 0 skipped**.
See [XML](pytest.xml), [console output](pytest_output.txt) and [offline dry run](../D77/outputs/dry_run.json). Coverage includes invalid/empty/missing data, duplicate columns, sorting/deduplication, exact return/drawdown/volatility calculations, feature ordering, prediction shape, model round trip, API timeouts/status/schema/JSON/video handling and raster metadata.
The dry run analyzed 782 synthetic finance rows and produced prediction shape [1] with offline NASA enabled.
Synthetic house model: Linear regression; held-out RMSE 16872.489558001067; R² 0.979763418705347. These values do not establish real property valuation accuracy.
Generated outputs include regression diagnostics, threshold tradeoffs, Iris KNN/CV/confusion charts, model comparison tables, decision tree/importance plots, ROC/PR curves, georeferenced simulated land-cover outputs, capstone architecture/finance/ML charts, PDFs and slide previews.
Where a lesson is skipped, its charts and explanation values are not claimed as generated. Run skipped notebooks after installing their missing packages.

## Dependency and environment status

The existing `.venv` is Python 3.9.13 and was left unchanged. During initial implementation, a separate installed system Python 3.13.9 was used for available checks. Approval to create/install `.venv-roadmap` was requested; no installation was attempted during that initial implementation. The interpreter for this verification run is shown above.
`requirements.txt` bounds the intended full teaching environment. `D76/capstone/requirements.txt` is the smaller runtime list. The observed system environment differs from the intended bounds (notably NumPy/scikit-learn); an isolated full install and rerun are needed to verify the declared dependency combination.
Missing from the interpreter used for checks: `xgboost`, `shap`, `streamlit`, `nbformat`, `nbclient`, `ipykernel`, `jupyterlab`, `python-pptx`, `reportlab`, `pypdf`.
XGBoost and SHAP block their lesson executions. Streamlit blocks app runtime checks. Notebook packages enable normal Jupyter/nbclient execution. ReportLab/python-pptx/pypdf are optional richer document generation/parsing paths; PDFs and PPTX were still generated with installed Matplotlib and standard-library fallbacks.
No python-dotenv is needed (the apps read environment variables and st.secrets directly); no new code needs GeoPandas or Seaborn, so those are not added as required dependencies.
See [observed package versions](environment-lock.txt), [machine-readable verification](verification.json) and [data/source attribution](../DATA_SOURCES.md).

## Document verification and limitations

- `D74/day74_case_study.pdf`: Opened with native Windows.Data.Pdf parser; 9 pages.
- `D80/day80_reflection.pdf`: Opened with native Windows.Data.Pdf parser; 4 pages.
- `D78/day78_slides.pptx`: ZIP CRC and XML parsed successfully.

The deck uses image-backed slides with editable Markdown and generator source. The separate Markdown script targets three minutes; it has not been personally rehearsed. No real browser screenshots are claimed. Native PowerPoint/LibreOffice review remains manual.
An initial PDF-check .ps1 invocation was blocked by the host's script-file policy. Native opening via PowerShell -Command subsequently worked without changing that policy. A separate first-page rendering experiment timed out after 60 seconds; rendering was removed from the required check. The simplified parser check opens the PDFs and reports page counts. See `pdf_windows_checks.json` and `pdf_native_check_output.txt`.
Review the full PDFs and deck personally for editorial suitability; structural parsing alone does not confirm every sentence, layout or claim is presentation-ready for your audience.

## Repository safety and credential review

Hashed 181 original tracked files. Changed original files: README.md. Only the requested final-roadmap section was appended to README.md. No earlier project file was changed or deleted.
The secret audit reports paths and counts without credential values. `D33/.env` and `D35 REV/.env` were already tracked; .gitignore cannot remove tracked files or history. Inspect them privately and rotate any real exposed credentials before publishing. The negative API test contains an intentional fake credential, classified explicitly in the audit.
The existing Open MCT directory is a gitlink without a matching .gitmodules entry; fresh-clone reconstruction of that older integration requires manual review. It is not needed to run the new capstone.
No .git metadata was changed. Models, local credentials, environments and regenerable raster binaries are ignored. Generated small CSV/PNG artifacts are available for review.

## Run the capstone and finish runtime verification

```powershell
# Run after approving package installation; these commands have not been run here:
py -3.13 -m venv .venv-roadmap
.\.venv-roadmap\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-roadmap\Scripts\python.exe scripts/verify_roadmap.py
.\.venv-roadmap\Scripts\python.exe -m streamlit run D76/capstone/app.py
```

No API key is required for the default offline view. For optional live APOD, copy the example secrets TOML to the ignored local secrets.toml and configure the key privately. Open Day 71 or 72 directly by selecting its script as the Streamlit entry point.
For lean deployment use `D76/capstone/requirements.txt` while keeping the repository's package/data layout. See [Day 73](../D73/day73_deploy.md).

## Manual work and learning checklist

1. Answer the pending installation question if you want the remaining runtime checks completed; otherwise use the commands above yourself.
2. Open all notebooks with the intended Jupyter environment and rerun, including XGBoost/SHAP; exercise all Streamlit views and form inputs.
3. Read the PDFs, open the deck in PowerPoint/LibreOffice, rehearse the script and fill in your own reflection/self-assessment.
4. Review historical credentials and licensing before publishing; actual API access, browser screenshots, Git publishing and hosting remain separate manual actions.
5. Complete both independent exercises in each coding lesson. Use [the full day-by-day learning checklist](../ROADMAP_CHECKLIST.md) to record your own understanding.
6. Replace URL placeholders only after opening the actual published repository/deployment links.

## Suggested Git commands after review

```powershell
git status --short
git diff --check
# Named staging command and full publishing checklist: D79/day79_links.md
# Inspect staged files after choosing the intended additions:
git diff --cached --stat
git diff --cached --check
git commit -m "Add Days 60-80 ML lessons, offline capstone and portfolio materials"
# Optional manual push after checking the remote and branch:
git push origin HEAD
```

No staging, commit or push was performed. Do not blanket-stage unrelated changes or historical credentials.

## Complete created and modified file list

The manifest below includes all nonignored additions visible to Git. Local ignored models, rasters and caches are listed separately in created_and_modified_files.json when applicable.

Modified (1):

- `README.md`

Created (122 nonignored files):

- `.env.example`
- `.gitignore`
- `.streamlit/secrets.example.toml`
- `D56-D60/day60_mct_docs.md`
- `D61/day61_ml_intro.ipynb`
- `D61/outputs/ml_workflow.png`
- `D61/outputs/toy_regression.png`
- `D62/day62_linreg.ipynb`
- `D62/outputs/metrics.json`
- `D62/outputs/regression_diagnostics.png`
- `D63/day63_logreg.ipynb`
- `D63/outputs/synthetic_titanic_style.csv`
- `D63/outputs/thresholds_confusion.png`
- `D63/outputs/validation_thresholds.csv`
- `D64/day64_knn.ipynb`
- `D64/outputs/knn_cv.csv`
- `D64/outputs/knn_results.png`
- `D65/day65_eval_tune.ipynb`
- `D65/outputs/bias_variance.png`
- `D65/outputs/model_comparison.csv`
- `D66/day66_trees.ipynb`
- `D66/outputs/decision_tree.png`
- `D66/outputs/feature_importance.png`
- `D66/outputs/synthetic_bank.csv`
- `D66/outputs/trees_comparison.csv`
- `D67/day67_xgboost.ipynb`
- `D68/day68_shap.ipynb`
- `D69/day69_cv_metrics.ipynb`
- `D69/outputs/metrics_comparison.csv`
- `D69/outputs/roc_pr_curves.png`
- `D70/day70_eo_ml.ipynb`
- `D70/outputs/classification_report.csv`
- `D70/outputs/eo_metrics.json`
- `D70/outputs/landcover_map.png`
- `D71/app_day71.py`
- `D71/train_model.py`
- `D72/app_day72.py`
- `D73/day73_deploy.md`
- `D74/day74_case_study.md`
- `D74/day74_case_study.pdf`
- `D75/day75_outreach.md`
- `D76/capstone/README.md`
- `D76/capstone/app.py`
- `D76/capstone/modules/__init__.py`
- `D76/capstone/modules/earth.py`
- `D76/capstone/modules/ml.py`
- `D76/capstone/modules/nasa.py`
- `D76/capstone/modules/psx.py`
- `D76/capstone/requirements.txt`
- `D76/day76_capstone.ipynb`
- `D76/outputs/architecture.png`
- `D76/outputs/finance_dashboard.png`
- `D76/outputs/finance_features.csv`
- `D76/outputs/ml_comparison.csv`
- `D76/outputs/ml_importance.png`
- `D76/outputs/ml_metrics.json`
- `D77/day77_tests.py`
- `D77/outputs/dry_run.json`
- `D78/day78_slides.md`
- `D78/day78_slides.pptx`
- `D78/outputs/slide_01.png`
- `D78/outputs/slide_02.png`
- `D78/outputs/slide_03.png`
- `D78/outputs/slide_04.png`
- `D78/outputs/slide_05.png`
- `D78/outputs/slide_06.png`
- `D78/outputs/slide_07.png`
- `D78/outputs/slide_08.png`
- `D78/outputs/slide_09.png`
- `D78/outputs/slide_10.png`
- `D79/day79_links.md`
- `D80/day80_reflection.md`
- `D80/day80_reflection.pdf`
- `DATA_SOURCES.md`
- `ROADMAP_CHECKLIST.md`
- `requirements.txt`
- `roadmap_reports/COMPLETION_REPORT.md`
- `roadmap_reports/audit_output.txt`
- `roadmap_reports/created_and_modified_files.json`
- `roadmap_reports/day61_execution.txt`
- `roadmap_reports/day62_execution.txt`
- `roadmap_reports/day63_execution.txt`
- `roadmap_reports/day64_execution.txt`
- `roadmap_reports/day65_execution.txt`
- `roadmap_reports/day66_execution.txt`
- `roadmap_reports/day69_execution.txt`
- `roadmap_reports/day70_execution.txt`
- `roadmap_reports/day74_case_study_preview.png`
- `roadmap_reports/day76_execution.txt`
- `roadmap_reports/day80_reflection_preview.png`
- `roadmap_reports/document_checks.json`
- `roadmap_reports/documents_output.txt`
- `roadmap_reports/dry_run_output.txt`
- `roadmap_reports/environment-lock.txt`
- `roadmap_reports/git_commit_plan.json`
- `roadmap_reports/model_training.txt`
- `roadmap_reports/original_tracked_hashes.json`
- `roadmap_reports/pdf_native_check_output.txt`
- `roadmap_reports/pdf_windows_checks.json`
- `roadmap_reports/pytest-preliminary.xml`
- `roadmap_reports/pytest.xml`
- `roadmap_reports/pytest_output.txt`
- `roadmap_reports/secret_audit.json`
- `roadmap_reports/verification.json`
- `roadmap_reports/workspace_inventory.json`
- `roadmap_utils/__init__.py`
- `roadmap_utils/data.py`
- `roadmap_utils/eo.py`
- `roadmap_utils/finance.py`
- `roadmap_utils/ml.py`
- `roadmap_utils/nasa.py`
- `roadmap_utils/paths.py`
- `roadmap_utils/ui.py`
- `scripts/audit_workspace.py`
- `scripts/build_documents.py`
- `scripts/build_lessons.py`
- `scripts/check_apps.py`
- `scripts/check_pdf_windows.ps1`
- `scripts/completion_report.py`
- `scripts/execute_plain_notebook.py`
- `scripts/publish_daily_commits.py`
- `scripts/verify_roadmap.py`
