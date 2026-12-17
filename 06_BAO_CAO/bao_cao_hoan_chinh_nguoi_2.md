# Đánh giá đa tiêu chí nguy cơ sạt lở tại Trà Leng

## 1. Giới thiệu

Nghiên cứu sử dụng GIS để tổ chức dữ liệu địa hình, vật liệu nền và lượng mưa trong một quy trình đánh giá sàng lọc nguy cơ sạt lở tại Trà Leng, huyện Nam Trà My, tỉnh Quảng Nam. Phạm vi không gian theo lưới dự án: EPSG:32648, độ phân giải 30 m, kích thước 382 × 375 pixel.

## 2. Dữ liệu và quy ước

Các lớp raster tham chiếu dùng chung lưới:
- DEM: `dem_tra_leng_utm48n.tif`.
- Độ dốc: `slope_deg_utm48n.tif`.
- Điểm độ dốc: `slope_score_utm48n.tif`.
- Điểm mưa hai giai đoạn: Molave 26–28/10/2020 và kỳ ít mưa 22–24/10/2020.

Lớp thạch học trong pipeline hiện tại được **mô phỏng từ DEM đã làm trơn và ngưỡng độ dốc**. Bốn mã `Q_al`, `PR_kd`, `PZ_bg`, `FZ_tm` là nhãn quy ước của kịch bản, không phải các polygon được số hóa từ bản đồ địa chất gốc. Các điểm 2, 3, 4, 5 được giữ theo cấu hình thử nghiệm; chưa phải điểm đánh giá địa kỹ thuật.

## 3. Phương pháp

Chỉ số tổng hợp được tính:

`LSI = 0.40 × S + 0.30 × L + 0.30 × R`

Trong đó S, L, R lần lượt là điểm độ dốc, lớp thạch học và lượng mưa. Tổng trọng số bằng 1. Bộ trọng số là kịch bản được cấu hình để minh họa phương pháp chồng xếp có trọng số. Giá trị CR bằng 0 trong metadata được tạo từ ma trận tỷ lệ suy ra trực tiếp từ vector trọng số; không phải kiểm định AHP độc lập.

## 4. Quy trình GIS

1. Kiểm tra CRS, extent, độ phân giải, kích thước và affine transform của các raster.
2. Tạo lớp polygon và raster thạch học mô phỏng theo quy tắc trong script.
3. Tạo raster mưa mẫu để kiểm tra pipeline.
4. Chồng xếp ba raster bằng Raster Calculator/Weighted Overlay.
5. Chạy so sánh hai giai đoạn mưa khi các raster mưa tham chiếu sẵn có.
6. Kiểm tra NoData, thống kê min/max và hiển thị kết quả trong QGIS.

## 5. Kết quả và giới hạn

Các tệp đầu ra trong thư mục `outputs/` là sản phẩm của pipeline mô phỏng/thử nghiệm. Bản đồ LSI không được diễn giải như xác suất sạt lở hoặc bản đồ cảnh báo chính thức. Do lớp thạch học được suy sinh từ địa hình, mô hình chưa thể dùng để kết luận phân bố địa chất thực tế. Cần thay lớp mô phỏng bằng dữ liệu địa chất vector có nguồn gốc, chú giải và ranh giới đã xác minh trước khi sử dụng cho phân tích khoa học hoặc quyết định thực địa.

## 6. Kết luận

Quy trình hiện tại minh họa được cấu trúc dữ liệu, chuẩn lưới raster, cách gán điểm, công thức chồng xếp và cách xuất sản phẩm GIS. Độ tin cậy của kết quả phụ thuộc vào việc thay thế lớp thạch học mô phỏng, xác minh trọng số và kiểm định độc lập bằng điểm sạt lở thực tế.

## 7. Hình ảnh minh họa từ bộ kết quả tham chiếu

### Kết quả chạy thử với raster mưa mẫu

![Bản đồ LSI chạy thử](https://raw.githubusercontent.com/ThinhNgo96/TerraGuard3D/main/nguoi_2_dia_chat_mo_hinh/outputs/lsi_mock_test_map.png)

### So sánh hai giai đoạn mưa

![Bản đồ so sánh hai giai đoạn](https://raw.githubusercontent.com/ThinhNgo96/TerraGuard3D/main/nguoi_2_dia_chat_mo_hinh/outputs/lsi_so_sanh_2_ky_map.png)

Các hình là kết quả tham chiếu của pipeline mô phỏng; không phải bản đồ nguy cơ đã được kiểm chứng thực địa.

## 8. Tài liệu và nguồn tham khảo

1. TerraGuard3D, dữ liệu địa hình và lưới không gian dùng chung: https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_1_dia_hinh_3d/outputs
2. TerraGuard3D, cấu hình lớp thạch học và sản phẩm mô hình tham chiếu: https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_2_dia_chat_mo_hinh
3. TerraGuard3D, dữ liệu mưa và kết quả phân tích tham chiếu: https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_3_mua_sat_lo/outputs
4. ISRIC, SoilGrids 2.0: https://soilgrids.org/
5. QGIS Documentation: https://docs.qgis.org/

