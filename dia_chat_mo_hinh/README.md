# Mô hình địa chất và chồng xếp đa tiêu chí

## Phạm vi

Khu vực nghiên cứu: Trà Leng, Nam Trà My, Quảng Nam. Lưới chuẩn: EPSG:32648, 30 m, 382 × 375 pixel.

## Cấu trúc

- `config.json`: tham số vùng nghiên cứu, trọng số và ngưỡng phân lớp.
- `inputs/lithology_rules.csv`: nhãn lớp và điểm dùng trong kịch bản.
- `inputs/ahp_weights.csv`: trọng số các yếu tố.
- `inputs/soilgrids_clay_sample.json`: giá trị mẫu tham chiếu độ sét.
- `run.py`: tạo lớp thạch học mô phỏng, raster mưa mẫu, LSI và tệp QGIS.
- `outputs/`: raster, GeoPackage, bản đồ, bảng điểm, metadata và QGIS Modeler.

## Dữ liệu cần đặt trước khi chạy

Đặt các raster đầu vào đúng đường dẫn:

- `data/terrain/outputs/dem_tra_leng_utm48n.tif`
- `data/terrain/outputs/slope_deg_utm48n.tif`
- `data/terrain/outputs/slope_score_utm48n.tif`
- `data/rainfall/outputs/rain_score_2020_10_26_28_molave_utm48n.tif`
- `data/rainfall/outputs/rain_score_2020_10_22_24_it_mua_utm48n.tif`

Nguồn tệp và hướng dẫn tải/copy được ghi tại `data/terrain/README.md` và `data/rainfall/README.md`.

## Chạy

Cài các thư viện trong `requirements.txt`, sau đó từ thư mục gốc repository chạy:

```bash
python dia_chat_mo_hinh/run.py
```

Có thể dùng QGIS Desktop để mở `outputs/mo_hinh_mcda_qgis.qgs` và `outputs/landslide_mcda_3layers.model3`.

## Diễn giải kết quả

**Lớp thạch học hiện tại là dữ liệu mô phỏng từ DEM và độ dốc, không phải bản đồ địa chất thực.** Raster mưa mẫu cũng là dữ liệu giả lập để kiểm tra pipeline. Các bản đồ LSI trong thư mục đầu ra chỉ là kết quả thử nghiệm, không phải xác suất sạt lở hoặc cảnh báo chính thức.

Trọng số 0,40/0,30/0,30 là bộ trọng số kịch bản. CR=0 xuất hiện do ma trận tỷ lệ được tạo trực tiếp từ vector trọng số, không phải bằng chứng về tính nhất quán của đánh giá chuyên gia.
