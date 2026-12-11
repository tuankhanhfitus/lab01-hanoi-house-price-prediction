# Ứng dụng Streamlit · Lê Văn Quốc Khánh (24127418)

Tải CSV theo [hướng dẫn dữ liệu](../data/README.md). Từ thư mục gốc, chạy các lệnh sau trong PowerShell với Python 3.11 trở lên.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.train_m3 --csv data/final.csv
.\.venv\Scripts\python.exe -m streamlit run app/app.py
```

Mở địa chỉ local do Streamlit in ra. Nhập thông tin, chọn **Dự đoán** và xem tổng giá rao bán theo tỷ đồng. Biểu đồ thay đổi diện tích trong khoảng quan sát trên train, giữ nguyên những thông tin khác đã gửi trong form.

Lệnh huấn luyện tạo `results/app_pipeline.joblib` từ CSV chính thức. Dùng cùng môi trường Python khi tạo và đọc pipeline. Xem số liệu đánh giá và mô tả tích hợp trong [phần báo cáo M3](../reports/m3.md).
