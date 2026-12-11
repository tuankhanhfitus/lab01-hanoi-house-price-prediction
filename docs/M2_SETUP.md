# Lab 01 — Phần của Nguyễn Tuấn Khanh (24127415)

M2 dự đoán tổng giá rao bán nhà ở Hà Nội (tỷ đồng) từ diện tích, số tầng, số phòng ngủ và loại hình nhà. Biến đích là `Total_Price_Billion`. Các cột đơn giá bị loại vì dùng để tính biến đích.

## Chạy trên Windows với Python 3.11 trở lên

Mở terminal trong thư mục gốc của repo. Tải [final.csv](https://github.com/DYouth572/predicting_house_prices/blob/ed3795056a094ce19ba7a30ef7e0c301056f5a13/Datasets/final.csv), lưu tệp tại `data/final.csv`.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.train_m2 --csv data/final.csv
```

Có thể mở `notebooks/M2_Khanh_Nguyen.ipynb` bằng VS Code với kernel trỏ vào môi trường vừa tạo. Nếu VS Code cần ipykernel, chạy ` .\.venv\Scripts\python.exe -m pip install ipykernel` rồi chọn lại kernel.

## Ghép kết quả với M1 và M3

1. Đối chiếu `load_split()` với dữ liệu và cách chia Dương Châu Phát (24127480) bàn giao. Mã hiện tại đọc CSV gốc đã xử lý, giữ Hà Nội, bỏ trùng toàn dòng, giữ diện tích và giá dương, đánh lại chỉ số rồi chia 80/20 với seed 42. Nếu nhóm dùng bộ chia khác, cả ba lấy cùng cặp DataFrame train/test và truyền trực tiếp vào `run_m2(train, test, "results")`. Giữ nguyên chỉ số dòng sau khi chia.
2. Hai bạn dùng hàm chung để xuất kết quả theo đúng tên `results/M1_test_predictions.csv` và `results/M3_test_predictions.csv`. Ví dụ cho M1:

   ```python
   from src.evaluation import save_test_predictions

   actual = test["Total_Price_Billion"]
   predictions = model.predict(test[features])
   save_test_predictions(actual, predictions, "results/M1_test_predictions.csv")
   ```

3. Chạy `python -m src.train_m3 --csv data/final.csv` để tái tạo bảng tổng hợp `results/model_comparison.csv`. Chạy riêng M2 chỉ in bảng ra terminal. Hàm tổng hợp đối chiếu ID và giá thực tế của tập test, đồng thời căn lại thứ tự dòng trước khi chấm. Điền số chênh lệch MAE giữa các mô hình vào báo cáo sau khi nhận đủ kết quả.
4. Để chọn mô hình cho app, so sánh MAE kiểm định chéo trên train cùng các fold `KFold(n_splits=5, shuffle=True, random_state=42)`. Bảng test dùng để báo cáo kết quả cuối.

Thư mục `results/` kèm theo chứa kết quả chạy thử trên dữ liệu tham khảo. Sau khi thống nhất tập chia, tạo lại kết quả bằng dữ liệu chính thức của nhóm.

Nguồn dữ liệu: [DYouth572/predicting_house_prices](https://github.com/DYouth572/predicting_house_prices).
