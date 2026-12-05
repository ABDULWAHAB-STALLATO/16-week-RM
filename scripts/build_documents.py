"""Build editable portfolio documents, PDFs and a 10-slide deck from real outputs.

Matplotlib PDF and standard OOXML fallbacks avoid installing document packages.
When available, reportlab/python-pptx/pypdf provide richer generation/parsing.
No screenshot, publication, live API success or personal mastery is fabricated.
"""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import textwrap
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import zipfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "roadmap_reports"


def read_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def sources():
    verification = read_json(REPORTS/"verification.json", {})
    metrics = read_json(ROOT/"D76/outputs/ml_metrics.json", {})
    eo = read_json(ROOT/"D70/outputs/eo_metrics.json", {})
    dry = read_json(ROOT/"D77/outputs/dry_run.json", {})
    rmse = f"{metrics['test_rmse']:,.2f}" if "test_rmse" in metrics else "not yet measured"
    r2 = f"{metrics['test_r2']:.4f}" if "test_r2" in metrics else "not yet measured"
    successful = [x["path"] for x in verification.get("notebooks", []) if x["status"] == "passed"]
    skipped = [x["path"]+": "+x.get("reason", "") for x in verification.get("notebooks", []) if x["status"] == "skipped"]
    pytest_path = REPORTS/"pytest.xml"
    test_summary = "No completed pytest XML available."
    if pytest_path.exists():
        suites = ET.parse(pytest_path).getroot().findall(".//testsuite")
        tests = sum(int(s.get("tests", 0)) for s in suites)
        failures = sum(int(s.get("failures", 0))+int(s.get("errors", 0)) for s in suites)
        test_summary = f"{tests} tests, {failures} failures/errors (see roadmap_reports/pytest.xml)."
    run_method = "; ".join(sorted({x.get("method", "") for x in verification.get("notebooks", []) if x["status"] == "passed"}))
    case = f'''# Day 74 - Case study: Space, Finance & AI Analytics Dashboard

## Project overview

This case study describes the implemented local Python capstone in
`D76/capstone`. It brings three independent subject areas into one Streamlit
interface: NASA astronomy content, descriptive PSX-style price analytics and
an introductory house-price ML lab. An optional view displays Day 70's synthetic
land-cover exercise. It is a student portfolio implementation, not a production
financial or scientific decision system. Hosting and live NASA access have not
been verified during the offline checks.

## Problem and objectives

A collection of separate practice scripts can be difficult to demonstrate
reproducibly. The project organizes them into a readable app with reusable
functions, explicit provenance, input validation and an offline path. Objectives
are to preserve earlier work, show independent modules, retain preprocessing
with model inference, measure held-out performance, and verify failure handling.
The dashboard makes no causal claim relating space events to stock prices.

## Technologies and architecture

Python, NumPy and Pandas support preparation; scikit-learn provides pipelines,
cross-validation and estimators; Matplotlib creates reviewable figures;
Streamlit provides the UI; requests handles bounded HTTP access; joblib saves
trusted local models; Rasterio supports the optional land-cover exercise;
pytest checks service behavior. SHAP and XGBoost are separate lessons, not
mandatory runtime dependencies for the capstone.

`app.py` selects a view in `modules/`. `roadmap_utils/nasa.py` owns date/schema
validation and API fallback; `finance.py` cleans CSVs and computes returns,
moving averages, volatility and drawdown; `ml.py` generates a reproducible
training workflow and validates named input columns; `ui.py` presents data and
owns Streamlit caches. These small modules avoid a large framework or hidden
cross-domain coupling.

![Generated architecture diagram](../D76/outputs/architecture.png)

## Data preparation and provenance

The default finance data is the existing Day 46 synthetic KSE-100-style CSV,
generated with seed 42. It contains {dry.get('finance_rows', 'not yet counted')}
valid observations in the verified dry run. Weekday dates are not a verified
PSX trading calendar. User uploads require Date and Close columns and are
explicitly labeled unverified in the interface.

The ML dataset consists of 400 simulated houses with area, bedrooms and age.
Prices are arbitrary currency units, not local market valuations. The model
uses 320 training rows and 80 held-out test rows. The optional EO raster is
64 by 64 synthetic pixels with four idealized spectral bands and labels.
NASA offline content is a generated star field, not a copied APOD photograph.
See `DATA_SOURCES.md` for sources, license notes and reuse limitations.

## Implementation and data flow

1. Resolve data paths from source-file locations so moving the repository does
   not depend on a particular drive name or working directory.
2. Clean prices by removing invalid dates, nonfinite/nonpositive closes and
   duplicate dates; sort before calculating percentage changes.
3. Compare linear regression and random forest using the same five training
   folds and RMSE scoring. Select the winner before evaluating the held-out test.
4. Save the complete imputer/estimator pipeline with the exact feature order.
   Validate ranges, missingness and named columns before predicting.
5. Use bounded NASA requests with schema checks; any handled failure yields an
   explicit offline source/status. Never echo exception URLs containing keys.
6. Present independent modules, clear data labels, model metrics and charts.

![Generated finance analytics; synthetic observations](../D76/outputs/finance_dashboard.png)

## Verified results

The executed house-price workflow selected **{metrics.get('selected_model', 'not yet measured')}**
using training CV. Held-out RMSE was **{rmse} arbitrary currency units** and
R² was **{r2}**. These scores measure this synthetic data-generating process,
not real property appraisal accuracy. Source values are in
`D76/outputs/ml_metrics.json` and the notebook's actual outputs.

Automated checks: {test_summary}
The dry run checked offline NASA behavior, finance calculations and one-row
prediction output. Notebook execution method: {run_method or 'not yet recorded'}.
Successfully executed notebooks in this verification: {len(successful)}.
Skipped lessons: {', '.join(skipped) if skipped else 'none recorded'}.
Streamlit check status: {verification.get('checks', {}).get('streamlit', {}).get('status', 'not yet recorded')}.

![Generated ML importance plot; association is not causation](../D76/outputs/ml_importance.png)

## Earth Observation extension

The optional map uses northern training pixels and southern validation pixels,
separated by an eight-row buffer. Its measured synthetic validation accuracy is
{eo.get('accuracy', 'not yet measured')}. CRS, affine transform, dimensions and
NoData are preserved in the classified GeoTIFF. Easily separated simulated
spectral signatures can yield near-perfect scores and do not establish real
remote-sensing performance.

![Generated educational land-cover simulation](../D70/outputs/landcover_map.png)

## Limitations and future improvements

The app has no verified public deployment, production monitoring, authentication,
or load testing. Live NASA behavior is covered by mocked errors and success
responses, not a claimed live fetch. Model artifacts should be regenerated
when dependencies change. Cache resources are shared and treated as read-only.
Synthetic finance, housing and EO datasets limit external validity. Add actual
licensed data, independently collected EO labels, time/spatial holdouts, API
observability without secrets, and a reviewed deployment before making stronger
claims. Review the historical tracked environment files before publication.

## Reproduce and review independently

Run the capstone notebook, `python D71/train_model.py`,
`python D77/day77_tests.py --dry-run`, and
`python -m pytest D77/day77_tests.py`. Start the UI with
`python -m streamlit run D76/capstone/app.py`. Full dependencies and exact local
evidence are in the requirements and roadmap reports. No Git commit or publishing
operation is included.

Practice: explain a failing input from the tests, then trace a prediction through
the saved pipeline. Write your own assessment of what you can explain without
the generated notes. Summary: evidence, reproducibility and honest limitations
make a learning project reviewable.
'''
    reflection = '''# Day 80 - Roadmap reflection and next goals

## Purpose and evidence boundary

This editable document provides a structured reflection on the 16-week,
80-day roadmap. It is based on repository artifacts and the requested curriculum.
Existing code indicates topic coverage, not personal mastery, completion of
every exercise, professional experience or emotional reactions. Fill the personal
sections yourself. The first 60 days use existing folders; their source files
were preserved. Newly generated work has separate execution evidence.

## All 16 weeks: artifact review map

Weeks are mapped to five-day ranges. D1-D15 groups the early exercises, so
its exact internal daily order has not been independently reconstructed.

| Week | Days | Review focus and visible artifacts |
|---|---|---|
| 1 | 1-5 | Python input, variables, conditionals and small scripts in D1-D15 |
| 2 | 6-10 | Functions, collections and file-handling exercises in D1-D15 |
| 3 | 11-15 | OOP, logging, JSON records and revision in D1-D15 |
| 4 | 16-20 | Timestamp logger, NumPy vectors, statistical summaries, scatter and simulations |
| 5 | 21-25 | Pandas, selection/filtering, CSV cleaning, sales summaries and joins |
| 6 | 26-30 | Matplotlib/Seaborn charts, student analysis, dashboards and project packaging |
| 7 | 31-35 | NASA/weather APIs, environment variables, APOD image/log workflows |
| 8 | 36-40 | Streamlit forms, CSV charts, responsive dashboards and dependency files |
| 9 | 41-45 | Text work, Pakistan maps, raster inspection, overlays and geo report packaging |
| 10 | 46-50 | Synthetic PSX-style series, returns, drawdown, candlesticks, backtesting and downloading |
| 11 | 51-55 | Astronomy notes, Astropy, SPICE distances and space analytics |
| 12 | 56-60 | Open MCT CSV telemetry, plugins, polling, real-time views and wrap-up docs |
| 13 | 61-65 | ML concepts, linear/logistic regression, KNN and evaluation/tuning |
| 14 | 66-70 | Trees/forests, XGBoost, SHAP, CV metrics and synthetic EO classification |
| 15 | 71-75 | Streamlit ML, caching/secrets, deployment guide, case study and outreach templates |
| 16 | 76-80 | Capstone, meaningful tests, presentation, portfolio index and reflection |

## Python programming and architecture

Review how functions separate calculation from presentation, how imports avoid
side effects, how exceptions communicate invalid input and how source-relative
paths support portability. Explain one earlier OOP exercise and one new reusable
module. Personal evidence: [name the code you can reproduce and explain].

## Data science and visualization

Review Pandas joins, missing values, NumPy arrays, descriptive statistics and
chart units. In the final lessons distinguish synthetic data from observations,
fit preprocessing only on training data and inspect residuals/confusion matrices
alongside average metrics. Personal observation: [write your own example].

## APIs and automation

Review query parameters, date/schema validation, timeouts, failed responses,
secret configuration, caches and offline fallbacks. Mocked tests establish
local error handling, not uptime or authorization on a live service. Explain
why exceptions containing request URLs must not reveal an API key.

## Financial analytics

Review percentage returns, rolling statistics, annualization assumptions,
running-peak drawdown and the difference between descriptive analysis and a
validated strategy. Earlier Day 46 PSX-style data is synthetic; weekday dates
do not incorporate a verified exchange calendar. Do not infer real-world
profitability or investment suitability from these practice charts.

## Earth Observation and geospatial data

Review vector/raster differences, CRS, transform, band ordering, NoData,
grid alignment and spatial leakage. Day 70 labels are generated, not real
ground truth. A real extension needs sensor/product documentation, cloud
masking and independent spatial or temporal validation.

## Astronomy and Open MCT

Review astronomical coordinates, units and ephemeris provenance before
interpreting earlier Astropy/SPICE outputs. Explain the distinction between
an APOD image, a computed Mars-distance series and simulated temperature
telemetry. Trace the Open MCT provider's metadata, request, subscription and
polling timer. Its history buffer is temporary, not a telemetry database.

## Machine learning

Review regression versus classification, probability thresholds, scaling,
cross-validation, model selection, bias/variance, ensembles and SHAP.
Distinguish coefficients, impurity importance, permutation importance and
SHAP contributions. None alone establishes causation. Report the data source,
split strategy and metric definition with every score. Execution status for
XGBoost and SHAP must be read from the verification report.

## Streamlit, testing, deployment and portfolio

Trace a UI input through validation and the saved pipeline. Explain cache_data
versus cache_resource and when resources are shared. Re-run the tests yourself
and explain an API failure, malformed CSV and model-shape test. A deployment
guide is preparation; personal account setup, publishing and live URL checks
remain separate. Review the case study, slides and source attribution before
making any portfolio claims.

## Self-assessment - complete personally

Rate each area from 1 (need substantial help) to 5 (can implement and explain
independently); leave blank until assessed. For each, attach one code example
and one question that remains open.

| Area | Score 1-5 | Independent evidence | Remaining question |
|---|---|---|---|
| Python/functions/OOP | [ ] | [your example] | [your question] |
| NumPy/Pandas/statistics | [ ] | [your example] | [your question] |
| Visualization | [ ] | [your example] | [your question] |
| APIs/automation/secrets | [ ] | [your example] | [your question] |
| Finance/time series | [ ] | [your example] | [your question] |
| Geospatial/EO | [ ] | [your example] | [your question] |
| Astronomy/Open MCT | [ ] | [your example] | [your question] |
| ML/evaluation/explanations | [ ] | [your example] | [your question] |
| Streamlit/testing/deployment | [ ] | [your example] | [your question] |

My most useful project: [complete yourself].
A problem I solved independently: [complete yourself with evidence].
A limitation I can now explain: [complete yourself].
The next project I choose and why: [complete yourself].

## Remaining gaps to assess

Potential gaps include experiment design, probability/calibration, time-series
validation, data leakage, actual EO ground truth, API monitoring, database/SQL
skills, packaging, typing, CI, security review and deployed application operation.
These are topics to assess, not declarations that you lack or have mastered them.
Review any skipped runtime checks and unresolved historical credential handling.

## Recommended next learning goals

1. Rebuild one small pipeline from a blank file and explain every line; complete
   both exercises in each lesson you choose to present publicly.
2. Learn SQL and connect a small validated dataset to an independently tested
   data workflow. Add a clear schema and data-quality checks.
3. Replace one simulated ML dataset with licensed real observations; set aside
   a defensible holdout, use a baseline and document uncertainty and calibration.
4. For EO, obtain documented imagery plus independent labels and use spatial
   or temporal validation. Compare against the synthetic exercise honestly.
5. Add lightweight CI, dependency review and structured logs without credentials.
   Measure failures rather than merely checking the happy path.
6. Deploy only after local review; personally verify the hosted UI, secrets,
   missing-data behavior and restart workflow, then record the genuine URL.

My next four-week plan: [three measurable outcomes, planned dates and evidence].

## Personal review checklist

- [ ] I have inspected the actual test and notebook execution reports.
- [ ] I can distinguish generated examples from real data in every demo.
- [ ] I have filled in my own assessment without claiming unearned mastery.
- [ ] I can present the capstone independently in three minutes.
- [ ] I have chosen a small, measurable next project.

Summary: use reproducible artifacts as evidence, assess your own understanding
separately, and select next goals based on questions you can state clearly.
'''
    for day, name, text in [(74, "day74_case_study", case), (80, "day80_reflection", reflection)]:
        folder = ROOT/f"D{day}"; folder.mkdir(exist_ok=True)
        (folder/f"{name}.md").write_text(text.strip()+"\n", encoding="utf-8")
    return metrics, test_summary


def clean_text(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("**", "").replace("`", "").replace("×", "x").replace("√", "sqrt ")


def pdf_from_markdown(source, destination):
    """Readable paginated PDF; diagrams get full-width pages when present."""
    try:
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.utils import ImageReader
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, KeepTogether
        styles = getSampleStyleSheet()
        styles["BodyText"].fontSize = 10
        styles["BodyText"].leading = 14
        story = []
        paragraphs = source.read_text(encoding="utf-8").split("\n\n")
        for paragraph in paragraphs:
            match = re.search(r"!\[([^\]]+)\]\(([^)]+)\)", paragraph)
            if match:
                path = (source.parent/match[2]).resolve()
                if path.exists():
                    width, height = ImageReader(str(path)).getSize()
                    story.extend([Image(str(path), width=460, height=min(550, 460*height/width)),
                                  Paragraph(escape(match[1]), styles["Caption"] if "Caption" in styles else styles["BodyText"])])
                continue
            if paragraph.startswith("# "):
                style, text = styles["Title"], paragraph[2:]
            elif paragraph.startswith("## "):
                style, text = styles["Heading2"], paragraph[3:]
            else:
                style, text = styles["BodyText"], paragraph
            text = clean_text(text)
            story.extend([Paragraph(escape(text).replace("\n", "<br/>"), style), Spacer(1, 8)])
        SimpleDocTemplate(str(destination), title=source.stem, author="Python roadmap project").build(story)
        return "reportlab"
    except ImportError:
        pass
    with PdfPages(destination, metadata={"Title": source.stem, "Author": "Python roadmap project"}) as pdf:
        page, ax, y, page_number = None, None, 0, 0

        def new_page():
            nonlocal page, ax, y, page_number
            if page is not None:
                pdf.savefig(page); plt.close(page)
            page_number += 1
            page = plt.figure(figsize=(8.27, 11.69), facecolor="white")
            ax = page.add_axes((.08, .07, .84, .86)); ax.axis("off"); y = .98
            page.text(.08, .96, "PYTHON ROADMAP | PORTFOLIO DOCUMENT", fontsize=8, color="#2471a3")
            page.text(.5, .035, str(page_number), ha="center", fontsize=8, color="#566573")

        new_page()
        for line in source.read_text(encoding="utf-8").splitlines():
            image = re.match(r"!\[([^\]]+)\]\(([^)]+)\)", line)
            if image:
                path = (source.parent/image[2]).resolve()
                if path.exists():
                    new_page()
                    ax.imshow(plt.imread(path)); ax.set_title(image[1], fontsize=11, pad=20)
                    y = -.1
                continue
            heading = line.startswith("#")
            text = clean_text(line.lstrip("# ") if heading else line)
            if not text:
                y -= .012
                continue
            width = 69 if heading else 98
            for wrapped in textwrap.wrap(text, width=width, break_long_words=False):
                height = .04 if heading else .022
                if y-height < 0:
                    new_page()
                ax.text(0, y, wrapped, transform=ax.transAxes, va="top", fontsize=13 if heading else 9.3,
                        weight="bold" if heading else "normal", color="#15324f" if heading else "#202b35")
                y -= height
        if page is not None:
            pdf.savefig(page); plt.close(page)
    return "Matplotlib PdfPages fallback"


def slides_source(metrics, test_summary):
    rmse = f"{metrics['test_rmse']:,.0f}" if "test_rmse" in metrics else "pending"
    r2 = f"{metrics['test_r2']:.3f}" if "test_r2" in metrics else "pending"
    slides = [
        ("Space, Finance & AI", "An 80-day Python roadmap capstone", ["Independent astronomy, finance and ML labs", "Local, reproducible offline demonstrations", "Student portfolio implementation"], None,
         "This is the Space, Finance and AI Analytics Dashboard, a local capstone for an eighty-day Python learning roadmap. The three subjects share a user interface, while their data and analysis remain independent. I will show the implementation and its measured limits."),
        ("From foundations to integration", "16 weeks · 80 practice days", ["Weeks 1-6: Python, arrays, tables and charts", "Weeks 7-12: APIs, apps, EO, finance and astronomy", "Weeks 13-14: ML models, evaluation and explanations", "Weeks 15-16: apps, tests and portfolio materials"], None,
         "The repository progresses from Python exercises through data analysis, APIs, Streamlit, geospatial work, finance, astronomy and Open MCT. The final section adds machine learning, explanations, an integrated app and tests. Artifact coverage is evidence of implementation; I assess my understanding separately."),
        ("The problem and objectives", "Make separate practice projects reproducible", ["One place to demonstrate independent projects", "Readable modules and clear data provenance", "Input validation and safe API failures", "Offline operation without credentials"], None,
         "The problem is making many separate scripts easy to demonstrate and review. The objectives are a small modular interface, explicit sources, validated inputs and useful behavior without network access. The app does not claim that astronomical events explain stock prices."),
        ("Capstone architecture", "Small modules with explicit responsibilities", ["Streamlit selects an independent view", "Shared services own data and validation", "The full pipeline travels with the model"], "D76/outputs/architecture.png",
         "The entry point selects NASA, finance, ML or optional EO. Small service functions handle data preparation, API access and model inference. Streamlit presentation and caching are kept separate from core calculations, which allows tests to call the important behavior directly."),
        ("Data sources and technologies", "Identify simulations before interpreting scores", ["Day 46 synthetic KSE-100-style CSV", "Synthetic houses and four-band land cover", "Optional NASA APOD with per-image credits", "Pandas, scikit-learn, Streamlit and Rasterio"], None,
         "The default finance series is generated Day 46 data, not actual exchange observations. House prices and land-cover signatures are also synthetic. Live APOD is optional and requires appropriate credits. Pandas, scikit-learn, Streamlit, requests and Rasterio provide the core implementation."),
        ("Finance demonstration", "Generated chart from the actual notebook", ["Price trend and rolling mean", "Annualized rolling volatility", "Drawdown from the running peak", "No trading profitability claim"], "D76/outputs/finance_dashboard.png",
         "This generated chart shows the implemented finance calculations: price and moving average, rolling return volatility, and decline from the running peak. Dates are weekday simulation dates, not a verified exchange calendar. These are descriptive analytics and do not validate a trading strategy."),
        ("ML and EO demonstrations", "Generated output, not a browser screenshot", [f"House test RMSE: {rmse} arbitrary units", f"House test R²: {r2}", "Model chosen using training-fold RMSE", "EO uses a spatial holdout and buffer"], "D70/outputs/landcover_map.png",
         f"The house model is selected using training cross-validation, then evaluated on eighty held-out rows. The measured RMSE is {rmse} arbitrary units and R squared is {r2}. The optional land-cover map preserves georeferencing and uses spatially separated validation. These scores concern simulations."),
        ("Verified results and tests", "Read the execution report with the metrics", [test_summary.split(" (see")[0], "Offline NASA and one-row prediction dry run", "Mocked timeouts, HTTP errors and invalid inputs", "Missing-package checks are reported explicitly"], None,
         "The test report records the actual number of tests and failures shown here. Tests cover cleaning, returns, drawdown, model shapes, saved pipelines, invalid inputs, API failures and raster metadata. The execution report distinguishes successful notebook runs from missing-package skips and distinguishes headless checks from browser testing."),
        ("Limitations", "Local evidence has a defined scope", ["Synthetic data limits external validity", "No verified hosted deployment or live NASA fetch", "No production monitoring or load testing", "Personal learning assessment remains yours"], None,
         "The implementation has clear limits. It is not a production service, a validated financial tool or a real satellite classifier. Hosting and live NASA access have not been claimed. Synthetic scores cannot establish real-world performance, and generated material does not establish personal mastery."),
        ("Next goals and review", "Build evidence before stronger claims", ["Review every module and complete exercises", "Add licensed real data and defensible holdouts", "Add CI and review credentials before publishing", "Deploy manually and record a genuine URL"], None,
         "Next I will complete the independent exercises, replace one simulated dataset with licensed observations, and use a defensible holdout. I will review credentials, automate appropriate checks, and verify any eventual deployment personally. The immediate goal is an implementation I can explain independently and improve with evidence.")]
    folder = ROOT/"D78"; folder.mkdir(exist_ok=True)
    lines = ["# Day 78 - Presentation source and three-minute script", "",
             "10 slides. Target: approximately 18 seconds per slide, 180 seconds total. Rehearse and adjust the pace.",
             "All pictures are generated project charts, not browser screenshots. Missing images are explicitly labeled.",
             "The first-person next-goal script is a proposed script: replace it with your actual intentions before presenting.", ""]
    for i, (title, subtitle, bullets, image, notes) in enumerate(slides, 1):
        lines.extend([f"## Slide {i}: {title}", subtitle, "", *[f"- {b}" for b in bullets], ""])
        if image:
            lines.extend([f"![Generated chart](../{image})", ""])
        lines.extend(["Speaker script (about 18 seconds):", notes, ""])
    lines.extend(["## Independent practice", "1. Time a complete rehearsal and shorten wording to three minutes.",
                  "2. Explain one limitation without reading the script.", "",
                  "Summary: present the question, data, implementation, evidence and limitations in a clear sequence."])
    (folder/"day78_slides.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    return slides


def render_slide(slide, number, path):
    title, subtitle, bullets, image, _ = slide
    fig = plt.figure(figsize=(13.333, 7.5), facecolor="#0b1c30")
    fig.text(.055, .91, title, fontsize=30, color="white", weight="bold")
    fig.text(.055, .845, subtitle, fontsize=15, color="#63d3df")
    image_path = ROOT/image if image else None
    has_image = image_path is not None and image_path.exists()
    width, size = (38, 17) if has_image else (85, 20)
    y = .73
    for bullet in bullets:
        text = textwrap.fill(bullet, width=width)
        fig.text(.065, y, "• " + text, fontsize=size, color="#e4edf6", va="top", linespacing=1.5)
        y -= .11 + .04*text.count("\n")
    if has_image:
        ax = fig.add_axes((.49, .14, .47, .63), facecolor="white")
        ax.imshow(plt.imread(image_path)); ax.axis("off")
        fig.text(.51, .10, "Actual generated chart • synthetic data", fontsize=10, color="#adc4d8")
    elif image:
        fig.text(.065, .19, "Chart not yet generated: " + image, fontsize=12, color="#f6b665")
    fig.text(.055, .045, "PYTHON ROADMAP  |  LOCAL CAPSTONE", fontsize=10, color="#8ba6bf")
    fig.text(.945, .045, f"{number:02}/10", ha="right", fontsize=10, color="#8ba6bf")
    fig.savefig(path, dpi=110, facecolor=fig.get_facecolor()); plt.close(fig)


def make_pptx(slides, destination):
    previews = ROOT/"D78/outputs"; previews.mkdir(exist_ok=True)
    paths = []
    for i, slide in enumerate(slides, 1):
        path = previews/f"slide_{i:02}.png"; render_slide(slide, i, path); paths.append(path)
    try:
        from pptx import Presentation
        from pptx.util import Inches
        presentation = Presentation()
        presentation.slide_width = Inches(13.333); presentation.slide_height = Inches(7.5)
        for path, slide in zip(paths, slides):
            page = presentation.slides.add_slide(presentation.slide_layouts[6])
            page.shapes.add_picture(str(path), 0, 0, width=presentation.slide_width, height=presentation.slide_height)
            page.notes_slide.notes_text_frame.text = slide[4]
        presentation.save(destination)
        return "python-pptx; image-backed slides plus notes and editable Markdown"
    except ImportError:
        pass
    # Minimal standard Open XML package. Source Markdown and PNG previews remain editable/rebuildable.
    ns = "http://schemas.openxmlformats.org"
    rel_ns = ns+"/package/2006/relationships"
    pns = ns+"/presentationml/2006/main"
    ans = ns+"/drawingml/2006/main"
    rns = ns+"/officeDocument/2006/relationships"
    def xml(value):
        return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'+value
    def rels(items):
        return xml('<Relationships xmlns="'+rel_ns+'">'+''.join(
            f'<Relationship Id="{i}" Type="{rns}/{kind}" Target="{target}"/>' for i, kind, target in items)+'</Relationships>')
    group = '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        overrides = ''.join(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(1, 11))
        overrides += '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
        overrides += '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
        overrides += '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
        overrides += '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
        archive.writestr("[Content_Types].xml", xml('<Types xmlns="'+ns+'/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'+overrides+'</Types>'))
        archive.writestr("_rels/.rels", rels([("rId1", "officeDocument", "ppt/presentation.xml")]))
        ids = ''.join(f'<p:sldId id="{255+i}" r:id="rId{i+1}"/>' for i in range(1, 11))
        archive.writestr("ppt/presentation.xml", xml(f'<p:presentation xmlns:p="{pns}" xmlns:a="{ans}" xmlns:r="{rns}"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>{ids}</p:sldIdLst><p:sldSz cx="12192000" cy="6858000" type="screen16x9"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>'))
        archive.writestr("ppt/_rels/presentation.xml.rels", rels([("rId1", "slideMaster", "slideMasters/slideMaster1.xml")]+[(f"rId{i+1}", "slide", f"slides/slide{i}.xml") for i in range(1, 11)]))
        archive.writestr("ppt/slideMasters/slideMaster1.xml", xml(f'<p:sldMaster xmlns:p="{pns}" xmlns:a="{ans}" xmlns:r="{rns}"><p:cSld><p:spTree>{group}</p:spTree></p:cSld><p:clrMap accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" bg1="lt1" bg2="lt2" folHlink="folHlink" hlink="hlink" tx1="dk1" tx2="dk2"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>'))
        archive.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", rels([("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"), ("rId2", "theme", "../theme/theme1.xml")]))
        colors = {"dk1": "000000", "lt1": "FFFFFF", "dk2": "0B1C30", "lt2": "E4EDF6",
                  "accent1": "63D3DF", "accent2": "2471A3", "accent3": "229954", "accent4": "D4AC0D",
                  "accent5": "B03A2E", "accent6": "8BA6BF", "hlink": "63D3DF", "folHlink": "ADC4D8"}
        scheme = ''.join(f'<a:{name}><a:srgbClr val="{value}"/></a:{name}>' for name, value in colors.items())
        solid = '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
        lines = ''.join(f'<a:ln w="{w}">{solid}<a:prstDash val="solid"/></a:ln>' for w in [9525, 25400, 38100])
        archive.writestr("ppt/theme/theme1.xml", xml(f'<a:theme xmlns:a="{ans}" name="Roadmap"><a:themeElements><a:clrScheme name="Roadmap">{scheme}</a:clrScheme><a:fontScheme name="Roadmap"><a:majorFont><a:latin typeface="Arial"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Arial"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme><a:fmtScheme name="Roadmap"><a:fillStyleLst>{solid*3}</a:fillStyleLst><a:lnStyleLst>{lines}</a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst>{solid*3}</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>'))
        archive.writestr("ppt/slideLayouts/slideLayout1.xml", xml(f'<p:sldLayout xmlns:p="{pns}" xmlns:a="{ans}" xmlns:r="{rns}" type="blank" preserve="1"><p:cSld name="Blank"><p:spTree>{group}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'))
        archive.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", rels([("rId1", "slideMaster", "../slideMasters/slideMaster1.xml")]))
        for i, path in enumerate(paths, 1):
            archive.write(path, f"ppt/media/slide{i}.png")
            picture = f'<p:pic><p:nvPicPr><p:cNvPr id="2" name="Slide {i} generated preview" descr="{escape(slides[i-1][0])}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="rId2"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="12192000" cy="6858000"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
            archive.writestr(f"ppt/slides/slide{i}.xml", xml(f'<p:sld xmlns:p="{pns}" xmlns:a="{ans}" xmlns:r="{rns}"><p:cSld><p:spTree>{group}{picture}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'))
            archive.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", rels([("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"), ("rId2", "image", f"../media/slide{i}.png")]))
    return "standard OOXML fallback; image-backed slides, editable Markdown script, no embedded notes"


def validate_documents(pdf_paths, pptx):
    results = []
    native = read_json(REPORTS/"pdf_windows_checks.json", [])
    for path in pdf_paths:
        data = path.read_bytes()
        assert data.startswith(b"%PDF") and b"%%EOF" in data[-100:]
        item = {"path": path.relative_to(ROOT).as_posix(), "status": "structural checks passed", "bytes": len(data)}
        try:
            from pypdf import PdfReader
            reader = PdfReader(path)
            assert len(reader.pages) > 0
            item.update(pages=len(reader.pages), status="opened with pypdf parser")
        except ImportError:
            item["limitation"] = "pypdf unavailable; no independent parser/native viewer check"
        native_item = next((entry for entry in native if entry["path"] == item["path"]), None)
        if native_item:
            item.update(native_item)
            item["limitation"] = "Open/read the full document yourself for editorial review; pypdf is optional."
        results.append(item)
    with zipfile.ZipFile(pptx) as archive:
        assert archive.testzip() is None
        for name in archive.namelist():
            if name.endswith((".xml", ".rels")):
                ET.fromstring(archive.read(name))
        count = sum(bool(re.fullmatch(r"ppt/slides/slide\d+\.xml", name)) for name in archive.namelist())
        assert count == 10
        import posixpath
        for name in archive.namelist():
            if not name.endswith(".rels"):
                continue
            parent = posixpath.dirname(posixpath.dirname(name)) if name != "_rels/.rels" else ""
            for rel in ET.fromstring(archive.read(name)):
                if rel.get("TargetMode") != "External":
                    target = posixpath.normpath(posixpath.join(parent, rel.attrib["Target"]))
                    assert target in archive.namelist(), f"Missing relationship target: {target}"
    item = {"path": pptx.relative_to(ROOT).as_posix(), "slides": count, "status": "ZIP CRC and XML parsed successfully",
            "limitation": "Native PowerPoint/LibreOffice opening and visual inspection still require personal review"}
    try:
        from pptx import Presentation
        assert len(Presentation(pptx).slides) == 10
        item["status"] = "reopened with python-pptx; 10 slides"
    except ImportError:
        pass
    results.append(item)
    return results


def main():
    REPORTS.mkdir(exist_ok=True)
    metrics, tests = sources()
    pdfs, engines = [], {}
    for day, stem in [(74, "day74_case_study"), (80, "day80_reflection")]:
        source = ROOT/f"D{day}"/f"{stem}.md"
        destination = source.with_suffix(".pdf")
        engines[stem] = pdf_from_markdown(source, destination)
        pdfs.append(destination)
    slides = slides_source(metrics, tests)
    deck = ROOT/"D78/day78_slides.pptx"
    engines["slides"] = make_pptx(slides, deck)
    if os.name == "nt" and shutil.which("powershell.exe"):
        # -Command runs trusted local code without changing the host's script-file policy.
        native_script = (ROOT/"scripts/check_pdf_windows.ps1").read_text(encoding="utf-8")
        try:
            native_result = subprocess.run(["powershell.exe", "-NoProfile", "-Command", native_script],
                                           cwd=ROOT, capture_output=True, text=True, timeout=40)
            native_output = native_result.stdout+native_result.stderr
            if native_result.returncode:
                (REPORTS/"pdf_windows_checks.json").unlink(missing_ok=True)
        except subprocess.TimeoutExpired:
            native_output = "Optional native PDF parser check timed out; structural checks remain available."
            (REPORTS/"pdf_windows_checks.json").unlink(missing_ok=True)
        (REPORTS/"pdf_native_check_output.txt").write_text(native_output, encoding="utf-8")
    evidence = {"engines": engines, "validation": validate_documents(pdfs, deck),
                "visuals": "Actual generated charts with synthetic provenance; no screenshots or mockups claimed",
                "timestamp_utc": datetime.now(timezone.utc).isoformat()}
    (REPORTS/"document_checks.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
