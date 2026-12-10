"""Shared evaluation for the Lab 01 house-price models."""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def regression_metrics(actual, predicted):
    """Return MAE and RMSE in billion VND and unitless R²."""
    return {
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": float(np.sqrt(mean_squared_error(actual, predicted))),
        "R2": r2_score(actual, predicted),
    }


def save_test_predictions(actual, predicted, path):
    """Export test predictions keyed by the index from the shared split."""
    frame = pd.DataFrame({
        "row_id": actual.index,
        "actual": actual.to_numpy(),
        "predicted": np.asarray(predicted),
    })
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)


def compare_test_predictions(directory, reference):
    """Score available models only after checking shared test rows and targets."""
    directory = Path(directory)
    rows = []
    for model in ("M1", "M2", "M3"):
        path = directory / f"{model}_test_predictions.csv"
        if not path.exists():
            rows.append({"model": model, "status": "Chờ kết quả"})
            continue

        frame = pd.read_csv(path).set_index("row_id", verify_integrity=True)
        if len(frame) != len(reference) or not reference.index.isin(frame.index).all():
            raise ValueError(f"{model}: các dòng test không khớp với split chung.")
        frame = frame.loc[reference.index]
        if not np.allclose(frame["actual"], reference, rtol=1e-12, atol=1e-12):
            raise ValueError(f"{model}: giá thực tế không khớp với dữ liệu chung.")
        rows.append({
            "model": model,
            "status": "Đã đánh giá",
            **regression_metrics(reference, frame["predicted"]),
        })
    return pd.DataFrame(rows, columns=["model", "status", "MAE", "RMSE", "R2"])
