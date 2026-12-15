# Trọng số và công thức mô hình

## Công thức

`LSI = Ws × S + Wl × L + Wr × R`

- S: raster điểm độ dốc (Người 1).
- L: raster điểm địa chất (Người 2).
- R: raster điểm mưa (Người 3).
- Ws, Wl, Wr: trọng số tương ứng; tổng bắt buộc bằng 1.

## Bảng trọng số

| Yếu tố | Trọng số | Trạng thái |
|---|---:|---|
| Độ dốc | Chưa chốt | Nhóm thống nhất |
| Địa chất | Chưa chốt | Nhóm thống nhất |
| Lượng mưa | Chưa chốt | Nhóm thống nhất |
| **Tổng** | **1.00** | Bắt buộc |

Không tự điền trọng số như thể đã được tính bằng AHP. Nếu dùng AHP, cần lập ma trận so sánh cặp, tính vector trọng số và kiểm tra CR. Nếu chưa có, ghi rõ là trọng số giả định/tạm thời phục vụ thử nghiệm.

## Phân cấp chỉ số

Chỉ chọn ngưỡng sau khi có raster LSI và xem phân bố giá trị. Có thể cân nhắc Equal Interval, Quantile hoặc Natural Breaks; phải ghi rõ phương pháp và ngưỡng cuối cùng trong báo cáo.

## Kiểm tra đầu vào

- Cùng CRS, pixel size, extent, số hàng/cột và pixel alignment.
- NoData xử lý thống nhất; không tùy tiện thay NoData bằng 0.
- Kiểm tra min/max, histogram và số pixel hợp lệ.
- LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở.
