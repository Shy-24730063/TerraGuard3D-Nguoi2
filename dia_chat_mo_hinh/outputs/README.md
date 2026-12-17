# Sản phẩm đầu ra

Khi chạy `python dia_chat_mo_hinh/run.py`, chương trình tạo:

| Tệp | Nội dung |
|---|---|
| `lithology_tra_leng.gpkg` | Polygon thạch học mô phỏng từ DEM/độ dốc |
| `lithology_score_utm48n.tif` | Raster điểm lớp mô phỏng |
| `mock_rain_score_utm48n.tif` | Raster mưa mẫu để kiểm thử |
| `lsi_mock_test_utm48n.tif` | Raster LSI chạy với mưa mẫu |
| `lsi_mock_test_map.png` | Bản đồ LSI chạy thử |
| `lsi_molave_2020_10_26_28_utm48n.tif` | LSI cho giai đoạn mưa Molave |
| `lsi_dry_2020_10_22_24_utm48n.tif` | LSI cho giai đoạn ít mưa |
| `lsi_so_sanh_2_ky_map.png` | Bản đồ so sánh hai giai đoạn |
| `landslide_mcda_3layers.model3` | QGIS Processing Model |
| `mo_hinh_mcda_qgis.qgs` | Dự án QGIS |
| `bang_diem_va_trong_so.md/.csv` | Bảng điểm, trọng số và giới hạn |
| `metadata.json` | Metadata, cấu hình và trạng thái dữ liệu |

Các ảnh/raster tham chiếu đã được tạo trong dự án nguồn có thể xem tại:
- [Thư mục đầu ra mô hình](https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_2_dia_chat_mo_hinh/outputs)

**Lưu ý:** các kết quả LSI phụ thuộc lớp thạch học mô phỏng. Không sử dụng chúng như bản đồ cảnh báo chính thức hoặc xác suất sạt lở.
