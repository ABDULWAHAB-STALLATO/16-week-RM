# 16-week-RM
Author-Abdul Wahab Awan
My 16-Week Python + NASA EO / PSX+  AI/ML Learning Roadmap
I’m currently executing an 80-day, build-first roadmap covering Python, data analysis, automation, APIs, visualization, machine learning, and deployment
What I actually do
	•	Build clean, modular Python scripts and automation tools
	•	Analyze and clean real-world messy data using Pandas & NumPy
	•	Create clear, decision-focused visualizations
	•	Work with REST APIs (auth, rate limits, retries, logging)
	•	Build and deploy interactive Streamlit apps
	•	Apply machine learning end-to-end (training, evaluation, explainability)
	•	Work with domain data: finance, geospatial, and scientific datasets

Tech stack
Languages: Python
Data: Pandas, NumPy
Visualization: Matplotlib, Seaborn
Apps: Streamlit
ML: scikit-learn, SHAP
APIs & Automation: requests, logging, schedulers
Geo / Science: GeoPandas, rasterio, Astropy
Tools: Git, GitHub, Jupyter, VS Code

## Final roadmap section: Days 60-80

The original day-based layout is preserved. Day 60's wrap-up is in
[D56-D60](D56-D60/day60_mct_docs.md); the remaining lessons continue in D61-D80.
Generated lesson material is separate from personal learning completion and
from publication or deployment.

| Week | Days | Added practice |
|---|---|---|
| 12 | 60 | Existing Open MCT implementation, setup, polling and limitations |
| 13 | 61-65 | ML introduction, linear/logistic regression, Iris KNN and training-only tuning |
| 14 | 66-70 | Trees, Random Forest, XGBoost, SHAP, metrics and synthetic EO classification |
| 15 | 71-75 | Streamlit ML, caching/secrets, deployment guide, measured case study and outreach templates |
| 16 | 76-80 | Modular capstone, pytest, presentation, portfolio index and editable reflection |

### Space, Finance & AI Analytics Dashboard

[Capstone instructions](D76/capstone/README.md) describe four independent views:
NASA APOD or generated offline astronomy content, PSX-style CSV analytics,
synthetic house-price ML and an optional synthetic land-cover map. The app
does not claim a relationship between space events and stock prices. See
[data sources](DATA_SOURCES.md) for attribution and synthetic-versus-real labels.

Use a separate Python 3.13 environment; the original `.venv` uses Python 3.9
and remains unchanged. Run these commands yourself if installation has not
already been approved and completed:

```powershell
py -3.13 -m venv .venv-roadmap
.\.venv-roadmap\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-roadmap\Scripts\python.exe D71/train_model.py
.\.venv-roadmap\Scripts\python.exe -m streamlit run D76/capstone/app.py
```

Offline mode requires no API key. For optional live NASA requests, copy
`.streamlit/secrets.example.toml` to the ignored `.streamlit/secrets.toml` and
configure your key privately. The root `.env.example` only documents a variable;
these apps do not require python-dotenv. No new lesson requires GeoPandas, so
its existing installation is preserved without adding it as a new dependency.

### Verification and portfolio review

```powershell
.\.venv-roadmap\Scripts\python.exe scripts/verify_roadmap.py
.\.venv-roadmap\Scripts\python.exe -m jupyterlab
```

Open notebooks with the roadmap environment and run them from top to bottom.
The verifier uses nbclient when installed and explicitly records a limited
plain-Python execution method otherwise; missing dependencies are reported as
skips. It never installs packages, calls live APIs, commits, pushes or deploys.

- [Complete delivery and verification report](roadmap_reports/COMPLETION_REPORT.md)
- [Personal learning checklist](ROADMAP_CHECKLIST.md)
- [Deployment guide](D73/day73_deploy.md)
- [Case study](D74/day74_case_study.md)
- [Presentation script](D78/day78_slides.md)
- [Portfolio links and manual Git commands](D79/day79_links.md)
- [Reflection and self-assessment](D80/day80_reflection.md)

Review the report for exact test counts, notebook status, missing packages and
document parsing limits. This work does not claim that the app is deployed or
that newly added files are published. Historical tracked `.env` files and the
unmapped Open MCT gitlink need manual review before a public portfolio release;
their contents and Git history have not been altered.
