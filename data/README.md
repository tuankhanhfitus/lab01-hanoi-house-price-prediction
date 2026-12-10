# Dữ liệu chung

Tải [final.csv](https://github.com/DYouth572/predicting_house_prices/blob/ed3795056a094ce19ba7a30ef7e0c301056f5a13/Datasets/final.csv) và đặt tại `data/final.csv`.

Dùng `load_split()` từ `src/lab01_data.py` để tái lập tập train và test chung. Quy trình lọc Hà Nội, bỏ dòng trùng hoàn toàn, kiểm tra giá và diện tích, rồi chia 80/20 với seed 42. Trên phiên bản dữ liệu này, 66.533 dòng hợp lệ được chia thành 53.226 train và 13.307 test. Index là vị trí bản ghi trong CSV gốc, bắt đầu từ 0.

Khi chạy notebook M1, `data/housing_hanoi.csv` chứa dữ liệu đã kiểm tra và `data/split.csv` lưu tập và fold của mỗi `source_row`. Cột `cv_fold` đánh số từ 0 đến 4 trên tập train với `KFold(n_splits=5, shuffle=True, random_state=42)`. Các tệp CSV trong thư mục này được tạo cục bộ hoặc tải từ nguồn.
