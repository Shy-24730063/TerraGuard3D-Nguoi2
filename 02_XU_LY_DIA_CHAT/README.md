# Xử lý dữ liệu Lithology

## Các lớp đầu ra dự kiến

- `lithology_source.gpkg`: dữ liệu địa chất nguồn đã nhập vào GeoPackage (nếu giấy phép cho phép).
- `lithology_clip.gpkg`: dữ liệu đã cắt theo ranh giới nghiên cứu.
- `lithology_scored.gpkg`: lớp đã bổ sung trường điểm.
- `lithology_score_utm48n.tif`: raster điểm địa chất.

## Trường thuộc tính khuyến nghị

| Tên trường | Kiểu | Ý nghĩa |
|---|---|---|
| `unit_code` | Text | Mã đơn vị địa chất gốc |
| `unit_name` | Text | Tên đơn vị địa chất gốc |
| `lith_group` | Text | Nhóm vật liệu chuẩn hóa |
| `score_lith` | Integer | Điểm 1–5 |
| `score_note` | Text | Giải thích căn cứ chấm |
| `source_ref` | Text | Tài liệu/chú giải tham chiếu |

Giữ nguyên mã/tên gốc; không ghi đè thuộc tính nguồn.

## Quy trình QGIS không dùng SQL

1. Add Vector Layer để nạp dữ liệu.
2. Kiểm tra CRS, hình học, trường mã và chú giải.
3. Dùng Fix Geometries nếu phát hiện hình học lỗi.
4. Dùng Clip với ranh giới nghiên cứu.
5. Dùng Field Calculator hoặc Join Attributes by Field Value để gán điểm từ bảng đối chiếu.
6. Dùng Rasterize (Vector to Raster) để chuyển trường `score_lith` thành raster.
7. Dùng Align Rasters hoặc cấu hình raster hóa để khớp grid tham chiếu của nhóm.
8. Kiểm tra CRS, pixel size, extent, số hàng/cột, NoData và thống kê giá trị.

Không tạo raster chính thức khi chưa có Lithology thực tế và bảng đối chiếu được kiểm chứng.
