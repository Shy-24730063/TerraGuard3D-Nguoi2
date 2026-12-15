# Bảng phân loại điểm địa chất – khung áp dụng

## Nguyên tắc
Điểm 1–5 thể hiện mức độ bất lợi tương đối của vật liệu nền trong mô hình sàng lọc; không phải xác suất sạt lở. **Không suy ra mã thành tạo địa chất từ DEM.** Chỉ gán điểm cho đơn vị có trong chú giải Lithology nguồn. Nếu dùng lớp giả lập từ repository nhóm, phải ghi MOCK/SIMULATED.

| Điểm | Mức độ | Căn cứ cần xem xét |
|---:|---|---|
| 1 | Rất thấp | Đá gắn kết tốt, tương đối bền theo tài liệu nguồn |
| 2 | Thấp | Nhóm đá tương đối bền, ít đặc tính bất lợi được ghi nhận |
| 3 | Trung bình | Đặc tính trung gian hoặc thông tin chưa đủ để xếp thấp/cao |
| 4 | Cao | Đá yếu, phong hóa, phân phiến hoặc nứt nẻ được tài liệu ghi nhận |
| 5 | Rất cao | Vật liệu rời/không gắn kết hoặc đơn vị rất bất lợi được nguồn xác nhận |

## Bảng đối chiếu cần hoàn thiện theo chú giải
| Mã đơn vị nguồn | Tên theo chú giải | Nhóm thạch học | Điểm | Căn cứ giải thích | Nguồn/trang |
|---|---|---|---:|---|---|
| Điền từ dữ liệu | Điền từ chú giải | Đọc mô tả nguồn | Chưa gán | Trích căn cứ | Tài liệu nguồn |

## Thuộc tính đề xuất trong GeoPackage
`lith_code` (mã gốc), `lith_name`, `rock_group`, `score` (integer 1–5), `score_basis`, `source_ref`, `data_status` (VERIFIED hoặc MOCK).

Rasterize theo trường `score`, pixel 30 m, extent/grid tham chiếu raster slope Người 1. Raster phân loại dùng Nearest neighbour khi căn chỉnh. NoData không được tự đổi thành điểm 1.