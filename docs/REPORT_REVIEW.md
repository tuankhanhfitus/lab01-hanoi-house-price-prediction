# Rà soát báo cáo tổng hợp Lab 01

Bản `Lab01_IEEE.pdf` đã gửi để đối chiếu dài 3 trang và có đủ các chủ đề chính: giới thiệu, dữ liệu, thiết kế đánh giá, kết quả, ứng dụng, phân tích bổ sung, kết luận và tài liệu tham khảo. Chưa xác nhận bản đó trùng với PDF đang lưu trong repo. Đề khuyến nghị 10–20 trang; không nên tăng số trang bằng nội dung lặp lại.

## Các nội dung cần hoàn thiện

| Phần | Việc cần làm |
|---|---|
| Động cơ | Nêu rõ mục đích ước lượng giá rao bán từ thông tin người dùng cung cấp; không đồng nhất với giá giao dịch. |
| Dữ liệu | Ghi URL tới commit đầy đủ của CSV, bảng số mẫu trước/sau lọc, đơn vị, biểu đồ diện tích–giá; nếu bổ sung biểu đồ khác, phải tạo từ dữ liệu thật. |
| Thiết kế | Giải thích vì sao M1 là baseline, M2 bổ sung nhóm đặc điểm nhà, M3 bổ sung quận; mô tả split chung và CV trên train. |
| Đánh giá | Đối chiếu `results/model_comparison.csv`, `results/cv_mae.csv`, bảng hệ số; thêm biểu đồ so sánh từ kết quả thật nếu cần. |
| Diễn giải | Nêu nhóm tham chiếu, ý nghĩa hệ số khi giữ các đặc trưng còn lại cố định; không kết luận nhân quả. |
| Ứng dụng | Giữ ảnh giao diện thật, giải thích đầu vào, đầu ra, cách nạp pipeline, biểu đồ; kiểm tra các giá demo với app hiện tại. |
| Hạn chế | Thiếu mã căn nhà; khả năng tin đăng lại giữa train/test; kết quả chỉ phản ánh dữ liệu tin rao và cách chia hiện tại; chưa đánh giá theo thời gian hoặc căn nhà. |
| Tài liệu tham khảo | Thêm URL đầy đủ và phiên bản dataset; trích dẫn thư viện hoặc nguồn khác thực sự đã sử dụng. |

## Số liệu cần nhất quán

- Train: 53.226; test: 13.307; tổng: 66.533.
- M3: MAE test 1,023519 tỷ đồng; RMSE 1,833961 tỷ đồng; R² 0,646093.
- M3 được chọn bởi MAE CV trên train, không phải vì đã xem test.
- Không ghi rằng R² là độ chính xác phân loại.
- MAE của M3 không phải khoảng tin cậy cho từng giá dự đoán.

Đối chiếu lần cuối với kết quả chạy lại, sau đó xuất PDF thật vào `reports/Lab01_report.pdf` và đưa PDF vào ZIP nộp Moodle. Không dùng tài liệu rà soát này thay cho báo cáo.
