# Lab 01 — Dự đoán giá rao bán nhà ở Hà Nội

Nhóm dùng ba mô hình hồi quy tuyến tính để đo mức thay đổi của sai số khi thêm đặc điểm căn nhà và quận. Biến mục tiêu là `Total_Price_Billion` (tỷ đồng). Các cột đơn giá bị loại khỏi đầu vào vì được dùng để tính biến mục tiêu.

## Phân công

| Thành viên | Phần việc | Nơi thêm bài |
|---|---|---|
| **Phát Dương** | Chuẩn bị dữ liệu, chốt tập train/test chung và làm M1 với diện tích | `Datasets/`, `m1/` |
| **Khanh Nguyen** | M2 với diện tích, số tầng, số phòng ngủ và loại hình nhà ở. Viết hàm đánh giá chung và ghép bảng kết quả | `src/`, `notebooks/M2_Khanh_Nguyen.ipynb`, `reports/m2.md` |
| **Khánh Lê** | M3 thêm quận vào M2. Làm app Streamlit và quay video demo | `m3/`, `app/` |

## Cấu trúc repo

```text
.
├── data/             Hướng dẫn chuẩn bị dữ liệu chung
├── notebooks/        Notebook M2 và hướng dẫn thêm M1, M3
├── src/              Mã huấn luyện M2 và hàm đánh giá dùng chung
├── app/              Hướng dẫn tích hợp Streamlit
├── results/          Bảng so sánh và hệ số M2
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

## Ghép phần của ba thành viên

1. Phát Dương chốt dữ liệu và cách chia. Hiện cả nhóm có thể dùng `load_split()` trong `src/train_m2.py` để bắt đầu. Nếu quy trình chia thay đổi, cập nhật hàm dùng chung và chạy lại cả ba mô hình. Giữ chỉ số gốc của các dòng test.
2. Mỗi mô hình xuất CSV bằng `src.evaluation.save_test_predictions()` vào `results/M1_test_predictions.csv`, `results/M2_test_predictions.csv` hoặc `results/M3_test_predictions.csv` tương ứng. Cách gọi có ví dụ trong [hướng dẫn M1](notebooks/M1_README.md).
3. Chạy lại lệnh M2 để cập nhật `results/model_comparison.csv`. Hàm so sánh kiểm tra ID dòng và giá thực tế trước khi tính điểm. Nếu chọn mô hình cho app, so sánh MAE kiểm định chéo trên train với cùng năm fold rồi dùng tập test để báo cáo cuối.
4. Mỗi người làm trên nhánh riêng, chẳng hạn `m1-phat-duong`, `m2-khanh-nguyen`, `m3-app-khanh-le`, rồi mở pull request vào `main`. File dữ liệu thô và CSV dự đoán từng dòng được bỏ qua trong Git. Nhóm có thể trao đổi các CSV dự đoán riêng để ghép bảng.

## Bài nộp

Một đại diện nộp `Group [Group-ID].zip` gồm dữ liệu hoặc link, mã nguồn hoặc link repo nhóm, file môi trường, video demo và báo cáo PDF. Xem [phân công chi tiết](docs/Phan_cong_Lab01.pdf).

Nguồn tham khảo: [DYouth572/predicting_house_prices](https://github.com/DYouth572/predicting_house_prices).
