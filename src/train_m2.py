"""Train and evaluate M2 with the agreed Lab 01 features."""

import argparse
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from src.evaluation import compare_test_predictions, save_test_predictions

from src.lab01_data import load_split

NUMERIC = ["Diện tích", "Số tầng", "Số phòng ngủ"]
CATEGORY = "Loại hình nhà ở"
FEATURES = [*NUMERIC, CATEGORY]
TARGET = "Total_Price_Billion"


def build_regression(categorical_fields):
    transformers = [("numeric", SimpleImputer(strategy="median"), NUMERIC)]
    for name, column in categorical_fields:
        category_pipeline = Pipeline([
            ("impute", SimpleImputer(missing_values=pd.NA, strategy="most_frequent")),
            ("encode", OneHotEncoder(drop="first", handle_unknown="ignore")),
        ])
        transformers.append((name, category_pipeline, [column]))
    preprocess = ColumnTransformer(transformers, verbose_feature_names_out=False)
    return Pipeline([("preprocess", preprocess), ("regression", LinearRegression())])


def build_m2():
    return build_regression([("housing_type", CATEGORY)])


def run_m2(train, test, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    inputs, actual = train[FEATURES], train[TARGET]
    folds = KFold(n_splits=5, shuffle=True, random_state=42)
    model = build_m2()
    cv_mae = -cross_val_score(model, inputs, actual, cv=folds,
                              scoring="neg_mean_absolute_error")
    model.fit(inputs, actual)
    test_target = test[TARGET]
    save_test_predictions(test_target, model.predict(test[FEATURES]),
                          output_dir / "M2_test_predictions.csv")

    preprocess = model.named_steps["preprocess"]
    encoder = preprocess.named_transformers_["housing_type"].named_steps["encode"]
    reference_type = encoder.categories_[0][encoder.drop_idx_[0]]
    coefficients = pd.DataFrame({
        "feature": preprocess.get_feature_names_out(),
        "coefficient_billion_vnd": model.named_steps["regression"].coef_,
    })
    coefficients.to_csv(output_dir / "M2_coefficients.csv", index=False)

    comparison = compare_test_predictions(output_dir, test_target)
    comparison.to_csv(output_dir / "model_comparison.csv", index=False, na_rep="")
    return comparison, coefficients, reference_type, cv_mae


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    train, test = load_split(args.csv)
    comparison, coefficients, reference, cv = run_m2(train, test, args.output_dir)
    print(f"Train: {len(train)} | Test: {len(test)}")
    print(f"CV MAE: {cv.mean():.6f} ± {cv.std():.6f} tỷ đồng")
    print(f"Loại hình tham chiếu: {reference}")
    print(coefficients.to_string(index=False))
    print(comparison.to_string(index=False, na_rep="—"))
