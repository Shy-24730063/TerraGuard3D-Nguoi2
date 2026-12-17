# Bảng điểm và trọng số mô hình MCDA ba lớp

## Công thức

`LSI = 0.40 × S + 0.30 × L + 0.30 × R`

Trong đó:
- **S:** raster điểm độ dốc (1–5).
- **L:** raster điểm lớp thạch học mô phỏng (1–5).
- **R:** raster điểm lượng mưa (1–5).

| Yếu tố | Trọng số | Vai trò |
|---|---:|---|
| Độ dốc | 0,40 | Đại diện điều kiện địa hình và thành phần trọng lực trên sườn dốc. |
| Thạch học | 0,30 | Yếu tố vật liệu nền; trong bộ dữ liệu hiện tại chỉ là lớp mô phỏng để kiểm thử quy trình. |
| Lượng mưa | 0,30 | Đại diện tác nhân mưa có thể làm tăng bão hòa và giảm ổn định sườn dốc. |

Tổng trọng số bằng 1,00. Bộ trọng số 0,40/0,30/0,30 được giữ theo cấu hình mô hình hiện có; cần xem là trọng số kịch bản, không khẳng định là kết quả tham vấn chuyên gia.

## Bảng quy ước lớp thạch học

| Mã | Tên lớp trong cấu hình | Điểm | Trạng thái |
|---|---|---:|---|
| `Q_al` | Trầm tích sườn tích – aluvi thung lũng Sông Leng | 2 | Quy ước mô phỏng |
| `PR_kd` | Đá phiến kết tinh hệ tầng Khâm Đức | 3 | Quy ước mô phỏng |
| `PZ_bg` | Granitoid phức hệ Bến Giằng – Quế Sơn | 4 | Quy ước mô phỏng |
| `FZ_tm` | Đới dập vỡ kiến tạo – đứt gãy Trà My – Trà Leng | 5 | Quy ước mô phỏng |

**Cảnh báo quan trọng:** mã và điểm trên được dùng làm nhãn kịch bản trong pipeline. Script tạo vùng lớp bằng phân vị DEM đã làm trơn và ngưỡng độ dốc; không lấy ranh giới từ bản đồ địa chất gốc. Vì vậy không sử dụng lớp này như bản đồ địa chất khảo sát.

## Chỉ số CR

Hàm hiện tại tạo ma trận so sánh cặp bằng tỷ số trực tiếp giữa các trọng số đã cho. Ma trận này nhất quán theo cách dựng nên CR có thể bằng 0 về mặt toán học. Giá trị đó **không chứng minh** trọng số đã được đánh giá độc lập hoặc có cơ sở chuyên gia. Nếu cần AHP chính thức, phải thu thập đánh giá so sánh cặp độc lập, lập ma trận AHP gốc rồi tính vector riêng, CI và CR.

## Phân lớp LSI

Ngưỡng tham khảo trong script:
- Thấp: LSI < 2,2
- Trung bình: 2,2 đến dưới 3,0
- Cao: 3,0 đến dưới 3,8
- Rất cao: LSI ≥ 3,8

LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở. Chỉ diễn giải bản đồ khi đã kiểm tra dữ liệu đầu vào, NoData, lưới raster và nguồn của từng lớp.
