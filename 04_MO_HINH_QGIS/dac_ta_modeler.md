# Đặc tả QGIS Graphical Modeler: landslide_mcda_3layers

## Mục tiêu

Tạo chỉ số sàng lọc bằng chồng xếp có trọng số ba raster điểm: độ dốc, địa chất và lượng mưa.

## Đầu vào

1. Raster điểm độ dốc từ Người 1.
2. `lithology_score_utm48n.tif` từ Người 2.
3. Raster điểm mưa từ Người 3.

Tên file là quy ước; thay bằng tên thực tế khi nhận dữ liệu.

## Các bước xây dựng model

1. Mở Processing > Graphical Modeler, tạo model `landslide_mcda_3layers`.
2. Thêm ba Raster Layer inputs.
3. Căn chỉnh raster về cùng grid bằng Align Rasters (nếu cần), chọn raster tham chiếu sau khi nhóm xác nhận.
4. Thêm các tham số số thực `Ws`, `Wl`, `Wr`; xác nhận tổng bằng 1.
5. Dùng Raster Calculator trong model với biểu thức tương đương:

   `(SlopeScore * Ws) + (LithologyScore * Wl) + (RainScore * Wr)`

   Chọn đúng tên layer/band trong giao diện Raster Calculator; cú pháp tham chiếu band có thể khác theo phiên bản QGIS.
6. Lưu đầu ra `landslide_index_3layers.tif`.
7. Nếu phân cấp thành 5 lớp, chỉ thực hiện sau khi thống kê raster và xác định phương pháp/ngưỡng.
8. Lưu model thành `.model3` và chạy thử với ba raster có cùng grid.

## Điều kiện kiểm thử

- Đầu vào cùng CRS, extent, pixel size, alignment và NoData.
- Kiểm tra min/max, histogram và số pixel hợp lệ.
- Ghi lại tham số, trọng số, phiên bản QGIS và log chạy.
- Không tuyên bố model đã chạy nếu chưa chạy trong QGIS.

Tài liệu này là đặc tả thao tác; file `.model3` thực tế phải được tạo và kiểm thử trong QGIS.
