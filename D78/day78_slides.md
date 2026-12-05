# Day 78 - Presentation source and three-minute script

10 slides. Target: approximately 18 seconds per slide, 180 seconds total. Rehearse and adjust the pace.
All pictures are generated project charts, not browser screenshots. Missing images are explicitly labeled.
The first-person next-goal script is a proposed script: replace it with your actual intentions before presenting.

## Slide 1: Space, Finance & AI
An 80-day Python roadmap capstone

- Independent astronomy, finance and ML labs
- Local, reproducible offline demonstrations
- Student portfolio implementation

Speaker script (about 18 seconds):
This is the Space, Finance and AI Analytics Dashboard, a local capstone for an eighty-day Python learning roadmap. The three subjects share a user interface, while their data and analysis remain independent. I will show the implementation and its measured limits.

## Slide 2: From foundations to integration
16 weeks · 80 practice days

- Weeks 1-6: Python, arrays, tables and charts
- Weeks 7-12: APIs, apps, EO, finance and astronomy
- Weeks 13-14: ML models, evaluation and explanations
- Weeks 15-16: apps, tests and portfolio materials

Speaker script (about 18 seconds):
The repository progresses from Python exercises through data analysis, APIs, Streamlit, geospatial work, finance, astronomy and Open MCT. The final section adds machine learning, explanations, an integrated app and tests. Artifact coverage is evidence of implementation; I assess my understanding separately.

## Slide 3: The problem and objectives
Make separate practice projects reproducible

- One place to demonstrate independent projects
- Readable modules and clear data provenance
- Input validation and safe API failures
- Offline operation without credentials

Speaker script (about 18 seconds):
The problem is making many separate scripts easy to demonstrate and review. The objectives are a small modular interface, explicit sources, validated inputs and useful behavior without network access. The app does not claim that astronomical events explain stock prices.

## Slide 4: Capstone architecture
Small modules with explicit responsibilities

- Streamlit selects an independent view
- Shared services own data and validation
- The full pipeline travels with the model

![Generated chart](../D76/outputs/architecture.png)

Speaker script (about 18 seconds):
The entry point selects NASA, finance, ML or optional EO. Small service functions handle data preparation, API access and model inference. Streamlit presentation and caching are kept separate from core calculations, which allows tests to call the important behavior directly.

## Slide 5: Data sources and technologies
Identify simulations before interpreting scores

- Day 46 synthetic KSE-100-style CSV
- Synthetic houses and four-band land cover
- Optional NASA APOD with per-image credits
- Pandas, scikit-learn, Streamlit and Rasterio

Speaker script (about 18 seconds):
The default finance series is generated Day 46 data, not actual exchange observations. House prices and land-cover signatures are also synthetic. Live APOD is optional and requires appropriate credits. Pandas, scikit-learn, Streamlit, requests and Rasterio provide the core implementation.

## Slide 6: Finance demonstration
Generated chart from the actual notebook

- Price trend and rolling mean
- Annualized rolling volatility
- Drawdown from the running peak
- No trading profitability claim

![Generated chart](../D76/outputs/finance_dashboard.png)

Speaker script (about 18 seconds):
This generated chart shows the implemented finance calculations: price and moving average, rolling return volatility, and decline from the running peak. Dates are weekday simulation dates, not a verified exchange calendar. These are descriptive analytics and do not validate a trading strategy.

## Slide 7: ML and EO demonstrations
Generated output, not a browser screenshot

- House test RMSE: 16,872 arbitrary units
- House test R²: 0.980
- Model chosen using training-fold RMSE
- EO uses a spatial holdout and buffer

![Generated chart](../D70/outputs/landcover_map.png)

Speaker script (about 18 seconds):
The house model is selected using training cross-validation, then evaluated on eighty held-out rows. The measured RMSE is 16,872 arbitrary units and R squared is 0.980. The optional land-cover map preserves georeferencing and uses spatially separated validation. These scores concern simulations.

## Slide 8: Verified results and tests
Read the execution report with the metrics

- 47 tests, 0 failures/errors
- Offline NASA and one-row prediction dry run
- Mocked timeouts, HTTP errors and invalid inputs
- Missing-package checks are reported explicitly

Speaker script (about 18 seconds):
The test report records the actual number of tests and failures shown here. Tests cover cleaning, returns, drawdown, model shapes, saved pipelines, invalid inputs, API failures and raster metadata. The execution report distinguishes successful notebook runs from missing-package skips and distinguishes headless checks from browser testing.

## Slide 9: Limitations
Local evidence has a defined scope

- Synthetic data limits external validity
- No verified hosted deployment or live NASA fetch
- No production monitoring or load testing
- Personal learning assessment remains yours

Speaker script (about 18 seconds):
The implementation has clear limits. It is not a production service, a validated financial tool or a real satellite classifier. Hosting and live NASA access have not been claimed. Synthetic scores cannot establish real-world performance, and generated material does not establish personal mastery.

## Slide 10: Next goals and review
Build evidence before stronger claims

- Review every module and complete exercises
- Add licensed real data and defensible holdouts
- Add CI and review credentials before publishing
- Deploy manually and record a genuine URL

Speaker script (about 18 seconds):
Next I will complete the independent exercises, replace one simulated dataset with licensed observations, and use a defensible holdout. I will review credentials, automate appropriate checks, and verify any eventual deployment personally. The immediate goal is an implementation I can explain independently and improve with evidence.

## Independent practice
1. Time a complete rehearsal and shorten wording to three minutes.
2. Explain one limitation without reading the script.

Summary: present the question, data, implementation, evidence and limitations in a clear sequence.
