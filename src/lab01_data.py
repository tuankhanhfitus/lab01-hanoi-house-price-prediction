from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, train_test_split

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "final.csv"
TARGET = "Total_Price_Billion"
AREA = "Diện tích"
UNIT_PRICE = "Giá (tỷ đồng/m2)"
CITY = "Thành phố"
M1 = [AREA]
M2 = M1 + ["Số tầng", "Số phòng ngủ", "Loại hình nhà ở"]
M3 = M2 + ["Quận"]


def prepare_data(source=SOURCE):
    raw = pd.read_csv(source)
    data = raw.copy()
    for column in data.select_dtypes(include=["object", "string"]):
        data[column] = data[column].str.strip().replace("", pd.NA)
    cities = data[CITY].value_counts(dropna=False)
    counts = {"Đọc CSV": len(data)}
    data = data.loc[data[CITY].eq("Hà Nội").fillna(False)]
    counts["Giữ Hà Nội"] = len(data)
    data = data.drop_duplicates().copy()
    counts["Bỏ dòng trùng hoàn toàn"] = len(data)

    numeric = [AREA, UNIT_PRICE, TARGET, "Số tầng", "Số phòng ngủ"]
    data[numeric] = data[numeric].apply(pd.to_numeric, errors="coerce")
    data[numeric] = data[numeric].replace([np.inf, -np.inf], np.nan)
    quality_columns = [AREA, UNIT_PRICE, TARGET]
    invalid = pd.DataFrame({
        "Thiếu hoặc không hữu hạn": data[quality_columns].isna().sum(),
        "Không dương": data[quality_columns].le(0).sum(),
    })
    data = data.loc[data[quality_columns].gt(0).all(axis=1)]
    counts["Giữ diện tích, đơn giá và tổng giá hợp lệ"] = len(data)
    matches = np.isclose(data[AREA] * data[UNIT_PRICE], data[TARGET], rtol=1e-9, atol=1e-9)

    diagnostics = {
        "cities": cities,
        "counts": pd.Series(counts, name="Số dòng"),
        "column_audit": pd.DataFrame({"Kiểu gốc": raw.dtypes.astype(str),
                                      "Số giá trị thiếu": raw.isna().sum()}),
        "invalid": invalid,
        "target_mismatches": int((~matches).sum()),
        "ranges": data[quality_columns].agg(["min", "max"]),
    }
    return data[M3 + [TARGET]].rename_axis("source_row").copy(), diagnostics


def make_split(data):
    train_ids, test_ids = train_test_split(data.index, test_size=0.2, random_state=42)
    split = pd.DataFrame(
        {"split": ["train"] * len(train_ids) + ["test"] * len(test_ids)},
        index=train_ids.append(test_ids),
    ).rename_axis("source_row")
    split["cv_fold"] = pd.Series(pd.NA, index=split.index, dtype="Int64")
    folds = KFold(n_splits=5, shuffle=True, random_state=42)
    for fold, (_, validation) in enumerate(folds.split(train_ids)):
        split.loc[train_ids[validation], "cv_fold"] = fold
    return split


def load_split(csv_path=SOURCE):
    """Return shared train and test rows in the order used by all models."""
    data, _ = prepare_data(csv_path)
    split = make_split(data)
    return data.loc[split.index[split["split"].eq("train")]], data.loc[split.index[split["split"].eq("test")]]
