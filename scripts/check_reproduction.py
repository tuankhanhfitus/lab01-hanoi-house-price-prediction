"""Compare regenerated Lab 01 CSV metrics with the published baseline."""
import argparse
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = {
    "M1": {"MAE": 1.132169581029472, "RMSE": 2.087601175817522, "R2": 0.5414323280926037},
    "M2": {"MAE": 1.0993466658646913, "RMSE": 2.012624387195308, "R2": 0.573779994289823},
    "M3": {"MAE": 1.0235189123137913, "RMSE": 1.8339614321751387, "R2": 0.6460933154526407},
}
CV_BASELINE = {"M1": 1.127445, "M2": 1.086331, "M3": 1.014626}


def read_models(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    models = {row["model"]: row for row in rows}
    if len(rows) != len(models) or set(models) != set(BASELINE):
        raise ValueError(f"{path.name}: expected exactly M1, M2, M3")
    return models


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=ROOT / "results")
    parser.add_argument("--atol", type=float, default=1e-4)
    args = parser.parse_args()
    if not math.isfinite(args.atol) or args.atol < 0:
        parser.error("--atol must be finite and nonnegative")
    errors = []
    try:
        test = read_models(args.results / "model_comparison.csv")
        cv = read_models(args.results / "cv_mae.csv")
        for model, metrics in BASELINE.items():
            for key, expected in metrics.items():
                actual = float(test[model][key])
                if not math.isclose(actual, expected, rel_tol=0, abs_tol=args.atol):
                    errors.append(f"{model} {key}: {actual} != {expected}")
            actual = float(cv[model]["MAE_mean"])
            if not math.isclose(actual, CV_BASELINE[model], rel_tol=0, abs_tol=args.atol):
                errors.append(f"{model} CV MAE: {actual} != {CV_BASELINE[model]}")
        if min(cv, key=lambda model: float(cv[model]["MAE_mean"])) != "M3":
            errors.append("M3 is not the lowest-CV-MAE model")
        for filename in ("app_pipeline.joblib", "M3_coefficients.csv"):
            path = args.results / filename
            if not path.is_file() or path.stat().st_size == 0:
                errors.append(f"Missing or empty: {filename}")
    except (OSError, KeyError, ValueError) as error:
        errors.append(str(error))
    if errors:
        print("FAIL: reproduction checks")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: published metrics, CV ranking and required output files")
    print("This check does not validate data provenance, pipeline contents, or the Streamlit UI.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
