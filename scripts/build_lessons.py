"""Generate readable notebook sources; execution is handled by verify_roadmap.py.

Run from any directory: python scripts/build_lessons.py
Existing notebooks are preserved unless --refresh is explicitly supplied.
"""
import argparse
import json
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": dedent(text).strip()}


def code(text):
    return {"cell_type": "code", "metadata": {}, "source": dedent(text).strip(),
            "execution_count": None, "outputs": []}


SETUP = '''
from pathlib import Path
import sys
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
try:
    from IPython.display import display
except ImportError:
    # Allows these plain-Python cells to run through the lightweight verifier too.
    def display(value):
        print(value.to_string() if hasattr(value, "to_string") else value)

# Discover the repository whether Jupyter starts here or in the root.
ROOT = next((p for p in [Path.cwd(), *Path.cwd().parents]
             if (p / "roadmap_utils").is_dir()), None)
if ROOT is None:
    raise FileNotFoundError("Open this notebook inside the roadmap repository.")
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from roadmap_utils.paths import output_dir
plt.rcParams.update({"figure.figsize": (8, 4), "axes.grid": True})
'''


def lesson(day, filename, title, overview, sections, exercises, summary, refresh=False):
    cells = [md(f"# Day {day} - {title}\n\n{overview}"),
             md("## Imports and reproducibility\nRun from top to bottom using the roadmap environment. "
                "All random generators use seed 42. Training preprocessing belongs inside a pipeline."),
             code(SETUP + f"\nOUT = output_dir({day})")]
    for explanation, source in sections:
        cells.extend([md(explanation), code(source)])
    cells.extend([md("## Independent practice\n\n" + "\n".join(f"{i}. {v}" for i, v in enumerate(exercises, 1))),
                  md("## Learning summary\n\n" + summary +
                     "\n\nReview: explain the inputs, preprocessing, evaluation split, plot and limitation "
                     "in your own words. Generated output is evidence of execution, not a claim of personal mastery.")])
    for i, cell in enumerate(cells):
        cell["id"] = f"day{day}-cell{i:02}"
    nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python (roadmap)",
          "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.13"}},
          "nbformat": 4, "nbformat_minor": 5}
    path = ROOT / f"D{day}" / filename
    path.parent.mkdir(exist_ok=True)
    if path.exists() and not refresh:
        print(f"Preserved {path.relative_to(ROOT)}")
        return
    path.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Created {path.relative_to(ROOT)}")


def build(refresh=False):
    def add(*args):
        lesson(*args, refresh=refresh)

    add(61, "day61_ml_intro.ipynb", "Introduction to machine learning",
        "AI is the broad field of machine intelligence. ML learns patterns from examples; deep learning "
        "is ML using multilayer neural networks. Supervised learning has labels (regression: a number; "
        "classification: a category). Unsupervised learning explores unlabeled structure, such as clusters. "
        "Features are inputs X; a label y is the target. This lesson predicts a synthetic numeric target.", [
        ("## Workflow diagram\nSplit before learning transformations. Validation guides model choices; "
         "the test set estimates performance after those choices are fixed.", '''
        fig, ax = plt.subplots(figsize=(11, 2.5))
        steps = ["Question + data", "Train / validation / test", "Pipeline + fit", "Validate choices", "Final test"]
        for i, text in enumerate(steps):
            ax.text(i, .5, text.replace(" / ", " /\\n"), ha="center", va="center", fontsize=9,
                    bbox={"boxstyle": "round,pad=.6", "facecolor": "#d6eaf8"})
            if i < 4:
                ax.annotate("", (i+.67, .5), (i+.33, .5), arrowprops={"arrowstyle": "->"})
        ax.set(xlim=(-.6, 4.6), ylim=(0, 1)); ax.axis("off")
        fig.savefig(OUT / "ml_workflow.png", bbox_inches="tight"); plt.show()
        '''),
        ("## Dataset preparation\nThe target is generated from study hours with random noise. "
         "It describes no actual student's performance.", '''
        from sklearn.model_selection import train_test_split
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import mean_squared_error
        rng = np.random.default_rng(42)
        X = pd.DataFrame({"study_hours": rng.uniform(0, 10, 180)})
        y = 30 + 5*X.study_hours + rng.normal(0, 5, len(X))
        X_trainval, X_test, y_trainval, y_test = train_test_split(X, y, test_size=.2, random_state=42)
        X_train, X_val, y_train, y_val = train_test_split(X_trainval, y_trainval, test_size=.25, random_state=42)
        display(X.head())
        print("Train, validation, test:", len(X_train), len(X_val), len(X_test))
        '''),
        ("## Implementation\nA pipeline fits the scaler using training rows and passes transformed values "
         "to the estimator. The same transformations are used at prediction time.", '''
        pipeline = make_pipeline(StandardScaler(), LinearRegression())
        pipeline.fit(X_train, y_train)
        validation_rmse = np.sqrt(mean_squared_error(y_val, pipeline.predict(X_val)))
        print(f"Validation RMSE: {validation_rmse:.2f}")
        # No alternatives are tuned here; refit the fixed pipeline on train + validation.
        pipeline.fit(X_trainval, y_trainval)
        test_pred = pipeline.predict(X_test)
        print(f"Final test RMSE: {np.sqrt(mean_squared_error(y_test, test_pred)):.2f}")
        assert len(test_pred) == len(y_test)
        '''),
        ("## Results and visualization\nThe test scatter checks whether the learned relationship follows "
         "the simulated trend. Noise prevents exact predictions.", '''
        fig, ax = plt.subplots()
        ax.scatter(X_test.study_hours, y_test, label="Held-out labels")
        order = np.argsort(X_test.study_hours.to_numpy())
        ax.plot(X_test.study_hours.iloc[order], test_pred[order], color="orange", label="Predictions")
        ax.set(xlabel="Study hours (synthetic)", ylabel="Toy score", title="Supervised regression")
        ax.legend(); fig.savefig(OUT / "toy_regression.png", bbox_inches="tight"); plt.show()
        ''')], ["Create a separate two-cluster unlabeled dataset and plot it; explain why there is no y.",
                 "Repeat the split with a 30% test fraction and print the three row counts."],
        "ML generalization means predicting unseen examples. Distinguish training, validation and test roles; "
        "a pipeline keeps learned transformations attached to the estimator.")

    add(62, "day62_linreg.ipynb", "Linear regression",
        "Predict synthetic house prices from area, bedrooms and age. Prices use arbitrary currency units, "
        "not a Pakistani property dataset. Linear regression estimates an additive relationship.", [
        ("## Imports and dataset preparation\nKeep 20% of houses out of fitting.", '''
        from roadmap_utils.data import house_data
        from sklearn.linear_model import LinearRegression
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_squared_error, r2_score
        X, y = house_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
        display(X.describe()); display(y.head())
        '''),
        ("## Fit and predict\nCoefficients describe the fitted price change per unit of a feature, holding "
         "the other included features fixed. The intercept is the fitted value when all features are zero, "
         "which can be outside the observed data range.", '''
        model = LinearRegression().fit(X_train, y_train)
        predicted = model.predict(X_test)
        display(pd.Series(model.coef_, index=X.columns, name="coefficient"))
        print("Intercept:", model.intercept_)
        mse = mean_squared_error(y_test, predicted)
        metrics = {"MSE": float(mse), "RMSE": float(np.sqrt(mse)), "R2": float(r2_score(y_test, predicted))}
        display(pd.Series(metrics)); (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
        assert predicted.shape == y_test.shape and np.isfinite(predicted).all()
        '''),
        ("## Results and diagnostics\nMSE squares errors; RMSE returns to price units. R² compares with "
         "predicting the test mean and can be negative. Residuals are actual minus predicted.", '''
        fig, axes = plt.subplots(1, 2, figsize=(11, 4))
        axes[0].scatter(y_test, predicted, alpha=.7)
        lo, hi = y_test.min(), y_test.max(); axes[0].plot([lo, hi], [lo, hi], "k--")
        axes[0].set(xlabel="Actual price", ylabel="Predicted price", title="Actual vs predicted")
        axes[1].scatter(predicted, y_test-predicted, alpha=.7); axes[1].axhline(0, color="black")
        axes[1].set(xlabel="Predicted price", ylabel="Residual", title="Residual diagnostics")
        fig.tight_layout(); fig.savefig(OUT / "regression_diagnostics.png"); plt.show()
        ''')], ["Fit a model using only area and compare its held-out RMSE with this fixed split.",
                 "Compute mean absolute error and explain why its units match RMSE."],
        "fit learns coefficients; predict applies them to new feature rows. Residual plots reveal patterns "
        "that a single average error can hide. Synthetic results do not validate real property prices.")

    add(63, "day63_logreg.ipynb", "Logistic regression and thresholds",
        "This is a clearly labeled SYNTHETIC Titanic-style survival lesson. No historical passenger data "
        "is downloaded or claimed. Logistic regression maps a linear score to a class probability.", [
        ("## Dataset preparation\nSplit into training, validation and test before imputing missing values. "
         "The synthetic labels are sampled probabilities, not a deterministic rule.", '''
        from roadmap_utils.data import titanic_style
        from sklearn.model_selection import train_test_split
        from sklearn.compose import ColumnTransformer
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import OneHotEncoder, StandardScaler
        from sklearn.impute import SimpleImputer
        from sklearn.linear_model import LogisticRegression
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, ConfusionMatrixDisplay
        df = titanic_style(); df.to_csv(OUT / "synthetic_titanic_style.csv", index=False)
        X, y = df.drop(columns="survived"), df.survived
        X_tv, X_test, y_tv, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        X_train, X_val, y_train, y_val = train_test_split(X_tv, y_tv, test_size=.25, stratify=y_tv, random_state=42)
        display(df.head()); display(df.isna().sum())
        '''),
        ("## Cleaning, encoding and fitting\nMedian imputation and scaling handle numeric inputs. "
         "Most-frequent imputation and one-hot encoding handle categories; unknown categories are ignored.", '''
        numeric = ["age", "fare", "pclass"]
        categorical = ["sex", "embarked"]
        prep = ColumnTransformer([
            ("numeric", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numeric),
            ("category", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), categorical)])
        model = make_pipeline(prep, LogisticRegression(max_iter=1000, random_state=42))
        model.fit(X_train, y_train)
        probability = model.predict_proba(X_val)[:, 1]
        rows = []
        for threshold in [.3, .5, .7]:
            pred = (probability >= threshold).astype(int)
            rows.append({"threshold": threshold, "accuracy": accuracy_score(y_val, pred),
                         "precision": precision_score(y_val, pred, zero_division=0),
                         "recall": recall_score(y_val, pred, zero_division=0), "f1": f1_score(y_val, pred)})
        thresholds = pd.DataFrame(rows); display(thresholds)
        # Select threshold on validation F1, never on the final test labels.
        chosen = float(thresholds.sort_values("f1", ascending=False).iloc[0].threshold)
        thresholds.to_csv(OUT / "validation_thresholds.csv", index=False)
        '''),
        ("## Final results and verification\nLowering the threshold generally increases recall and false "
         "positives. A probability is a model estimate, not certainty or a causal explanation.", '''
        model.fit(X_tv, y_tv)
        test_probability = model.predict_proba(X_test)[:, 1]
        test_prediction = (test_probability >= chosen).astype(int)
        print("Validation-selected threshold:", chosen)
        print(classification_report(y_test, test_prediction, zero_division=0))
        assert np.all((test_probability >= 0) & (test_probability <= 1))
        fig, axes = plt.subplots(1, 2, figsize=(11, 4))
        thresholds.set_index("threshold")[["precision", "recall", "f1"]].plot(ax=axes[0], marker="o")
        ConfusionMatrixDisplay.from_predictions(y_test, test_prediction, ax=axes[1], colorbar=False)
        axes[0].set_title("Validation threshold tradeoffs")
        fig.tight_layout(); fig.savefig(OUT / "thresholds_confusion.png"); plt.show()
        ''')], ["Change only the numeric imputation strategy to mean and rerun the fixed workflow.",
                 "On validation data, count false negatives at thresholds 0.3 and 0.7."],
        "Logistic regression is a classifier despite its name. Imputation and encoding must learn only "
        "from training rows; validation selects a threshold and the final test estimates its performance.")

    add(64, "day64_knn.ipynb", "K-nearest neighbors on Iris",
        "KNN predicts a class using nearby training samples. Euclidean distance is the square root of "
        "the sum of squared feature differences. Large-scale features can dominate that distance, so scale "
        "inside the pipeline. Iris is a real built-in botanical dataset; source details are in DATA_SOURCES.md.", [
        ("## Dataset preparation and imports", '''
        from sklearn.datasets import load_iris
        from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
        from sklearn.neighbors import KNeighborsClassifier
        from sklearn.preprocessing import StandardScaler
        from sklearn.pipeline import make_pipeline
        from sklearn.metrics import classification_report, ConfusionMatrixDisplay
        iris = load_iris(as_frame=True); X, y = iris.data, iris.target
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        display(X.head()); print("Example distance:", np.linalg.norm(X.iloc[0]-X.iloc[1]))
        '''),
        ("## Cross-validation and K selection\nCompare K=3, 5, 10 on identical stratified training folds. "
         "The scaler is refitted within each fold.", '''
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        rows = []
        for k in [3, 5, 10]:
            pipeline = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
            scores = cross_val_score(pipeline, X_train, y_train, cv=cv, scoring="accuracy")
            rows.append({"K": k, "cv_accuracy": scores.mean(), "cv_std": scores.std()})
        comparison = pd.DataFrame(rows); display(comparison)
        best_k = int(comparison.sort_values("cv_accuracy", ascending=False).iloc[0].K)
        model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=best_k)).fit(X_train, y_train)
        pred = model.predict(X_test); print(classification_report(y_test, pred, target_names=iris.target_names))
        comparison.to_csv(OUT / "knn_cv.csv", index=False)
        assert pred.shape == y_test.shape
        '''),
        ("## Results and visualization\nA small K can fit noise; a large K can blur class boundaries. "
         "The scatter shows only two of the four features used by the model.", '''
        fig, axes = plt.subplots(1, 3, figsize=(14, 4))
        axes[0].scatter(X.iloc[:, 2], X.iloc[:, 3], c=y, cmap="viridis")
        axes[0].set(xlabel=X.columns[2], ylabel=X.columns[3], title="Iris features")
        axes[1].errorbar(comparison.K, comparison.cv_accuracy, yerr=comparison.cv_std, marker="o")
        axes[1].set(xlabel="K", ylabel="CV accuracy", title="Training-fold selection")
        ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=iris.target_names,
                                               ax=axes[2], colorbar=False)
        fig.tight_layout(); fig.savefig(OUT / "knn_results.png"); plt.show()
        ''')], ["Calculate Euclidean distance between two standardized rows by hand using NumPy.",
                 "Compare distance-weighted KNN with uniform weighting using training cross-validation."],
        "Scaling changes the meaning of distance. Select K on training folds; inspect the held-out confusion "
        "matrix to see which species are confused.")

    add(65, "day65_eval_tune.ipynb", "Evaluation and hyperparameter tuning",
        "Compare classifiers on the same synthetic binary dataset. Bias is error from restrictive assumptions; "
        "variance is sensitivity to the training sample. An overly simple model can underfit; a highly flexible "
        "model can overfit. Cross-validation estimates how choices generalize.", [
        ("## Consistent dataset and held-out test split", '''
        from sklearn.datasets import make_classification
        from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV, cross_val_score
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import LogisticRegression
        from sklearn.neighbors import KNeighborsClassifier
        from sklearn.tree import DecisionTreeClassifier
        from sklearn.metrics import accuracy_score
        X, y = make_classification(n_samples=650, n_features=8, n_informative=5, flip_y=.08, random_state=42)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        candidates = {
            "Logistic": (make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)), {"logisticregression__C": [.1, 1, 10]}),
            "KNN": (make_pipeline(StandardScaler(), KNeighborsClassifier()), {"kneighborsclassifier__n_neighbors": [3, 5, 10]}),
            "Tree": (DecisionTreeClassifier(random_state=42), {"max_depth": [1, 3, 6, None]})}
        print("Training shape:", X_train.shape, "Test shape:", X_test.shape)
        '''),
        ("## GridSearchCV and comparison\nA hyperparameter is configured before fitting, unlike a learned "
         "coefficient. GridSearchCV searches on training folds only. Search scores are optimistic after selection; "
         "the untouched test provides the final estimate.", '''
        rows, searches = [], {}
        for name, (estimator, grid) in candidates.items():
            baseline = cross_val_score(estimator, X_train, y_train, cv=cv, scoring="accuracy")
            search = GridSearchCV(estimator, grid, cv=cv, scoring="accuracy", n_jobs=1, return_train_score=True)
            search.fit(X_train, y_train); searches[name] = search
            rows.append({"model": name, "baseline_cv": baseline.mean(), "tuned_cv": search.best_score_,
                         "best_params": str(search.best_params_)})
        comparison = pd.DataFrame(rows).sort_values("tuned_cv", ascending=False)
        display(comparison); comparison.to_csv(OUT / "model_comparison.csv", index=False)
        winner = comparison.iloc[0].model
        pred = searches[winner].predict(X_test)
        print("CV-selected model:", winner, "Final test accuracy:", accuracy_score(y_test, pred))
        assert pred.shape == y_test.shape
        '''),
        ("## Bias and variance visualization\nTraining accuracy can rise while validation accuracy falls. "
         "Use this diagnostic to explain underfitting and overfitting without looking at test scores.", '''
        depths = [1, 2, 3, 6, 10, 20]
        train_scores, validation_scores = [], []
        for depth in depths:
            tree = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(X_train, y_train)
            train_scores.append(tree.score(X_train, y_train))
            validation_scores.append(cross_val_score(tree, X_train, y_train, cv=cv).mean())
        fig, ax = plt.subplots()
        ax.plot(depths, train_scores, "o-", label="Training")
        ax.plot(depths, validation_scores, "o-", label="Cross-validation")
        ax.set(xlabel="Maximum tree depth", ylabel="Accuracy", title="Model complexity")
        ax.legend(); fig.savefig(OUT / "bias_variance.png", bbox_inches="tight"); plt.show()
        ''')], ["Add a DummyClassifier to quantify a simple baseline with the same folds.",
                 "Use balanced_accuracy as the GridSearchCV scoring metric and compare selected parameters."],
        "Compare models using identical splits. Tune using training CV, lock choices, and evaluate the final "
        "test once. More complexity does not guarantee better generalization.")

    add(66, "day66_trees.ipynb", "Decision trees and random forests",
        "Predict subscription to a bank product using SYNTHETIC customer records. This is not credit scoring "
        "and is not a validated financial decision system. Trees split observations to reduce class impurity; "
        "forests average many randomized trees to reduce variance.", [
        ("## Dataset preparation\nGini impurity measures label mixing; entropy is an alternative criterion. "
         "max_depth limits tree complexity, while n_estimators sets the number of forest trees.", '''
        import joblib
        from roadmap_utils.data import bank_data
        from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
        from sklearn.tree import DecisionTreeClassifier, plot_tree
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import accuracy_score, classification_report
        X, y = bank_data(); pd.concat([X, y], axis=1).to_csv(OUT / "synthetic_bank.csv", index=False)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        models = {"Tree depth 3": DecisionTreeClassifier(max_depth=3, criterion="gini", random_state=42),
                  "Unrestricted tree": DecisionTreeClassifier(random_state=42),
                  "Random forest": RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42, n_jobs=1)}
        display(X.head())
        '''),
        ("## Consistent comparison and verification\nTraining scores expose memorization; stratified CV "
         "is used for comparison. The final test is evaluated for the selected model only.", '''
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        rows = []
        for name, model in models.items():
            score = cross_val_score(model, X_train, y_train, cv=cv, scoring="roc_auc")
            model.fit(X_train, y_train)
            rows.append({"model": name, "train_accuracy": model.score(X_train, y_train),
                         "cv_auc": score.mean(), "cv_std": score.std()})
        comparison = pd.DataFrame(rows).sort_values("cv_auc", ascending=False); display(comparison)
        selected = comparison.iloc[0].model
        print("Selected:", selected); print(classification_report(y_test, models[selected].predict(X_test)))
        # Preserve the fitted forest specifically for the Day 68 explanation exercise.
        folder = OUT / "models"; folder.mkdir(exist_ok=True)
        joblib.dump({"model": models["Random forest"], "features": list(X.columns)}, folder / "bank_forest.joblib")
        comparison.to_csv(OUT / "trees_comparison.csv", index=False)
        '''),
        ("## Tree and feature importance\nImpurity importance describes split usage and can favor "
         "continuous features. It is model-specific and does not establish causation.", '''
        fig, ax = plt.subplots(figsize=(15, 6))
        plot_tree(models["Tree depth 3"], feature_names=list(X.columns), class_names=["No", "Yes"],
                  filled=True, rounded=True, fontsize=8, ax=ax)
        fig.savefig(OUT / "decision_tree.png", bbox_inches="tight"); plt.show()
        importance = pd.Series(models["Random forest"].feature_importances_, index=X.columns).sort_values()
        fig, ax = plt.subplots(); importance.plot.barh(ax=ax)
        ax.set(xlabel="Impurity importance", title="Synthetic bank forest")
        fig.tight_layout(); fig.savefig(OUT / "feature_importance.png"); plt.show()
        assert np.isclose(importance.sum(), 1)
        ''')], ["Compare entropy and gini using the same training folds.",
                 "Compare 30 and 150 trees with fixed depth and report CV variability."],
        "Deep trees can memorize; forests reduce variance through averaging. Feature importance explains "
        "the fitted model on the simulated distribution, not real bank customer behavior.")

    add(67, "day67_xgboost.ipynb", "XGBoost customer churn",
        "Use SYNTHETIC customer churn records. Boosting builds successive trees to improve the current "
        "ensemble's loss. Random forests train randomized trees in parallel rather than correcting a "
        "sequence. This exercise does not establish accuracy for a real business.", [
        ("## Imports and dataset preparation", '''
        from xgboost import XGBClassifier
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
        from sklearn.metrics import classification_report, roc_auc_score, ConfusionMatrixDisplay
        from roadmap_utils.data import churn_data
        X, y = churn_data(); pd.concat([X, y], axis=1).to_csv(OUT / "synthetic_churn.csv", index=False)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        display(X.head()); print(y.value_counts(normalize=True))
        '''),
        ("## Fit and compare\nlearning_rate shrinks each boosting step; n_estimators is the number "
         "of boosting rounds; max_depth limits tree complexity. Both estimators use identical CV splits "
         "and metrics. The test is kept separate from the comparison.", '''
        models = {"XGBoost": XGBClassifier(n_estimators=100, learning_rate=.07, max_depth=3,
                                          objective="binary:logistic", eval_metric="logloss", random_state=42, n_jobs=1),
                  "Random forest": RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42, n_jobs=1)}
        rows = []
        for name, model in models.items():
            scores = cross_validate(model, X_train, y_train, cv=cv, scoring={"auc": "roc_auc", "f1": "f1"})
            rows.append({"model": name, "cv_auc": scores["test_auc"].mean(),
                         "cv_auc_std": scores["test_auc"].std(), "cv_f1": scores["test_f1"].mean()})
        comparison = pd.DataFrame(rows).sort_values("cv_auc", ascending=False); display(comparison)
        name = comparison.iloc[0].model; winner = models[name].fit(X_train, y_train)
        pred = winner.predict(X_test)
        print("Selected:", name, "Test ROC-AUC:", roc_auc_score(y_test, winner.predict_proba(X_test)[:, 1]))
        print(classification_report(y_test, pred, zero_division=0))
        comparison.to_csv(OUT / "churn_comparison.csv", index=False)
        '''),
        ("## Results and verification", '''
        fig, axes = plt.subplots(1, 2, figsize=(11, 4))
        comparison.set_index("model")[["cv_auc", "cv_f1"]].plot.bar(ax=axes[0], rot=0)
        ConfusionMatrixDisplay.from_predictions(y_test, pred, ax=axes[1], colorbar=False)
        axes[0].set_title("Training cross-validation")
        fig.tight_layout(); fig.savefig(OUT / "churn_results.png"); plt.show()
        assert len(pred) == len(y_test)
        ''')], ["Compare learning_rate 0.03 and 0.15 using training CV, keeping other settings fixed.",
                 "Add a majority-class baseline and explain why accuracy alone may mislead."],
        "Boosting corrects errors sequentially. Compare algorithms with consistent data, folds and metrics, "
        "and do not select a model from test results.")

    add(68, "day68_shap.ipynb", "Feature importance and SHAP",
        "Explain the Day 66 random forest, reusing its local artifact when available. A standalone run "
        "recreates the identical forest from synthetic bank data. SHAP assigns model-output contributions "
        "relative to a baseline under a chosen dependence assumption; these are not causal effects.", [
        ("## Prepare the same data and trained tree model", '''
        import joblib
        import shap
        from sklearn.model_selection import train_test_split
        from sklearn.ensemble import RandomForestClassifier
        from roadmap_utils.data import bank_data
        X, y = bank_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        artifact = ROOT / "D66/outputs/models/bank_forest.joblib"
        if artifact.exists():
            # Trusted artifact made by this repository, never an uploaded pickle.
            saved = joblib.load(artifact)
            assert saved["features"] == list(X.columns)
            model = saved["model"]
            print("Reused Day 66 forest.")
        else:
            model = RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42, n_jobs=1).fit(X_train, y_train)
            print("Recreated Day 66 forest for standalone execution.")
        display(pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False))
        '''),
        ("## TreeExplainer and positive-class contributions\nFor this random forest, SHAP explains class "
         "probability. Binary classifier explanations can include an output axis, so select class 1 explicitly. "
         "The background sample is drawn only from training data.", '''
        sample = X_test.iloc[:60]
        explainer = shap.TreeExplainer(model, data=X_train.sample(80, random_state=42),
                                      feature_perturbation="interventional", model_output="probability")
        raw = explainer(sample, check_additivity=False)
        explanation = raw[:, :, 1] if raw.values.ndim == 3 else raw
        reconstructed = explanation.base_values + explanation.values.sum(axis=1)
        positive_probability = model.predict_proba(sample)[:, 1]
        assert np.allclose(reconstructed, positive_probability, atol=1e-5)
        print("First baseline, SHAP sum, probability:", explanation.base_values[0],
              explanation.values[0].sum(), positive_probability[0])
        display(pd.Series(np.abs(explanation.values).mean(axis=0), index=X.columns,
                          name="mean absolute SHAP").sort_values(ascending=False))
        '''),
        ("## Global and individual visualizations\nThe summary shows magnitude and direction across held-out "
         "examples. A waterfall explains one prediction. Correlated features, confounding and the synthetic "
         "data-generating process limit interpretation; importance does not establish causation.", '''
        shap.summary_plot(explanation.values, sample, show=False)
        plt.title("Synthetic bank: positive-class SHAP summary")
        plt.savefig(OUT / "shap_summary.png", bbox_inches="tight"); plt.show(); plt.close("all")
        shap.plots.waterfall(explanation[0], show=False)
        plt.savefig(OUT / "shap_individual.png", bbox_inches="tight"); plt.show(); plt.close("all")
        pd.DataFrame(explanation.values, columns=X.columns).to_csv(OUT / "shap_values.csv", index=False)
        ''')], ["Explain a different held-out customer and verify baseline plus contributions equals probability.",
                 "Compare rankings from impurity importance and mean absolute SHAP; explain a difference."],
        "Global importance summarizes many predictions; local SHAP describes one. Explanations depend on "
        "the model, background distribution and dependence assumptions, not an intervention on the world.")

    add(69, "day69_cv_metrics.ipynb", "Cross-validation and classification metrics",
        "Use one imbalanced synthetic dataset to compare accuracy, precision, recall, F1, ROC-AUC and "
        "average precision. Precision concerns predicted positives; recall concerns actual positives. "
        "F1 is their harmonic mean. ROC curves compare true- and false-positive rates over thresholds; "
        "precision-recall curves reveal performance when positives are uncommon.", [
        ("## Data, imports and fold strategies", '''
        from sklearn.datasets import make_classification
        from sklearn.model_selection import train_test_split, KFold, StratifiedKFold, cross_val_score, cross_validate
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import LogisticRegression
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.dummy import DummyClassifier
        from sklearn.metrics import RocCurveDisplay, PrecisionRecallDisplay
        X, y = make_classification(n_samples=750, n_features=10, n_informative=5, weights=[.8, .2], random_state=42)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
        ordinary = KFold(n_splits=5, shuffle=True, random_state=42)
        stratified = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        logistic = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
        for name, splitter in [("K-fold", ordinary), ("Stratified", stratified)]:
            scores = cross_val_score(logistic, X_train, y_train, cv=splitter, scoring="roc_auc")
            fractions = [float(y_train[val].mean()) for _, val in splitter.split(X_train, y_train)]
            print(name, "AUC:", scores.round(3), "positive fractions:", np.round(fractions, 3))
        '''),
        ("## Compare models on identical stratified folds\nStratification preserves approximate label ratios. "
         "It does not fix temporal or spatial leakage. Average precision summarizes the precision-recall "
         "curve; it is not the same calculation as trapezoidal PR area.", '''
        models = {"Dummy": DummyClassifier(strategy="prior"), "Logistic": logistic,
                  "Forest": RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42, n_jobs=1)}
        scoring = ["accuracy", "precision", "recall", "f1", "roc_auc", "average_precision"]
        rows = []
        for name, model in models.items():
            results = cross_validate(model, X_train, y_train, cv=stratified, scoring=scoring)
            rows.append({"model": name, **{metric: results["test_"+metric].mean() for metric in scoring}})
        comparison = pd.DataFrame(rows).set_index("model"); display(comparison)
        comparison.to_csv(OUT / "metrics_comparison.csv")
        selected = comparison.average_precision.idxmax()
        print("Selected by training-CV average precision:", selected)
        '''),
        ("## Final test curves\nThe model choice is fixed before plotting these held-out curves. "
         "Curves for all candidates are a final comparison, not a new selection step.", '''
        fig, axes = plt.subplots(1, 2, figsize=(11, 4))
        for name, model in models.items():
            model.fit(X_train, y_train)
            RocCurveDisplay.from_estimator(model, X_test, y_test, ax=axes[0], name=name)
            PrecisionRecallDisplay.from_estimator(model, X_test, y_test, ax=axes[1], name=name)
        axes[0].plot([0, 1], [0, 1], "k--")
        axes[1].axhline(y_test.mean(), color="gray", linestyle="--", label="Prevalence")
        axes[0].set_title("Held-out ROC"); axes[1].set_title("Held-out precision-recall")
        axes[1].legend(); fig.tight_layout(); fig.savefig(OUT / "roc_pr_curves.png"); plt.show()
        assert set(np.unique(y_test)) == {0, 1}
        ''')], ["Compute precision and recall manually from a confusion matrix for the selected model.",
                 "Regenerate a separate dataset with 5% positives and compare accuracy with average precision."],
        "Use metrics that match the task and compare on shared splits. Strong accuracy can coexist with "
        "poor minority-class recall. Report variance and prevalence alongside aggregate scores.")

    add(70, "day70_eo_ml.ipynb", "Earth Observation land-cover classification",
        "EDUCATIONAL SIMULATION: the four-band GeoTIFF and labels are generated, not satellite imagery. "
        "Classes are water, vegetation, urban and bare soil. Bands approximate blue, green, red and near "
        "infrared reflectance. A CRS locates coordinates; an affine transform maps rows/columns to coordinates.", [
        ("## Imports and georeferenced dataset preparation\nNo local raster has matching four-class labels, "
         "so use a reproducible simulation rather than inventing ground truth for earlier Lahore rasters.", '''
        import rasterio
        from matplotlib.colors import ListedColormap, BoundaryNorm
        from matplotlib.patches import Patch
        from roadmap_utils.eo import create_raster, classify_raster, CLASSES, COLORS
        image_path, label_path = create_raster()
        with rasterio.open(image_path) as src:
            bands = src.read(masked=True)
            print("Profile:", src.profile)
            print("Bands:", src.descriptions, "Bounds:", src.bounds)
        print("Band/row/column shape:", bands.shape)
        '''),
        ("## Prepare pixels and labels\nA masked read handles NoData. Move the band axis last, then flatten "
         "to (pixels, bands). Exclude missing pixels and labels. The northern 28 rows train the model; "
         "rows 28-35 form a buffer; southern rows 36-63 validate. Each region contains all four classes. "
         "Inspect roadmap_utils/eo.py for the full RandomForest fit, prediction and GeoTIFF export.", '''
        result = classify_raster(image_path, label_path)
        flat_pixels = np.moveaxis(bands.filled(np.nan), 0, -1).reshape(-1, bands.shape[0])
        valid_pixels = np.isfinite(flat_pixels).all(axis=1)
        print("Flattened:", flat_pixels.shape, "Valid:", valid_pixels.sum())
        print("Train pixels:", result["train_pixels"], "Spatial validation pixels:", result["validation_pixels"])
        print("Spatial validation accuracy:", result["accuracy"])
        display(pd.DataFrame(result["report"]).T)
        (OUT / "eo_metrics.json").write_text(json.dumps({k: result[k] for k in
            ["accuracy", "train_pixels", "validation_pixels", "metadata"]}, indent=2))
        '''),
        ("## Reconstruct, visualize and verify\nPredictions are reshaped to the original grid, while NoData "
         "remains class 0. Reuse CRS, transform, width and height when exporting the one-band class raster. "
         "Clear synthetic signatures can produce very high scores; this does not estimate real satellite accuracy.", '''
        cmap = ListedColormap(["#eeeeee"] + COLORS)
        norm = BoundaryNorm(np.arange(-.5, 5.5, 1), cmap.N)
        fig, axes = plt.subplots(1, 3, figsize=(14, 4))
        rgb = np.moveaxis(bands[[2, 1, 0]].filled(0), 0, -1)
        axes[0].imshow(np.clip(rgb*2, 0, 1)); axes[0].set_title("Synthetic RGB")
        axes[1].imshow(result["labels"], cmap=cmap, norm=norm); axes[1].set_title("Synthetic labels")
        axes[2].imshow(result["map"], cmap=cmap, norm=norm); axes[2].set_title("Predicted land cover")
        for ax in axes:
            ax.axhline(27.5, color="white", linestyle="--"); ax.axhline(35.5, color="white", linestyle=":")
            ax.set(xlabel="Pixel column", ylabel="Pixel row")
        fig.legend(handles=[Patch(color=c, label=name) for c, name in zip(COLORS, CLASSES.values())],
                   loc="lower center", ncol=4)
        fig.tight_layout(rect=(0, .1, 1, 1)); fig.savefig(OUT / "landcover_map.png"); plt.show()
        with rasterio.open(OUT / "classified_landcover.tif") as exported, rasterio.open(image_path) as original:
            assert exported.shape == original.shape and exported.crs == original.crs
            assert exported.transform == original.transform and exported.nodata == 0
            assert set(np.unique(exported.read(1))) <= {0, 1, 2, 3, 4}
        assert (result["map"][:3, :3] == 0).all()
        ''')], ["Increase spectral noise in a separate copy and compare spatial validation confusion matrices.",
                 "Calculate per-class pixel counts and area using the 30 m projected pixel size."],
        "Raster ML maps spectral vectors to labels and reshapes predictions to a georeferenced grid. "
        "NoData masking, grid alignment and spatial holdouts are essential. Real EO needs sensor metadata, "
        "independent ground truth and region/time-separated evaluation.")

    add(76, "day76_capstone.ipynb", "Space, Finance & AI Analytics Dashboard",
        "Integrate independent NASA, PSX-style finance and ML modules through a small Streamlit app. "
        "There is no proposed causal relationship between astronomy and stock prices. All demonstration "
        "datasets below are synthetic; NASA can optionally be queried live with your own key.", [
        ("## Architecture and reusable modules\nEach component has a separate responsibility: NASA handles "
         "bounded HTTP requests, finance validates CSVs and computes statistics, ML owns preprocessing "
         "and model artifacts, and Streamlit presents results.", '''
        from roadmap_utils.nasa import get_apod
        from roadmap_utils.finance import load_prices, price_features
        from roadmap_utils.ml import train_house, predict_house
        from sklearn.inspection import permutation_importance
        fig, ax = plt.subplots(figsize=(10, 3))
        names = ["NASA API / offline", "PSX CSV", "Synthetic ML data", "Day 70 map"]
        for i, name in enumerate(names):
            ax.text(i, 1, name, ha="center", bbox={"facecolor": "#d6eaf8", "boxstyle": "round"})
            ax.annotate("", (1.5, .25), (i, .88), arrowprops={"arrowstyle": "->"})
        ax.text(1.5, .1, "Independent service modules -> Streamlit dashboard", ha="center")
        ax.set(xlim=(-.6, 3.6), ylim=(-.2, 1.3)); ax.axis("off")
        fig.savefig(OUT / "architecture.png", bbox_inches="tight"); plt.show()
        '''),
        ("## Offline data preparation and analysis\nReuse the existing Day 46 CSV with its actual provenance: "
         "a synthetic geometric random walk with weekday dates, not verified PSX trading sessions. "
         "Moving averages summarize price levels; returns measure relative changes; drawdown measures "
         "decline from the running peak. Volatility uses a stated 252-observation annualization assumption.", '''
        apod = get_apod("2024-01-01", offline=True)
        print(apod["title"], apod["source"])
        prices = price_features(load_prices())
        display(prices.head()); print("Finance rows:", len(prices))
        fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
        axes[0].plot(prices.Date, prices.Close, label="Synthetic close")
        axes[0].plot(prices.Date, prices.moving_average, label="20-observation average"); axes[0].legend()
        axes[1].plot(prices.Date, prices.rolling_volatility); axes[1].set_ylabel("Annualized volatility")
        axes[2].fill_between(prices.Date, prices.drawdown, 0, alpha=.5); axes[2].set_ylabel("Drawdown")
        fig.suptitle("Synthetic KSE-100-style history, not actual PSX observations")
        fig.tight_layout(); fig.savefig(OUT / "finance_dashboard.png"); plt.show()
        prices.to_csv(OUT / "finance_features.csv", index=False)
        '''),
        ("## Train, evaluate and explain the ML lab\nTraining-fold RMSE selects the estimator before "
         "the held-out test is scored. Permutation importance measures the loss of test R² after shuffling "
         "a feature; it is descriptive, not causal. Use it for explanation, not further model selection.", '''
        bundle = train_house(); display(bundle["comparison"]); display(pd.Series(bundle["metrics"]))
        new_house = pd.DataFrame([{"area_m2": 120, "bedrooms": 3, "age_years": 10}])
        print("Example price (arbitrary units):", predict_house(bundle, new_house)[0])
        importance = permutation_importance(bundle["pipeline"], bundle["x_test"], bundle["y_test"],
                                             n_repeats=5, random_state=42, scoring="r2")
        fig, ax = plt.subplots(); pd.Series(importance.importances_mean, index=bundle["features"]).sort_values().plot.barh(ax=ax)
        ax.set(xlabel="Decrease in test R² after permutation", title="ML feature importance")
        fig.tight_layout(); fig.savefig(OUT / "ml_importance.png"); plt.show()
        (OUT / "ml_metrics.json").write_text(json.dumps(bundle["metrics"], indent=2))
        bundle["comparison"].to_csv(OUT / "ml_comparison.csv", index=False)
        assert predict_house(bundle, new_house).shape == (1,)
        '''),
        ("## Application, optional EO and verification\nRun `python -m streamlit run D76/capstone/app.py` "
         "from the repository root. Offline is the default. The optional EO view reads Day 70's generated "
         "map and metadata, or explains how to generate them if absent. Launch no server from this notebook.", '''
        app_path = ROOT / "D76/capstone/app.py"
        assert app_path.exists()
        print("Entry point:", app_path.relative_to(ROOT))
        print("Offline NASA:", apod["offline"], "price rows:", len(prices), "prediction rows:", len(bundle["prediction"]))
        eo_map = ROOT / "D70/outputs/landcover_map.png"
        if eo_map.exists():
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.imshow(plt.imread(eo_map)); ax.axis("off"); plt.show()
        else:
            print("Optional EO map: execute Day 70 first.")
        ''')], ["Add a second rolling-average window with input validation, without modifying NASA or ML.",
                 "Feed an invalid CSV and a failed mocked NASA response through the service functions."],
        "Integration works best with small independent modules and explicit data provenance. Explain each "
        "chart, input validation rule and fallback. A working offline dashboard is not a deployed service.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Replace generated notebook sources explicitly")
    build(parser.parse_args().refresh)
