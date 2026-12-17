# Kiểm tra và chạy dự án trong QGIS Desktop

## A. Tải mã nguồn và dữ liệu

1. Mở repository, chọn **Code → Download ZIP** hoặc clone repository về máy.
2. Giải nén vào thư mục không có dấu tiếng Việt hoặc ký tự đặc biệt trong đường dẫn, ví dụ `D:\GIS\TerraGuard3D-Nguoi2`.
3. Cài Python 3.11 (nếu chạy pipeline bằng Python) và QGIS Desktop 3.34 trở lên.
4. Mở Terminal tại thư mục gốc dự án và chạy:

```bash
python -m pip install -r dia_chat_mo_hinh/requirements.txt
python prepare_inputs.py
python dia_chat_mo_hinh/run.py
```

Không đóng Terminal khi script đang tải raster hoặc xử lý dữ liệu. Chỉ tiếp tục khi xuất hiện thông báo hoàn thành và không có Traceback.

## B. Kiểm tra sản phẩm đầu ra

Trong `dia_chat_mo_hinh/outputs/`, cần có:
- `lithology_tra_leng.gpkg`
- `lithology_score_utm48n.tif`
- `lsi_mock_test_utm48n.tif` và `lsi_mock_test_map.png`
- `lsi_molave_2020_10_26_28_utm48n.tif`
- `lsi_dry_2020_10_22_24_utm48n.tif`
- `lsi_so_sanh_2_ky_map.png`
- `landslide_mcda_3layers.model3`
- `mo_hinh_mcda_qgis.qgs`
- `metadata.json`

Chạy kiểm tra tự động:

```bash
python tests/validate_outputs.py
```

Kết quả mong đợi: `PASS: output files, raster grids, value ranges, GeoPackage, QGIS sources and model XML.`

## C. Mở dự án QGIS

1. Mở QGIS Desktop.
2. Chọn **Project → Open**.
3. Mở `dia_chat_mo_hinh/outputs/mo_hinh_mcda_qgis.qgs`.
4. Quan sát bảng Layers. Các lớp đầu vào gồm DEM, độ dốc, điểm độ dốc, hai raster mưa; các lớp đầu ra gồm điểm thạch học và LSI.
5. Nếu có biểu tượng dấu chấm than hoặc lớp không hiển thị, nhấp phải lớp → **Repair Data Source…** và trỏ lại đúng tệp trong thư mục dự án.
6. Nhấp phải từng raster → **Properties → Information** để xác nhận CRS EPSG:32648, pixel 30 m và kích thước 382 × 375.
7. Bật/tắt từng lớp để kiểm tra trực quan. Không bật đồng thời nhiều raster phủ kín bản đồ; để LSI ở trên cùng khi trình bày.

## D. Mở và kiểm tra mô hình Processing Modeler

1. Mở **Processing → Model Designer**.
2. Chọn **Open Model** (Ctrl+O).
3. Chọn `dia_chat_mo_hinh/outputs/landslide_mcda_3layers.model3`.
4. Chọn **Validate Model**. QGIS phải nhận diện được ba raster đầu vào và thuật toán GDAL Raster Calculator.
5. Chọn **Run Model** (F5), lần lượt chỉ định:
   - `slope_score_utm48n.tif`
   - `lithology_score_utm48n.tif`
   - raster mưa cần phân tích.
6. Đặt đường dẫn đầu ra LSI vào thư mục riêng, ví dụ `outputs/qgis_model_lsi_molave.tif`.
7. Chạy mô hình và kiểm tra raster đầu ra có cùng CRS, kích thước, độ phân giải và extent với lưới chuẩn.

Công thức mô hình: `A × 0.40 + B × 0.30 + C × 0.30`.

Tài liệu QGIS xác nhận Model Designer có chức năng Validate Model, Run Model và mở/lưu mô hình định dạng `.model3`: https://docs.qgis.org/3.44/en/docs/user_manual/processing/modeler.html

## E. Chụp minh chứng để đưa vào báo cáo

Cần chụp tối thiểu:
1. QGIS mở dự án, bảng Layers hiển thị đủ raster đầu vào/đầu ra.
2. Bản đồ LSI giai đoạn Molave.
3. Bản đồ LSI giai đoạn ít mưa.
4. Cửa sổ Model Designer hiển thị 3 input và Raster Calculator.
5. Kết quả Validate Model thành công.
6. Hộp thoại kết quả Run Model hoặc Processing Log sau khi chạy thành công.

Ảnh chụp phải lấy từ phiên QGIS thực tế trên máy; không dùng ảnh minh họa trong báo cáo làm bằng chứng rằng mô hình đã chạy.

## F. Phân biệt kết quả mô phỏng và kết quả địa chất thực

Lớp thạch học hiện tại được tạo bằng quy tắc mô phỏng từ DEM/độ dốc. Bốn mã lớp và điểm 2–5 chỉ là cấu hình kịch bản, không phải bản đồ địa chất đã khảo sát. LSI vì vậy là kết quả thực hành phương pháp, không phải xác suất sạt lở hay cảnh báo chính thức.
