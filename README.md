# Lab 01 — Dự đoán giá rao bán nhà ở Hà Nội

## 1. Bài toán

So sánh ba cấu hình hồi quy tuyến tính (Linear Regression) để xác định mức cải thiện dự đoán khi bổ sung đặc điểm nhà và quận. Đầu ra là `Total_Price_Billion` (tỷ đồng), tức giá rao bán, không phải giá giao dịch thực tế.

| Mô hình | Đầu vào |
|---|---|
| M1 | Diện tích (m²) |
| M2 | Diện tích, số tầng, số phòng ngủ, loại hình nhà ở |
| M3 | Các đặc trưng của M2 và quận |

Không dùng đơn giá làm đặc trưng vì đơn giá tham gia xây dựng biến mục tiêu.

## 2. Phân công

| Thành viên | Phụ trách | Tệp liên quan | Tỉ lệ đóng góp |
|---|---|---|---:|
| Dương Châu Phát (24127480) | Dữ liệu, chia tập chung, M1 | `data/`, `notebooks/M1_Duong_Chau_Phat.ipynb`, `reports/m1.md` | 1/3 (≈ 33,33%) |
| Nguyễn Tuấn Khanh (24127415) | M2, hàm đánh giá chung, so sánh kết quả | `src/`, `notebooks/M2_Khanh_Nguyen.ipynb`, `reports/m2.md` | 1/3 (≈ 33,33%) |
| Lê Văn Quốc Khánh (24127418) | M3, Streamlit, video demo | `notebooks/M3_Khanh_Le.ipynb`, `app/`, `reports/m3.md` | 1/3 (≈ 33,33%) |

Tổng tỉ lệ đóng góp: 100%. Ba thành viên đóng góp bằng nhau (mỗi người 1/3); phần trăm được làm tròn đến hai chữ số thập phân.

## 3. Cấu trúc repository

```text
.
├── app/          Ứng dụng Streamlit
├── data/         Hướng dẫn tải và chuẩn bị dữ liệu
├── demo/         Video minh họa
├── docs/         Hướng dẫn thực hiện
├── notebooks/    Notebook M1, M2, M3
├── reports/      Báo cáo theo mô hình và báo cáo tổng hợp
├── results/      Metrics, hệ số, kết quả kiểm định chéo
├── scripts/      Kiểm tra kết quả tái lập
├── src/          Tiền xử lý, huấn luyện, đánh giá
├── requirements.txt
└── README.md
```

## 4. Dữ liệu và môi trường

- Python 3.11 (khuyến nghị dùng cùng phiên bản khi huấn luyện và chạy ứng dụng).
- Tải [final.csv](https://github.com/DYouth572/predicting_house_prices/blob/ed3795056a094ce19ba7a30ef7e0c301056f5a13/Datasets/final.csv) tại commit cố định `ed3795056a094ce19ba7a30ef7e0c301056f5a13`, chọn tải file gốc và lưu tại `data/final.csv`.
- Xem [quy trình dữ liệu](data/README.md). Phiên bản này có 66.533 bản ghi hợp lệ; chia 80/20, seed 42: 53.226 train, 13.307 test. Ba mô hình dùng chung các bản ghi test và năm fold trên train.

## 5. Chạy toàn bộ project trên Windows

Mở PowerShell tại thư mục gốc của repository, sau khi đã tải CSV:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m src.train_m3 --csv data/final.csv
.\.venv\Scripts\python.exe scripts/check_reproduction.py
.\.venv\Scripts\python.exe -m streamlit run app/app.py
```

Lệnh `src.train_m3` thực hiện thí nghiệm cho **cả ba mô hình**, ghi lại bảng so sánh, MAE kiểm định chéo, hệ số M3 và tạo `results/app_pipeline.joblib`. Mô hình cho ứng dụng được chọn bằng MAE kiểm định chéo trên train; không chọn theo test.

Mở địa chỉ local được Streamlit in ra, nhập thông tin nhà và chọn **Dự đoán**. Thay đổi diện tích hoặc quận để kiểm tra giá và biểu đồ. Dùng cùng môi trường Python để tạo và đọc pipeline.

Chạy riêng M2 nếu cần:

```powershell
.\.venv\Scripts\python.exe -m src.train_m2 --csv data/final.csv
```

Hướng dẫn chi tiết: [M1](notebooks/M1_README.md) · [M2](docs/M2_SETUP.md) · [M3](notebooks/M3_README.md) · [Streamlit](app/README.md).

## 6. Kết quả đã công bố

| Mô hình | MAE CV (tỷ đồng) | MAE test (tỷ đồng) | RMSE test (tỷ đồng) | R² test |
|---|---:|---:|---:|---:|
| M1 | 1,1274 | 1,1322 | 2,0876 | 0,5414 |
| M2 | 1,0863 | 1,0993 | 2,0126 | 0,5738 |
| M3 | 1,0146 | 1,0235 | 1,8340 | 0,6461 |

Nguồn: [kết quả test](results/model_comparison.csv), [kiểm định chéo](results/cv_mae.csv), [hệ số M3](results/M3_coefficients.csv). Số liệu được làm tròn từ kết quả đã lưu trong repository.

M3 có MAE CV thấp nhất, đồng thời giảm MAE test khoảng 9,6% so với M1. R² của M3 biểu thị mức giảm sai số bình phương so với dự đoán bằng trung bình trên tập test, không phải phần trăm căn nhà được dự đoán đúng. Kết quả áp dụng cho dữ liệu và cách chia đã sử dụng; hệ số không chứng minh quan hệ nhân quả. Do thiếu mã định danh căn nhà, các tin đăng lại có thể xuất hiện ở cả train và test.

## 7. Báo cáo và bài nộp

- Báo cáo chi tiết: [M1](reports/m1.md), [M2](reports/m2.md), [M3](reports/m3.md).
- [Báo cáo tổng hợp (PDF)](reports/Lab01_report.pdf).
- [Video demo](demo/lab01_m3_demo.mp4).

Nhóm cử một đại diện nộp `Group [Group-ID].zip` theo đề. Không cần commit dữ liệu thô, môi trường ảo hoặc pipeline sinh ra khi chạy; phải cung cấp đường dẫn dữ liệu có thể truy cập và giữ môi trường phụ thuộc trong bài nộp.

## 8. Nguồn tham khảo

- [DYouth572/predicting_house_prices — phiên bản dữ liệu cố định](https://github.com/DYouth572/predicting_house_prices/tree/ed3795056a094ce19ba7a30ef7e0c301056f5a13).
- Machine Learning — Lab 01: Linear Regression Project (đề bài thực hành).
