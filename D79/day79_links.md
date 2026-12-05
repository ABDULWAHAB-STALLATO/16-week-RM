# Day 79 - Portfolio index and publishing checklist

This index was prepared before publication. Consult repository history for
subsequent per-day commits and pushes authorized by the repository owner.

Git remote observed locally: https://github.com/ABDULWAHAB-STALLATO/16-week-RM
Remote availability and newly added files have not been verified on GitHub.
The links below are local repository paths until you publish the changes.

| Project | Description | Technologies | Source | Live demo |
|---|---|---|---|---|
| ML foundations | Regression, Titanic-style synthetic classification, Iris KNN and training-only tuning | Pandas, scikit-learn, Matplotlib | [D61](../D61/day61_ml_intro.ipynb), [D62](../D62/day62_linreg.ipynb), [D63](../D63/day63_logreg.ipynb), [D64](../D64/day64_knn.ipynb), [D65](../D65/day65_eval_tune.ipynb) | Notebook outputs; no hosted demo |
| Trees, churn and explanations | Synthetic bank/churn models, SHAP and consistent metrics | Random Forest, XGBoost, SHAP | [D66](../D66/day66_trees.ipynb), [D67](../D67/day67_xgboost.ipynb), [D68](../D68/day68_shap.ipynb), [D69](../D69/day69_cv_metrics.ipynb) | [add verified link] |
| Land-cover simulation | Spatially separated classification with georeferenced export | Rasterio, NumPy, Random Forest | [D70](../D70/day70_eo_ml.ipynb) | [add verified link] |
| House Price Lab | Validated named inputs and reproducible saved pipeline | Streamlit, scikit-learn | [D71](../D71/app_day71.py) | [add verified link] |
| Cache and Secrets Lab | Optional APOD, PSX-style CSV and safe offline fallbacks | Streamlit, requests, Pandas | [D72](../D72/app_day72.py) | [add verified link] |
| Space, Finance & AI Analytics Dashboard | Independent astronomy, finance, ML and optional EO modules | Streamlit, Pandas, scikit-learn | [Capstone](../D76/capstone/README.md) | [add verified deployment URL] |

Supporting materials: [deployment guide](../D73/day73_deploy.md),
[case study](../D74/day74_case_study.md), [presentation script](../D78/day78_slides.md),
[reflection](../D80/day80_reflection.md), [data sources](../DATA_SOURCES.md).
Read [verification evidence](../roadmap_reports/verification.json) when available;
do not copy a metric from an unexecuted cell into a public announcement.

## LinkedIn announcement draft

I have added the final practice section of my 80-day Python learning roadmap:
introductory ML notebooks, a synthetic land-cover classifier, and a modular
Space, Finance & AI Analytics Dashboard.

The capstone keeps NASA, finance and ML analysis independent. Its default data
and offline images are clearly labeled synthetic examples. I focused on readable
code, input validation, reproducible splits, pipeline preprocessing, API fallbacks
and meaningful tests.

Code: [paste your verified GitHub project link after pushing]
Demo: [paste a live URL only after deployment and manual verification]
One lesson I personally learned: [complete in your own words]
Next improvement I plan: [your actual goal]

## Publishing checklist

- [ ] Read every new lesson and complete the independent exercises.
- [ ] Review `roadmap_reports/COMPLETION_REPORT.md`, errors, skipped checks and metrics.
- [ ] Privately review historically tracked `.env` files; rotate exposed keys and plan history cleanup if needed.
- [ ] Verify source licenses and preserve image/data attribution.
- [ ] Confirm environments, credentials, large rasters and model binaries are ignored.
- [ ] Review PDFs/PPTX visually and fill in the personal reflection and assessment.
- [ ] Review changed files and run tests before staging only the intended additions.
- [ ] Commit and push manually, verify repository links, then optionally deploy using Day 73.
- [ ] Replace placeholders only with genuine live URLs and actual screenshots.

## Suggested Git commands - execute manually after review

```powershell
git status --short
git diff -- README.md
git diff --check
# Stage named deliverables; avoid a blanket add of unrelated old work or credentials.
git add -- README.md .gitignore requirements.txt .env.example .streamlit/secrets.example.toml DATA_SOURCES.md ROADMAP_CHECKLIST.md roadmap_utils scripts roadmap_reports D56-D60/day60_mct_docs.md D61 D62 D63 D64 D65 D66 D67 D68 D69 D70 D71 D72 D73 D74 D75 D76 D77 D78 D79 D80
git diff --cached --stat
git diff --cached --check
git status --short
git commit -m "Add Days 60-80 ML lessons, offline capstone and portfolio materials"
# Optional only after checking the remote and reviewed branch:
git push origin HEAD
```

These commands have not been run. Ignored models/raster binaries stay local.
Existing tracked environment files need separate deliberate handling as described
in Day 73. No commit, push, publishing or deployment is part of this implementation.

## Independent practice and summary

1. Replace one placeholder with a link you have personally opened after publishing.
2. Write a short project description naming one verified result and one limitation.

A portfolio should make implementation, provenance and limitations easy to inspect.
Source completion, successful tests, publication and your personal understanding
are separate milestones.
