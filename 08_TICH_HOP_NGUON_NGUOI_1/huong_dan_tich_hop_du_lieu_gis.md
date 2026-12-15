# Tích hợp sản phẩm Người 1 và kiểm tra hiện trạng dữ liệu Người 2

## 1. Nguồn dữ liệu dùng chung

Kho nguồn của nhóm: [ThinhNgo96/TerraGuard3D](https://github.com/ThinhNgo96/TerraGuard3D).

Phạm vi nghiên cứu được giữ nguyên theo Người 1: **Trà Leng – huyện Nam Trà My, tỉnh Quảng Nam**. Bộ lưới tham chiếu được mô tả trong `shared/grid_contract.py` và metadata đầu ra Người 1:

| Thuộc tính | Giá trị |
|---|---|
| CRS | EPSG:32648 – WGS 84 / UTM zone 48N |
| Kích thước pixel | 30 m |
| Số cột × hàng | 382 × 375 |
| Phạm vi WGS84 | 108.01, 15.16, 108.115, 15.26 |
| Phạm vi UTM | 823320, 1678230, 834780, 1689480 |

Đây là thông số khai báo trong metadata/lưới chuẩn của nhóm. Khi mở dữ liệu bằng QGIS vẫn phải kiểm tra trực tiếp từng raster, đặc biệt là affine transform, origin và NoData.

## 2. Các tệp GIS đã có trong kho Người 1

Các tệp dưới đây hiện tồn tại trong thư mục `nguoi_1_dia_hinh_3d/outputs/` của kho nguồn:

| Vai trò | Tệp | Dùng cho |
|---|---|---|
| DEM | `dem_tra_leng_utm48n.tif` | Nền địa hình |
| Độ dốc | `slope_deg_utm48n.tif` | Độ dốc liên tục |
| Điểm độ dốc | `slope_score_utm48n.tif` | Lớp S trong MCDA |
| Dự án địa hình | `tra_leng_3d_qgis.qgs` | Tham khảo cấu hình QGIS |
| Metadata | `metadata.json` | Thông tin phạm vi và thống kê |

Mở thư mục: [Người 1 – outputs](https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_1_dia_hinh_3d/outputs).

## 3. Các tệp GIS đã có trong kho nguồn phần Người 2

Trong `nguoi_2_dia_chat_mo_hinh/` của kho nguồn nhóm đã có:

- `inputs/lithology_rules.csv`: bảng mã lớp và điểm địa chất đang được dùng trong bộ dữ liệu mô phỏng.
- `inputs/ahp_weights.csv`: trọng số thử nghiệm 0,40 / 0,30 / 0,30.
- `outputs/lithology_tra_leng.gpkg`: polygon lớp địa chất mô phỏng.
- `outputs/lithology_score_utm48n.tif`: raster điểm địa chất mô phỏng.
- `outputs/landslide_mcda_3layers.model3`: mô hình QGIS Graphical Modeler.
- `outputs/mo_hinh_mcda_qgis.qgs`: dự án QGIS tham chiếu.
- `outputs/lsi_mock_test_utm48n.tif` và `lsi_mock_test_map.png`: kết quả kiểm thử với mưa mẫu.
- `outputs/lsi_molave_2020_10_26_28_utm48n.tif`, `lsi_dry_2020_10_22_24_utm48n.tif` và `lsi_so_sanh_2_ky_map.png`: kết quả chạy theo hai raster mưa đã được đưa vào pipeline.
- `outputs/metadata.json`, `bang_diem_va_trong_so.md`, `bang_diem_va_trong_so.csv`: metadata và bảng giải thích.

Mở thư mục: [Người 2 – outputs](https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_2_dia_chat_mo_hinh/outputs).

**Lưu ý quan trọng về tính xác thực:** kiểm tra mã nguồn `nguoi_2_dia_chat_mo_hinh/run.py` cho thấy polygon lithology được tạo bằng cách làm trơn DEM, chia phân vị độ cao và gán thêm điều kiện độ dốc. Sau đó các mã `Q_al`, `PR_kd`, `PZ_bg`, `FZ_tm` được gán theo các vùng được tạo ra. Vì vậy lớp này là **MOCK / SIMULATED**, không phải ranh giới địa chất được số hóa từ bản đồ địa chất khảo sát. Các tên đơn vị và mô tả trong CSV/GeoPackage không được dùng làm bằng chứng rằng các thành tạo đó phân bố đúng tại vị trí tương ứng ở Trà Leng.

Do đó, raster điểm địa chất hiện có chỉ phù hợp để kiểm thử thao tác raster hóa, căn chỉnh lưới và phép chồng lớp. Muốn kết luận địa chất thực tế, cần thay bằng bản đồ địa chất có nguồn, chú giải và tỷ lệ rõ ràng.

## 4. Dữ liệu mưa của Người 3

Các raster điểm mưa được lưu trong `nguoi_3_mua_sat_lo/outputs/`:

- `rain_score_2020_10_26_28_molave_utm48n.tif`
- `rain_score_2020_10_22_24_it_mua_utm48n.tif`

Mở thư mục: [Người 3 – outputs](https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_3_mua_sat_lo/outputs).

Khi chạy so sánh hai kỳ, chỉ thay raster mưa; giữ nguyên slope, lithology và bộ trọng số.

## 5. Công thức và trạng thái trọng số

Công thức đang được dùng trong mô hình là:

`LSI = 0.40 × S + 0.30 × L + 0.30 × R`

Trong đó S là điểm độ dốc, L là điểm lithology, R là điểm mưa. Đây là **bộ trọng số kịch bản/kiểm thử**, chưa được xem là AHP chính thức của chuyên gia.

Metadata nguồn ghi `ahp_cr = 0.0`, nhưng mã `compute_ahp_cr()` tạo ma trận tỷ số trực tiếp từ vector trọng số đầu vào. Ma trận được tạo theo cách đó tất yếu nhất quán hoàn hảo về mặt đại số; CR = 0 không phải kết quả của một quy trình hỏi ý kiến độc lập và không chứng minh bộ trọng số phù hợp thực địa. Báo cáo nên gọi đây là trọng số giả định cho thử nghiệm cho đến khi nhóm lập ma trận so sánh cặp và xác nhận.

## 6. Mở dự án QGIS có sẵn

1. Tải hoặc clone kho nguồn nhóm về máy.
2. Mở thư mục `nguoi_2_dia_chat_mo_hinh/outputs/`.
3. Mở `mo_hinh_mcda_qgis.qgs` bằng QGIS Desktop.
4. Vì dự án tham chiếu dùng đường dẫn tương đối dạng `./ten_file`, giữ các raster và GeoPackage cùng thư mục `outputs` như cấu trúc kho nguồn.
5. Nếu QGIS báo thiếu lớp, chọn lại đúng tệp trong chính thư mục đó; không đổi tên tệp nguồn.
6. Mở Processing → Graphical Modeler và nạp `landslide_mcda_3layers.model3` để kiểm tra cấu trúc mô hình. Việc tệp tồn tại không đồng nghĩa mô hình đã được xác nhận chạy thành công trên máy của người dùng.
7. Kiểm tra Layer Properties → Information của từng raster trước khi chạy lại. Ghi nhận CRS, pixel size, extent, width/height, NoData và transform.

## 7. Trạng thái bàn giao trung thực

| Hạng mục | Hiện trạng |
|---|---|
| Dữ liệu DEM/độ dốc Người 1 | Đã có trong kho nguồn |
| Lithology vector/raster | Đã có, nhưng là MOCK/SIMULATED |
| Raster mưa hai kỳ Người 3 | Đã có trong kho nguồn |
| QGIS project và Modeler | Đã có trong kho nguồn; cần mở và kiểm thử tại QGIS Desktop |
| Bản đồ LSI và raster kết quả | Đã có trong kho nguồn; là kết quả của pipeline hiện tại với lithology mô phỏng và trọng số thử nghiệm |
| Lithology thực tế có nguồn bản đồ/chú giải | Chưa được xác minh trong kho nguồn |
| AHP chính thức từ ma trận so sánh cặp được nhóm xác nhận | Chưa có |
| Ảnh chụp QGIS chứng minh đã mở/chạy trên máy người dùng | Chưa có |

**Kết luận:** có thể sử dụng bộ tệp trong kho nguồn để trình diễn quy trình kỹ thuật và kiểm thử tích hợp ba lớp. Không được diễn giải bản đồ đầu ra hiện tại như bản đồ xác suất sạt lở hoặc kết quả đánh giá địa chất thực địa đã được kiểm chứng.
