"""Streamlit form and area-price chart for the selected Lab 01 model."""

from pathlib import Path

import altair as alt
import joblib
import numpy as np
import pandas as pd
import streamlit as st

BUNDLE_PATH = Path(__file__).resolve().parents[1] / "results" / "app_pipeline.joblib"
AREA = "Diện tích"
PRICE = "Giá dự đoán"


@st.cache_resource
def load_bundle(path, modified_at):
    """Reload the model when a new training run replaces the artifact."""
    return joblib.load(path)


def price_chart(pipeline, features, values, limits):
    areas = np.linspace(limits["min"], limits["max"], num=81)
    areas = np.unique(np.append(areas, values[AREA]))
    sample = pd.DataFrame([{**values, AREA: area} for area in areas], columns=features)
    return pd.DataFrame({AREA: areas, PRICE: pipeline.predict(sample)})


def draw_price_chart(curve, area):
    axes = {
        "x": alt.X(f"{AREA}:Q", title="Diện tích (m²)", scale=alt.Scale(zero=False)),
        "y": alt.Y(f"{PRICE}:Q", title="Giá (tỷ đồng)"),
        "tooltip": [
            alt.Tooltip(f"{AREA}:Q", title="Diện tích (m²)", format=".2f"),
            alt.Tooltip(f"{PRICE}:Q", title="Giá (tỷ đồng)", format=".3f"),
        ],
    }
    line = alt.Chart(curve).mark_line(color="#147d75", strokeWidth=3).encode(**axes)
    point = (
        alt.Chart(curve.loc[curve[AREA].eq(area)])
        .mark_circle(color="#c54b23", size=95)
        .encode(**axes)
    )
    st.altair_chart((line + point).properties(height=300), width="stretch")


st.set_page_config(page_title="Dự đoán giá nhà Hà Nội", layout="wide")
st.title("Dự đoán giá rao bán nhà ở Hà Nội")

if not BUNDLE_PATH.is_file():
    st.error("Chưa có pipeline. Hãy chạy lệnh huấn luyện từ thư mục gốc của repo.")
    st.code("python -m src.train_m3 --csv data/final.csv", language="powershell")
    st.stop()

bundle = load_bundle(BUNDLE_PATH, BUNDLE_PATH.stat().st_mtime_ns)
features = bundle["features"]
pipeline = bundle["pipeline"]
st.caption(f"Mô hình {bundle['model_name']} · Ước tính từ dữ liệu tin rao")

form_column, result_column = st.columns([2, 3], gap="large")
with form_column, st.form("house"):
    st.subheader("Thông tin căn nhà")
    values = {}
    for field in features:
        if field in bundle["options"]:
            values[field] = st.selectbox(field, bundle["options"][field])
        else:
            limits = bundle["numeric"][field]
            if field == AREA:
                values[field] = st.number_input(
                    "Diện tích (m²)", min_value=limits["min"], max_value=limits["max"],
                    value=limits["default"], step=1.0, format="%.2f",
                )
            else:
                values[field] = st.number_input(
                    field, min_value=int(limits["min"]), max_value=int(limits["max"]),
                    value=round(limits["default"]), step=1,
                )
    if st.form_submit_button("Dự đoán", type="primary"):
        st.session_state["prediction_inputs"] = values

submitted = st.session_state.get("prediction_inputs")
with result_column:
    if submitted is None or list(submitted) != features:
        st.info("Nhập thông tin căn nhà để xem giá ước tính và biểu đồ.")
    else:
        sample = pd.DataFrame([submitted], columns=features)
        price = pipeline.predict(sample)[0]
        if not np.isfinite(price) or price <= 0:
            st.warning("Mô hình không đưa ra được mức giá hợp lệ cho thông tin đã nhập.")
        else:
            formatted_price = f"{price:.3f}".replace(".", ",")
            st.metric("Giá rao bán ước tính", f"{formatted_price} tỷ đồng")
            st.subheader("Giá dự đoán theo diện tích")
            curve = price_chart(pipeline, features, submitted, bundle["numeric"][AREA])
            draw_price_chart(curve.loc[np.isfinite(curve[PRICE]) & curve[PRICE].gt(0)], submitted[AREA])
            st.caption("Điểm cam đánh dấu diện tích vừa nhập. Các đầu vào khác giữ nguyên.")
