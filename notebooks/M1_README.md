# M1 — Phát Dương

Thêm notebook hoặc mã huấn luyện M1 tại đây. Dùng `Diện tích` để dự đoán `Total_Price_Billion`. Sau khi fit trên train chung, xuất dự đoán từ notebook hoặc script chạy tại thư mục gốc:

```python
from src.evaluation import save_test_predictions

features = ["Diện tích"]
save_test_predictions(
    test["Total_Price_Billion"],
    model.predict(test[features]),
    "results/M1_test_predictions.csv",
)
```

Bàn giao biểu đồ diện tích–giá, kết quả và mô tả làm sạch dữ liệu.
