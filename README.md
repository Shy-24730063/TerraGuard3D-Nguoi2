# TerraGuard3D – Người 2: Địa chất và mô hình

**Đề tài:** Ứng dụng GIS 3D trong đánh giá nguy cơ sạt lở đất và cảnh báo thiên tai tại khu vực Nam Trà My, Quảng Nam.

Repository này lưu trữ phần việc của thành viên 2: xử lý dữ liệu địa chất (Lithology), xây dựng raster điểm địa chất và mô hình chồng xếp ba yếu tố độ dốc – địa chất – lượng mưa.

## Trạng thái và tính trung thực dữ liệu

Đây là bộ khung triển khai và tài liệu phương pháp ban đầu. **Chưa có raster điểm địa chất chính thức** vì cần dữ liệu Lithology gốc có nguồn, chú giải và phạm vi nghiên cứu thống nhất với Người 1. Không dùng lớp địa chất giả lập từ DEM làm kết quả thực tế.

## Cấu trúc thư mục

- `01_DU_LIEU_GOC/`: dữ liệu Lithology gốc, tài liệu nguồn và metadata.
- `02_XU_LY_DIA_CHAT/`: lớp địa chất chuẩn hóa và raster điểm địa chất.
- `03_BANG_DIEM_TRONG_SO/`: bảng phân loại điểm và phương pháp xác định trọng số.
- `04_MO_HINH_QGIS/`: mô hình QGIS Graphical Modeler (.model3) và dự án (.qgz).
- `05_KET_QUA_CHAY_THU/`: đầu vào mẫu, kết quả chạy thử và ảnh minh chứng.
- `06_BAO_CAO/`: thuyết minh phần Người 2.

## Phần việc thực hiện

1. Thu thập bản đồ địa chất/Lithology thực tế, ghi rõ nguồn, tỷ lệ, năm, hệ tọa độ và chú giải.
2. Kiểm tra dữ liệu, cắt theo ranh giới nghiên cứu, giữ nguyên mã đơn vị địa chất gốc.
3. Phân nhóm vật liệu và gán điểm 1–5 có giải thích, dựa trên chú giải/tài liệu địa chất.
4. Raster hóa trường điểm địa chất bằng QGIS.
5. Căn chỉnh raster địa chất với raster độ dốc và lượng mưa của nhóm.
6. Xây dựng mô hình Weighted Overlay trong QGIS Graphical Modeler.

## Quy ước tích hợp với Người 1 và Người 3

Trước khi tạo raster cuối cùng, cần thống nhất:
- CRS (repository nhóm đang định hướng EPSG:32648; phải xác nhận bằng metadata dữ liệu thực tế).
- Độ phân giải (định hướng 30 m; phải xác nhận).
- Extent, số hàng/cột và pixel alignment.
- NoData và phạm vi nghiên cứu.

Không được chỉ cùng CRS mà bỏ qua khác biệt extent hoặc pixel alignment; các raster phải cùng grid để tính toán theo pixel.

## Công cụ và lưu trữ

- QGIS Desktop và Processing Toolbox.
- GeoPackage (.gpkg) cho dữ liệu vector/bảng thuộc tính.
- GeoTIFF (.tif) cho raster.
- QGIS Graphical Modeler (.model3) cho quy trình.
- Dự án QGIS (.qgz) để lưu cấu hình hiển thị.

Quy trình được thiết kế để thao tác bằng giao diện QGIS, **không sử dụng SQL**.

## Công thức chỉ số tổng hợp

`LSI = Ws × S + Wl × L + Wr × R`

Trong đó S, L, R là raster điểm độ dốc, địa chất và mưa; Ws, Wl, Wr là trọng số, tổng bằng 1. Chỉ gọi là AHP khi có ma trận so sánh cặp và kiểm tra tính nhất quán (CR). Nếu chưa có, phải ghi rõ trọng số là giả định/tạm thời.

LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở.

## Yêu cầu đầu vào còn thiếu

- Lithology thực tế của Nam Trà My/Trà Leng kèm chú giải.
- Ranh giới vùng nghiên cứu.
- Raster điểm độ dốc từ Người 1.
- Raster điểm mưa từ Người 3.
- Thống nhất trọng số và phương pháp phân cấp đầu ra với nhóm.

Xem các hướng dẫn chi tiết trong từng thư mục.
