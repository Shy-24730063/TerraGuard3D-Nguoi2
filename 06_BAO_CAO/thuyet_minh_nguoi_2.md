# THUYẾT MINH PHẦN NGƯỜI 2 – ĐỊA CHẤT VÀ MÔ HÌNH

## 1. Giới thiệu và phạm vi
Đồ án ứng dụng GIS 3D hỗ trợ đánh giá nguy cơ sạt lở đất tại Trà Leng, huyện Nam Trà My, tỉnh Quảng Nam. Người 2 phụ trách lớp địa chất (Lithology), raster điểm địa chất và mô hình phân tích đa tiêu chí kết hợp độ dốc – địa chất – lượng mưa. Phạm vi và quy chuẩn không gian thống nhất với Người 1.

## 2. Mục tiêu
- Tiếp nhận, kiểm tra và chuẩn hóa dữ liệu Lithology.
- Phân nhóm thạch học, chấm điểm 1–5 có căn cứ.
- Raster hóa điểm địa chất thành GeoTIFF.
- Tích hợp raster điểm độ dốc của Người 1 và raster điểm mưa của Người 3.
- Xây dựng QGIS Graphical Modeler, chạy hai kịch bản mưa và lập bản đồ kết quả.

## 3. Vai trò địa chất
Thành phần thạch học, mức độ gắn kết, phong hóa, phân phiến và nứt nẻ có thể ảnh hưởng đến độ bền vật liệu và ổn định mái dốc. Vật liệu rời hoặc đá yếu/phong hóa thường được xem là bất lợi hơn đá gắn kết tốt. Tuy nhiên, điều kiện thực tế còn phụ thuộc cấu trúc địa chất, nước ngầm, địa hình, thảm phủ và hoạt động con người. Điểm địa chất là điểm sàng lọc tương đối, không phải xác suất sạt lở.

## 4. Dữ liệu và tích hợp
| Dữ liệu | Thành viên | Vai trò |
|---|---|---|
| Ranh giới Trà Leng, DEM, slope score | Người 1 | Phạm vi và tiêu chí địa hình |
| Lithology và lithology score | Người 2 | Tiêu chí địa chất |
| Rain score kỳ Molave | Người 3 | Kịch bản mưa lớn |
| Rain score kỳ ít mưa | Người 3 | Kịch bản đối chứng |

Quy chuẩn nhóm khai báo: EPSG:32648, pixel 30 m, 382 cột × 375 hàng. Phải kiểm tra trực tiếp CRS, extent, width/height, affine transform, pixel origin và NoData của từng raster; cùng CRS và độ phân giải vẫn chưa đảm bảo cùng lưới.

## 5. Quy trình xử lý Lithology bằng QGIS
1. Thêm lớp Lithology và ranh giới Trà Leng vào QGIS; kiểm tra CRS, trường mã, tên đơn vị và chú giải.
2. Dùng Export → Save Features As để lưu GeoPackage, CRS EPSG:32648.
3. Nếu cần, dùng Processing → Clip cắt theo ranh giới nghiên cứu.
4. Giữ nguyên mã và thuộc tính nguồn; dùng Field Calculator tạo `rock_group`, `score`, `score_basis`, `source_ref`.
5. Gán điểm theo chú giải địa chất và bảng đối chiếu đã thống nhất; không suy ra loại đá từ DEM.
6. Dùng GDAL → Rasterize (vector to raster), chọn trường `score`, pixel 30 m và extent theo raster slope chuẩn.
7. Với raster phân loại cần căn chỉnh, dùng Nearest neighbour. Kiểm tra lại grid và NoData.
8. Lưu `lithology_tra_leng.gpkg` và `lithology_score_utm48n.tif`.

## 6. Thang điểm địa chất
| Điểm | Mức độ bất lợi tương đối | Nguyên tắc |
|---:|---|---|
| 1 | Rất thấp | Đá gắn kết tốt, tương đối bền theo tài liệu |
| 2 | Thấp | Nhóm đá tương đối bền, ít đặc tính bất lợi được ghi nhận |
| 3 | Trung bình | Đặc tính trung gian hoặc thông tin còn hạn chế |
| 4 | Cao | Đá yếu/phong hóa/phân phiến/nứt nẻ được tài liệu ghi nhận |
| 5 | Rất cao | Vật liệu rời hoặc đơn vị rất bất lợi được nguồn xác nhận |

Đây là khung phân cấp, không phải bảng gán điểm cho mã địa chất cụ thể. Chỉ gán điểm khi có chú giải phù hợp. Nếu dùng lớp giả lập của repository nhóm, phải ghi MOCK/SIMULATED và chỉ dùng kiểm thử.

## 7. Trọng số AHP
Ba tiêu chí gồm độ dốc S, địa chất L và mưa R. AHP phải bắt đầu từ ma trận so sánh cặp được nhóm xác nhận, sau đó tính vector trọng số, lambda_max, CI và CR. Với n=3, RI thường dùng là 0,58; CI=(lambda_max−n)/(n−1), CR=CI/RI. CR < 0,10 là ngưỡng tham khảo. Không tạo ma trận ngược từ bộ trọng số có sẵn rồi tuyên bố CR=0 là bằng chứng đánh giá chuyên gia. Nếu chưa có đánh giá chuyên môn, phải ghi rõ trọng số là giả định phục vụ thử nghiệm.

## 8. Mô hình ba lớp
Công thức: **LSI = Ws × S + Wl × L + Wr × R**. S là raster điểm độ dốc; L là raster điểm địa chất; R là raster điểm mưa. Ba raster phải cùng lưới, thang điểm và quy tắc NoData. Trong Processing → Graphical Modeler, tạo ba Raster Layer inputs, thêm Raster Calculator, nhập biểu thức có trọng số và khai báo GeoTIFF output. Lưu `landslide_mcda_3layers.model3`. Chạy lần lượt với raster mưa kỳ Molave và kỳ đối chứng; giữ nguyên slope, lithology và trọng số, chỉ thay raster mưa.

## 9. Kiểm thử và trình bày
Dùng raster mưa mock để kiểm tra luồng xử lý, đặt tên TEST/MOCK. Sau đó chạy dữ liệu hai kỳ của Người 3. Kiểm tra min/max/mean, số pixel hợp lệ, NoData và alignment. Hai bản đồ phải dùng cùng bộ ngưỡng phân cấp và bố cục gồm tiêu đề, chú giải, tỷ lệ, mũi tên Bắc, nguồn dữ liệu và thời kỳ phân tích. Không kết luận quan hệ nhân quả chỉ từ LSI; cần đối chiếu dữ liệu vết sạt lở và nêu giới hạn.

## 10. Sản phẩm bàn giao
| Sản phẩm | Định dạng |
|---|---|
| Lithology đã chuẩn hóa | GPKG |
| Bảng mã – nhóm – điểm – căn cứ | CSV/XLSX |
| Raster điểm địa chất | TIF |
| Ma trận AHP và CR | CSV/MD |
| Mô hình ba lớp | MODEL3 |
| Dự án QGIS | QGZ |
| Hai raster LSI | TIF |
| Bản đồ và minh chứng | PNG/PDF |

## 11. Hạn chế và kết luận
Kết quả phụ thuộc chất lượng bản đồ địa chất, tỷ lệ dữ liệu, cách phân loại điểm, trọng số và độ tin cậy của mưa. Raster 30 m không mô tả mọi biến đổi ở quy mô sườn dốc. MCDA là công cụ sàng lọc không gian, không thay thế khảo sát địa chất công trình hoặc đánh giá địa kỹ thuật. Nếu dùng dữ liệu Lithology mô phỏng, kết quả chỉ minh họa workflow, không phải kết luận địa chất thực địa. Quy trình được thiết kế thực hiện bằng giao diện QGIS, lưu bằng GeoPackage/GeoTIFF, không sử dụng SQL.