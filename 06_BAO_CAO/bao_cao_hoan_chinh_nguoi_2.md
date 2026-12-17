# ĐÁNH GIÁ SÀNG LỌC NGUY CƠ SẠT LỞ TẠI TRÀ LENG BẰNG GIS

## TÓM TẮT

Báo cáo trình bày quy trình tổ chức dữ liệu và chồng xếp đa tiêu chí phục vụ đánh giá sàng lọc nguy cơ sạt lở tại Trà Leng, huyện Nam Trà My, tỉnh Quảng Nam. Mô hình sử dụng ba nhóm yếu tố gồm độ dốc địa hình, lớp thạch học và lượng mưa. Các lớp raster được thiết kế theo cùng lưới không gian EPSG:32648, độ phân giải 30 m và kích thước 382 × 375 pixel.

Bộ trọng số đang dùng là 0,40 cho độ dốc, 0,30 cho thạch học và 0,30 cho lượng mưa. Chỉ số tổng hợp được tính theo phương pháp weighted overlay. Cần lưu ý lớp thạch học trong pipeline hiện tại được mô phỏng từ DEM và độ dốc nhằm kiểm thử quy trình; đây không phải bản đồ địa chất khảo sát hoặc polygon số hóa từ bản đồ địa chất gốc. Vì vậy, các bản đồ LSI là kết quả thử nghiệm phương pháp, không phải bản đồ cảnh báo chính thức.

## CHƯƠNG 1. GIỚI THIỆU

### 1.1. Bối cảnh

Sạt lở đất ở khu vực miền núi chịu ảnh hưởng tổng hợp của địa hình, đặc điểm vật liệu nền, cấu trúc địa chất, điều kiện nước và hoạt động của con người. Độ dốc lớn có thể làm tăng thành phần lực gây trượt; mưa lớn hoặc kéo dài có thể làm tăng độ bão hòa và áp lực nước lỗ rỗng; đặc điểm vật liệu nền có thể ảnh hưởng đến sức kháng cắt và quá trình phong hóa.

GIS cho phép chuẩn hóa các lớp dữ liệu không gian về cùng hệ tọa độ và lưới raster, sau đó thực hiện phép chồng xếp theo từng pixel. Cách tiếp cận này phù hợp với bài toán đánh giá sàng lọc ở quy mô khu vực khi các giả định và giới hạn dữ liệu được công bố rõ ràng.

### 1.2. Mục tiêu

- Tổ chức dữ liệu địa hình, thạch học và lượng mưa trên cùng lưới không gian.
- Xây dựng bảng quy ước lớp thạch học và điểm số để kiểm thử mô hình.
- Thiết lập công thức chồng xếp ba yếu tố theo trọng số.
- Tạo đầu ra GeoTIFF, GeoPackage, bản đồ PNG và dự án QGIS.
- Kiểm tra các điều kiện kỹ thuật trước khi phân tích và nêu rõ giới hạn của kết quả.

### 1.3. Phạm vi nghiên cứu

Khu vực nghiên cứu là Trà Leng, huyện Nam Trà My, tỉnh Quảng Nam. Phạm vi lưới theo cấu hình dự án có hộp giới hạn WGS84 từ 108.01°E, 15.16°N đến 108.115°E, 15.26°N. Hệ tọa độ phẳng sử dụng WGS 84 / UTM Zone 48N (EPSG:32648).

## CHƯƠNG 2. DỮ LIỆU VÀ CHUẨN KHÔNG GIAN

### 2.1. Quy chuẩn raster

| Thuộc tính | Giá trị |
|---|---|
| Hệ tọa độ | EPSG:32648 |
| Kích thước pixel | 30 m × 30 m |
| Số cột | 382 |
| Số hàng | 375 |
| Phạm vi UTM | 823320 – 834780 m E; 1678230 – 1689480 m N |
| Tổng số pixel | 143.250 |

Các raster phải có cùng CRS, width, height, affine transform và pixel origin. Việc chỉ có cùng độ phân giải nhưng khác extent hoặc vị trí pixel vẫn có thể làm sai kết quả chồng xếp.

### 2.2. Dữ liệu địa hình

Các lớp địa hình đầu vào gồm:
- `dem_tra_leng_utm48n.tif`: mô hình số độ cao.
- `slope_deg_utm48n.tif`: độ dốc tính từ DEM.
- `slope_score_utm48n.tif`: raster điểm độ dốc theo thang 1–5.

Metadata tham chiếu ghi nhận cao độ DEM khoảng 162,3–1.712,0 m, trung bình khoảng 715,0 m; độ dốc trung bình khoảng 23,9° và giá trị lớn nhất khoảng 61,5°. Đây là thống kê của bộ raster tham chiếu, không thay thế kiểm tra lại tệp đầu vào tại máy chạy.

### 2.3. Dữ liệu lượng mưa

Hai giai đoạn được dùng để so sánh:
- Giai đoạn bão Molave: 26–28/10/2020.
- Giai đoạn ít mưa: 22–24/10/2020.

Metadata dữ liệu tham chiếu ghi nhận lượng mưa trung bình khu vực lần lượt khoảng 277,6 mm và 0,6 mm; giá trị cực đại lần lượt khoảng 314,9 mm và 0,9 mm. Hai raster điểm mưa được lưu trên cùng lưới chuẩn. Trước khi chạy mô hình phải kiểm tra lại metadata, đơn vị, thời gian tích lũy, CRS và NoData.

### 2.4. Dữ liệu thạch học và trạng thái mô phỏng

Cấu hình mô hình hiện có bốn mã lớp:

| Mã | Tên quy ước | Điểm |
|---|---|---:|
| `Q_al` | Trầm tích sườn tích – aluvi thung lũng Sông Leng | 2 |
| `PR_kd` | Đá phiến kết tinh hệ tầng Khâm Đức | 3 |
| `PZ_bg` | Granitoid phức hệ Bến Giằng – Quế Sơn | 4 |
| `FZ_tm` | Đới dập vỡ kiến tạo – đứt gãy Trà My – Trà Leng | 5 |

**Giới hạn bắt buộc:** script tạo các vùng lớp bằng cách làm trơn DEM, chia phân vị cao độ và áp dụng ngưỡng độ dốc. Sau đó, các vùng được gán nhãn theo bốn mã cấu hình. Do đó, polygon và raster thạch học hiện tại là dữ liệu mô phỏng để kiểm thử pipeline. Các mã trên không xác nhận sự hiện diện, vị trí hay ranh giới thực tế của các thành tạo địa chất tại từng pixel. Điểm 2–5 là điểm kịch bản, không phải kết quả đo cơ lý hoặc đánh giá địa kỹ thuật.

Giá trị độ sét 38,1% được lưu như thông tin mẫu tham chiếu SoilGrids. Trong script hiện tại, giá trị này được ghi vào metadata; không được sử dụng như một raster độ sét theo pixel để phân loại thạch học.

## CHƯƠNG 3. PHƯƠNG PHÁP PHÂN TÍCH

### 3.1. Chuẩn hóa dữ liệu

1. Nạp DEM, raster độ dốc và raster điểm độ dốc.
2. Đọc CRS, kích thước, affine transform và phạm vi.
3. Đọc các raster mưa của hai giai đoạn.
4. So sánh CRS, width, height và affine transform với lưới chuẩn.
5. Dừng xử lý nếu có raster không khớp lưới hoặc sai kích thước.

Script kiểm tra CRS, số hàng/cột và transform trước khi thực hiện weighted overlay. Các giá trị NoData vẫn cần được kiểm tra khi mở raster trong QGIS và khi đánh giá thống kê đầu ra.

### 3.2. Tạo lớp thạch học mô phỏng

Quy trình trong script:
1. Làm trơn DEM bằng bộ lọc Gaussian với sigma = 4.
2. Tính các phân vị cao độ 22% và 78%.
3. Gán mã vùng theo các khoảng phân vị.
4. Áp dụng điều kiện độ dốc từ 27° để tạo lớp quy ước thứ tư.
5. Chuyển các vùng raster thành polygon, gộp hình học và lưu GeoPackage.
6. Gán điểm theo bảng `inputs/lithology_rules.csv` và xuất GeoTIFF.

Đây là quy trình tạo dữ liệu mô phỏng, không phải phương pháp suy đoán địa chất được chấp nhận để lập bản đồ địa chất thực tế.

### 3.3. Trọng số và công thức

Bộ trọng số được cấu hình như sau:

| Yếu tố | Ký hiệu | Trọng số |
|---|---|---:|
| Độ dốc | S | 0,40 |
| Thạch học | L | 0,30 |
| Lượng mưa | R | 0,30 |
| **Tổng** | | **1,00** |

Công thức chỉ số tổng hợp:

`LSI = 0.40 × S + 0.30 × L + 0.30 × R`

Trong đó S, L và R là raster điểm từ 1 đến 5. LSI cũng nằm trong khoảng 1–5 khi các đầu vào hợp lệ và trọng số không âm, có tổng bằng 1.

Bộ trọng số trên được giữ theo cấu hình mô hình tham chiếu và được xem là trọng số kịch bản. Hàm tính CR hiện tại tạo ma trận tỷ lệ trực tiếp từ vector trọng số, vì vậy CR bằng 0 là hệ quả toán học của cách dựng ma trận. Không được diễn giải CR này là bằng chứng về đánh giá chuyên gia độc lập hoặc xác nhận rằng bộ trọng số đã được kiểm định AHP chính thức. Muốn thực hiện AHP chính thức cần thu thập ma trận so sánh cặp độc lập, tính vector trọng số và kiểm tra CI/CR từ ma trận đó.

### 3.4. Phân cấp LSI

Ngưỡng phân lớp đang được cấu hình:
- Thấp: LSI < 2,2.
- Trung bình: 2,2 ≤ LSI < 3,0.
- Cao: 3,0 ≤ LSI < 3,8.
- Rất cao: LSI ≥ 3,8.

Các ngưỡng này là quy ước phân lớp của kịch bản. Cần đánh giá độ nhạy và hiệu chỉnh bằng dữ liệu kiểm kê sạt lở độc lập trước khi dùng trong nghiên cứu dự báo.

## CHƯƠNG 4. QUY TRÌNH THỰC HIỆN VÀ SẢN PHẨM

### 4.1. Chuẩn bị dữ liệu

Từ thư mục gốc repository, chạy:

```bash
python prepare_inputs.py
```

Script tải DEM, độ dốc, raster điểm độ dốc và hai raster điểm mưa vào đúng cấu trúc thư mục. Sau đó cài thư viện:

```bash
pip install -r dia_chat_mo_hinh/requirements.txt
```

### 4.2. Chạy pipeline

```bash
python dia_chat_mo_hinh/run.py
```

Chương trình tạo lớp polygon thạch học mô phỏng, raster điểm thạch học, raster mưa mẫu, LSI chạy thử, LSI cho hai giai đoạn mưa, bảng điểm, metadata, mô hình Processing Model và dự án QGIS.

### 4.3. Làm việc trong QGIS Desktop

1. Mở QGIS Desktop.
2. Mở dự án `dia_chat_mo_hinh/outputs/mo_hinh_mcda_qgis.qgs` sau khi pipeline đã tạo đủ các tệp đầu ra.
3. Kiểm tra các lớp raster và GeoPackage có đường dẫn hợp lệ.
4. Mở Processing Toolbox → Graphical Modeler.
5. Nạp mô hình `landslide_mcda_3layers.model3`.
6. Chọn ba raster đầu vào: điểm độ dốc, điểm thạch học và điểm mưa.
7. Chạy mô hình, lưu raster đầu ra và kiểm tra min/max, histogram, NoData.
8. Đối chiếu kết quả với raster LSI được xuất từ script.

Không cần sử dụng SQL hoặc PostgreSQL cho quy trình này.

### 4.4. Sản phẩm đầu ra

| Tệp | Mục đích |
|---|---|
| `lithology_tra_leng.gpkg` | Polygon lớp thạch học mô phỏng |
| `lithology_score_utm48n.tif` | Raster điểm thạch học |
| `mock_rain_score_utm48n.tif` | Raster mưa mẫu |
| `lsi_mock_test_utm48n.tif` | LSI chạy thử với mưa mẫu |
| `lsi_mock_test_map.png` | Bản đồ LSI chạy thử |
| `lsi_molave_2020_10_26_28_utm48n.tif` | LSI giai đoạn Molave |
| `lsi_dry_2020_10_22_24_utm48n.tif` | LSI giai đoạn ít mưa |
| `lsi_so_sanh_2_ky_map.png` | Bản đồ so sánh hai giai đoạn |
| `landslide_mcda_3layers.model3` | Mô hình QGIS Processing Model |
| `mo_hinh_mcda_qgis.qgs` | Dự án QGIS |
| `metadata.json` | Thông tin cấu hình và trạng thái dữ liệu |

### 4.5. Hình ảnh kết quả tham chiếu

**Bản đồ LSI chạy thử với raster mưa mẫu**

![Bản đồ LSI chạy thử](https://raw.githubusercontent.com/ThinhNgo96/TerraGuard3D/main/nguoi_2_dia_chat_mo_hinh/outputs/lsi_mock_test_map.png)

**So sánh hai giai đoạn mưa**

![Bản đồ so sánh hai giai đoạn](https://raw.githubusercontent.com/ThinhNgo96/TerraGuard3D/main/nguoi_2_dia_chat_mo_hinh/outputs/lsi_so_sanh_2_ky_map.png)

Các hình trên là hình kết quả tham chiếu của pipeline hiện có. Khi chạy lại trên máy, cần dùng ảnh và raster vừa sinh ra trong thư mục đầu ra của lần chạy đó.

## CHƯƠNG 5. ĐÁNH GIÁ VÀ GIỚI HẠN

### 5.1. Điểm hoàn thành

- Có quy ước lưới không gian thống nhất EPSG:32648, 30 m, 382 × 375.
- Có cấu hình các lớp đầu vào và trọng số.
- Có script tải raster đầu vào và pipeline xử lý.
- Có bước kiểm tra sự khớp lưới trước khi chồng xếp.
- Có công thức LSI, bảng điểm, metadata, mô hình QGIS và hướng dẫn mở trong QGIS Desktop.
- Có bản đồ kết quả tham chiếu để minh họa cách trình bày.

### 5.2. Hạn chế

- Lớp thạch học được mô phỏng từ DEM và độ dốc; chưa phải dữ liệu địa chất khảo sát.
- Điểm thạch học là điểm kịch bản; chưa dựa trên thí nghiệm cường độ đá, chỉ số phong hóa, mật độ khe nứt hoặc chiều dày vỏ phong hóa.
- Trọng số 0,40/0,30/0,30 chưa được xác lập bằng đánh giá chuyên gia độc lập.
- CR=0 hiện tại không phải kết quả kiểm định AHP chính thức.
- Raster mưa mẫu chỉ phục vụ kiểm thử; cần phân biệt với raster mưa của hai giai đoạn tham chiếu.
- Chưa thực hiện kiểm định độ chính xác bằng tập điểm sạt lở độc lập trong báo cáo này.
- Tệp QGIS cần được mở và kiểm tra trên máy cài QGIS thực tế; không khẳng định kiểm thử giao diện thành công nếu chưa có log hoặc ảnh chụp phiên chạy.

### 5.3. Hướng cải thiện

Khi có dữ liệu địa chất vector đã xác minh, cần thay lớp mô phỏng bằng polygon địa chất gốc, giữ nguyên mã địa tầng, kiểm tra chú giải và gán điểm dựa trên bằng chứng về phong hóa, nứt nẻ và tính chất cơ lý. Sau đó raster hóa theo lưới chuẩn và chạy lại mô hình. Có thể đánh giá độ nhạy với nhiều bộ trọng số, so sánh các ngưỡng phân lớp và kiểm định bằng điểm sạt lở thực tế.

## KẾT LUẬN

Quy trình đã thiết lập được cấu trúc dữ liệu, chuẩn lưới raster, bảng quy ước điểm, công thức chồng xếp ba yếu tố, script xử lý và các sản phẩm GIS cần thiết để minh họa phương pháp. Bộ dữ liệu hiện tại phù hợp cho mục đích thực hành và kiểm thử pipeline. Do lớp thạch học là mô phỏng và trọng số là kịch bản, kết quả LSI không được xem là bản đồ địa chất thực tế, xác suất sạt lở hoặc cảnh báo chính thức.

## TÀI LIỆU THAM KHẢO

1. TerraGuard3D, dữ liệu địa hình và lưới không gian: https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_1_dia_hinh_3d/outputs
2. TerraGuard3D, cấu hình lớp thạch học và sản phẩm mô hình tham chiếu: https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_2_dia_chat_mo_hinh
3. TerraGuard3D, dữ liệu mưa và sản phẩm tham chiếu: https://github.com/ThinhNgo96/TerraGuard3D/tree/main/nguoi_3_mua_sat_lo/outputs
4. ISRIC, SoilGrids: https://soilgrids.org/
5. QGIS Documentation: https://docs.qgis.org/
