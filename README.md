# Lab 01 — Dự đoán giá rao bán nhà ở Hà Nội

Nhóm dùng ba mô hình hồi quy tuyến tính để đo mức thay đổi của sai số khi thêm đặc điểm căn nhà và quận. Biến mục tiêu là `Total_Price_Billion` (tỷ đồng). Các cột đơn giá bị loại khỏi đầu vào vì được dùng để tính biến mục tiêu.

## Phân công

| Thành viên | Phần việc | Nơi thêm bài |
|---|---|---|
| **Dương Châu Phát (24127480)** | Chuẩn bị dữ liệu, chốt tập train/test chung và làm M1 với diện tích | `data/`, `notebooks/M1_Duong_Chau_Phat.ipynb`, `reports/m1.md` |
| **Nguyễn Tuấn Khanh (24127415)** | M2 với diện tích, số tầng, số phòng ngủ và loại hình nhà ở. Viết hàm đánh giá chung và ghép bảng kết quả | `src/`, `notebooks/M2_Khanh_Nguyen.ipynb`, `reports/m2.md` |
| **Lê Văn Quốc Khánh (24127418)** | M3 thêm quận vào M2. Làm app Streamlit và quay video demo | `notebooks/M3_Khanh_Le.ipynb`, `app/`, `reports/m3.md` |

## Cấu trúc repo

```text
.
├── data/             Hướng dẫn chuẩn bị dữ liệu chung
├── notebooks/        Notebook của ba mô hình
├── src/              Mã huấn luyện và hàm đánh giá dùng chung
├── app/              App Streamlit và hướng dẫn chạy
├── results/          Bảng so sánh, hệ số và kết quả kiểm định chéo
├── reports/          Nội dung báo cáo theo mô hình
├── docs/             Phân công và hướng dẫn chạy notebook
├── requirements.txt
└── README.md
```

## Chạy M2 trên Windows

1. Tải [final.csv](https://github.com/DYouth572/predicting_house_prices/blob/main/Datasets/final.csv) bằng nút tải file gốc. Đặt tại `data/final.csv`.
2. Mở PowerShell tại thư mục repo, dùng Python 3.11 trở lên và chạy:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.train_m2 --csv data/final.csv
```

Kết quả thử M2 trên cách chia 80/20 với seed 42 là **MAE 1,0993 tỷ đồng**, **RMSE 2,0126 tỷ đồng**, **R² 0,5738**. Xem [báo cáo M2](reports/m2.md) và [hướng dẫn mở notebook](docs/M2_SETUP.md).

## Chạy M3 và ứng dụng

Xem [hướng dẫn M3](notebooks/M3_README.md) để tái lập bảng kết quả của cả ba mô hình, sau đó mở app theo [hướng dẫn Streamlit](app/README.md). [Báo cáo M3](reports/m3.md) trình bày kết quả và cách chọn pipeline. [Video demo](demo/lab01_m3_demo.mp4) minh họa cách dùng app.

## Ghép phần của ba thành viên

1. Dùng `load_split()` trong `src/lab01_data.py` để đọc dữ liệu và chia tập chung. Notebook M1 xuất danh sách dòng và fold. Xem [hướng dẫn M1](notebooks/M1_README.md).
2. Mỗi mô hình xuất CSV bằng `src.evaluation.save_test_predictions()` vào `results/M1_test_predictions.csv`, `results/M2_test_predictions.csv` hoặc `results/M3_test_predictions.csv` tương ứng. Cách gọi có ví dụ trong [hướng dẫn M1](notebooks/M1_README.md).
3. Chạy `python -m src.train_m3 --csv data/final.csv` để tái tạo dự đoán của cả ba mô hình, cập nhật `results/model_comparison.csv` và lưu pipeline cho app. Hàm so sánh kiểm tra ID dòng và giá thực tế trước khi tính điểm. Mô hình cho app được chọn theo MAE trên cùng năm fold train.
4. Mỗi người làm trên nhánh riêng, chẳng hạn `m1-phat-duong`, `m2-khanh-nguyen`, `m3-app-khanh-le`, rồi mở pull request vào `main`. File dữ liệu thô và CSV dự đoán từng dòng được bỏ qua trong Git. Nhóm có thể trao đổi các CSV dự đoán riêng để ghép bảng.

## Bài nộp
[Báo cáo tổng hợp Lab 01](reports/Lab01_report.pdf)
Một đại diện nộp `Group [Group-ID].zip` gồm dữ liệu hoặc link, mã nguồn hoặc link repo nhóm, file môi trường, video demo và báo cáo PDF. Xem [phân công chi tiết](docs/Phan_cong_Lab01.pdf).

Nguồn tham khảo: [DYouth572/predicting_house_prices](https://github.com/DYouth572/predicting_house_prices).
