# Đặc tả QGIS Graphical Modeler – landslide_mcda_3layers

## Mục đích
Tính chỉ số LSI từ raster điểm độ dốc (Người 1), raster điểm địa chất (Người 2) và raster điểm mưa (Người 3). Chạy hai lần cho hai kỳ mưa.

## Inputs
| Input | Kiểu | Ý nghĩa |
|---|---|---|
| slope_score | Raster layer | Điểm độ dốc |
| lithology_score | Raster layer | Điểm địa chất |
| rain_score | Raster layer | Điểm mưa của một kỳ |
| Ws, Wl, Wr | Number | Trọng số đã được nhóm chốt; tổng bằng 1 |
| output_lsi | Raster destination | GeoTIFF đầu ra |

## Tiền điều kiện
EPSG:32648 theo quy chuẩn nhóm; pixel 30 m; cùng extent, width/height, affine transform và pixel origin; cùng thang điểm và quy tắc NoData. Không thay NoData thành 0/1 nếu chưa có quy tắc rõ ràng. Tổng Ws+Wl+Wr=1.

## Biểu thức
`Ws * "slope_score@1" + Wl * "lithology_score@1" + Wr * "rain_score@1"`
Thay tên band theo đúng layer trong Raster Calculator. Trọng số là các giá trị đã được nhóm xác nhận; nếu phiên bản Modeler không truyền biến số vào biểu thức, nhập hằng số đã phê duyệt và ghi lại trong metadata.

## Tạo bằng giao diện
1. Processing → Graphical Modeler → New Model.
2. Đặt tên `landslide_mcda_3layers`, group `TerraGuard3D`.
3. Tạo ba Raster Layer inputs và các Number inputs cho trọng số.
4. Thêm Raster Calculator, nhập biểu thức, khai báo GeoTIFF output.
5. Lưu model thành `landslide_mcda_3layers.model3`.
6. Chạy với raster mưa Molave; lưu `lsi_molave_2020_10_26_28_utm48n.tif`.
7. Chạy lại với raster mưa đối chứng; lưu tên file có ngày chính xác Người 3 xác nhận.

## Kiểm thử và kiểm soát
Chạy thử với mock rain và gắn hậu tố TEST. Khi chạy chính thức, chỉ thay rain_score; slope, lithology, weights giữ nguyên. Kiểm tra CRS, grid, min/max/mean, pixel hợp lệ và NoData. LSI là chỉ số sàng lọc tương đối, không phải xác suất. Chỉ phân cấp bản đồ sau khi thống nhất ngưỡng và áp dụng cùng ngưỡng cho cả hai kỳ.