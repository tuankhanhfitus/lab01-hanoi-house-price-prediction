# Kiểm tra trước khi nộp Lab 01

## Tái lập kết quả

- [ ] Clone repository vào một thư mục mới; không sử dụng pipeline cũ.
- [ ] Tải CSV theo commit ghi trong `data/README.md` và lưu `data/final.csv`.
- [ ] Tạo venv Python 3.11, cài `requirements.txt`, chạy `pip check`.
- [ ] Chạy `python -m src.train_m3 --csv data/final.csv`.
- [ ] Xác nhận log báo 53.226 dòng train, 13.307 dòng test, pipeline M3.
- [ ] Chạy `python scripts/check_reproduction.py`, kiểm tra sai khác nếu có.
- [ ] Mở Streamlit từ cùng môi trường Python.
- [ ] Dùng cùng nhà ngõ/hẻm, 4 tầng, 3 phòng ngủ: Hà Đông 60 m², Hà Đông 90 m², Cầu Giấy 90 m². Đối chiếu lần lượt khoảng 4,372; 6,957; 8,507 tỷ đồng với video và báo cáo. Nếu kết quả khác, xác minh nguyên nhân và cập nhật đồng bộ.
- [ ] Kiểm tra biểu đồ cập nhật theo thông tin đã gửi trong form.

## Báo cáo và video

- [ ] PDF cuối cùng có mô tả động cơ, dữ liệu/tiền xử lý/biểu đồ, thiết kế mô hình, so sánh kết quả, kết luận, mô tả app và tài liệu tham khảo.
- [ ] Kiểm tra bảng số liệu, hình, chú thích, công thức và nội dung phân công.
- [ ] Xem hết video demo: mở được, nhìn rõ đầu vào, đầu ra, biểu đồ và các bước tương tác.
- [ ] Ba thành viên đọc, rà soát và hiểu phần mình thực hiện.

## Cấu trúc đề xuất cho ZIP nộp Moodle

Thay `[Group-ID]` bằng mã nhóm thực tế theo cách đặt tên của giảng viên.

```text
Group [Group-ID].zip
├── dataset/
│   └── README.md            # Link cố định tới final.csv, hoặc dataset
├── source/
│   └── README.md            # Link GitHub và hướng dẫn chạy, hoặc source code
├── requirements.txt
├── lab01_m3_demo.mp4
└── Lab01_report.pdf
```

- [ ] Link dataset và GitHub mở được trong cửa sổ ẩn danh; nếu lưu dữ liệu lớn trên server ngoài, link public phải duy trì ít nhất hai năm.
- [ ] Đảm bảo PDF, video và tệp môi trường nằm trong ZIP thực tế, không chỉ ở README của GitHub.
- [ ] Nếu sử dụng source code thay cho link, loại `.git/`, `.venv/`, `__pycache__/`, `.env` và file sinh tự động không cần thiết. Không xóa notebook, source, bảng metrics và biểu đồ dùng trong báo cáo.
- [ ] Giải nén ZIP tại vị trí khác, kiểm tra lại các file và link trước khi đại diện nhóm nộp.

Đề khuyến nghị 10–20 trang báo cáo PDF, không quy định mẫu IEEE là bắt buộc. Không đánh dấu đạt nếu chưa thực hiện kiểm tra tương ứng.
