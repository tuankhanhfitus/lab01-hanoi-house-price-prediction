"""Evaluate the Lab 01 models and save the pipeline selected for Streamlit."""

import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep

import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import Pipeline

from src.evaluation import compare_test_predictions, save_test_predictions
from src.lab01_data import M1, M2, M3, ROOT, TARGET, load_split
from src.train_m2 import CATEGORY, NUMERIC, build_m2, build_regression

DISTRICT = "Quận"
APP_PIPELINE = "app_pipeline.joblib"
CATEGORICAL_FIELDS = [("housing_type", CATEGORY), ("district", DISTRICT)]


def build_m3():
    return build_regression(CATEGORICAL_FIELDS)


def describe_m3(pipeline):
    preprocess = pipeline.named_steps["preprocess"]
    model = pipeline.named_steps["regression"]
    coefficients = pd.DataFrame({
        "feature": ["intercept", *preprocess.get_feature_names_out()],
        "coefficient_billion_vnd": [model.intercept_, *model.coef_],
    })
    references = {}
    for name, column in CATEGORICAL_FIELDS:
        encoder = preprocess.named_transformers_[name].named_steps["encode"]
        (categories,) = encoder.categories_
        (reference_index,) = encoder.drop_idx_
        references[column] = categories[reference_index]
    return coefficients, references


def save_app_pipeline(output_dir, name, pipeline, features, train):
    options = {
        column: sorted(train[column].dropna().unique().tolist())
        for _, column in CATEGORICAL_FIELDS if column in features
    }
    numeric = {
        column: {
            "min": float(train[column].min()),
            "max": float(train[column].max()),
            "default": float(train[column].median()),
        }
        for column in NUMERIC if column in features
    }
    path = output_dir / APP_PIPELINE
    with NamedTemporaryFile(dir=output_dir, suffix=".tmp", delete=False) as temp:
        temp_path = Path(temp.name)
    try:
        joblib.dump({
            "model_name": name,
            "pipeline": pipeline,
            "features": features,
            "options": options,
            "numeric": numeric,
        }, temp_path)
        for attempt in range(5):
            try:
                temp_path.replace(path)
                break
            except PermissionError as error:
                # Windows can briefly lock the previous artifact while the app reads it.
                if getattr(error, "winerror", None) not in (5, 32, 33) or attempt == 4:
                    raise
                sleep(0.15)
    finally:
        temp_path.unlink(missing_ok=True)


def run_experiment(train, test, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    candidates = {
        "M1": (M1, Pipeline([("regression", LinearRegression())])),
        "M2": (M2, build_m2()),
        "M3": (M3, build_m3()),
    }
    folds = list(KFold(n_splits=5, shuffle=True, random_state=42).split(train))
    cv_rows = []
    for name, (features, pipeline) in candidates.items():
        scores = -cross_val_score(
            pipeline, train[features], train[TARGET], cv=folds,
            scoring="neg_mean_absolute_error", error_score="raise",
        )
        cv_rows.append({"model": name, "MAE_mean": scores.mean(), "MAE_std": scores.std()})
    cv = pd.DataFrame(cv_rows).set_index("model")
    selected = min(candidates, key=lambda name: (cv.at[name, "MAE_mean"], len(candidates[name][0])))

    for name, (features, pipeline) in candidates.items():
        pipeline.fit(train[features], train[TARGET])
        save_test_predictions(
            test[TARGET], pipeline.predict(test[features]),
            output_dir / f"{name}_test_predictions.csv",
        )
    comparison = compare_test_predictions(output_dir, test[TARGET])
    comparison.to_csv(output_dir / "model_comparison.csv", index=False)
    coefficients, references = describe_m3(candidates["M3"][1])
    coefficients.to_csv(output_dir / "M3_coefficients.csv", index=False)
    cv.to_csv(output_dir / "cv_mae.csv")
    selected_features, selected_pipeline = candidates[selected]
    save_app_pipeline(output_dir, selected, selected_pipeline, selected_features, train)
    return cv, comparison, coefficients, references, selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    train, test = load_split(args.csv)
    cv, comparison, _, references, selected = run_experiment(train, test, args.output_dir)
    print(f"Train: {len(train)} | Test: {len(test)}")
    print("MAE kiểm định chéo (tỷ đồng)")
    print(cv.to_string(float_format=lambda value: f"{value:.6f}"))
    print(comparison.to_string(index=False, float_format=lambda value: f"{value:.6f}"))
    for column, reference in references.items():
        print(f"Nhóm tham chiếu {column} = {reference}")
    print(f"Pipeline cho app: {selected} → {args.output_dir / APP_PIPELINE}")


if __name__ == "__main__":
    main()
