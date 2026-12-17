# TerraGuard3D – Trà Leng

Đồ án GIS 3D về đánh giá sàng lọc nguy cơ sạt lở tại Trà Leng, huyện Nam Trà My, tỉnh Quảng Nam.

## Phạm vi dự án

- Chuẩn lưới raster: EPSG:32648, pixel 30 m, kích thước 382 × 375.
- Dữ liệu địa hình: DEM, độ dốc và raster điểm độ dốc.
- Dữ liệu vật liệu nền: lớp thạch học mô phỏng để kiểm thử quy trình.
- Dữ liệu mưa: hai giai đoạn tháng 10/2020.
- Phương pháp tích hợp: chồng xếp đa tiêu chí theo trọng số.

## Thành phần chính

- [Mô hình địa chất và chồng xếp đa tiêu chí](dia_chat_mo_hinh/README.md)
- [Báo cáo kỹ thuật](dia_chat_mo_hinh/bao_cao_ky_thuat.md)
- [Chuẩn lưới không gian](shared/grid_contract.py)
- [Dữ liệu địa hình đầu vào](data/terrain/README.md)
- [Dữ liệu lượng mưa đầu vào](data/rainfall/README.md)

## Chuẩn bị và chạy

Từ thư mục gốc repository, chạy:

```bash
python prepare_inputs.py
pip install -r dia_chat_mo_hinh/requirements.txt
python dia_chat_mo_hinh/run.py
```

Có thể mở `dia_chat_mo_hinh/outputs/mo_hinh_mcda_qgis.qgs` trong QGIS Desktop và nạp `dia_chat_mo_hinh/outputs/landslide_mcda_3layers.model3` trong Processing Modeler.

## Giới hạn dữ liệu

Lớp thạch học hiện có được tạo mô phỏng từ DEM và độ dốc, không phải bản đồ địa chất khảo sát hoặc polygon số hóa từ bản đồ địa chất gốc. Raster mưa mẫu dùng để kiểm thử pipeline. Trọng số 0,40/0,30/0,30 là bộ trọng số kịch bản; CR=0 được suy ra từ ma trận tỷ lệ tạo trực tiếp từ vector trọng số, không phải đánh giá chuyên gia độc lập. LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở.


## Kiểm thử và xác nhận trên máy

- [Hướng dẫn kiểm tra và chạy QGIS Desktop](docs/kiem_tra_va_chay_qgis.md)
- [Kiểm tra tự động các đầu ra GIS](tests/validate_outputs.py)
- GitHub Actions: tab **Actions** → **GIS pipeline validation** → **Run workflow** để thực thi pipeline và tạo artifact đầu ra.
