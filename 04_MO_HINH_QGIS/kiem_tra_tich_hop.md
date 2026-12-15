# Kiểm tra tích hợp raster giữa Người 1 – Người 2 – Người 3

## Các lớp
| Vai trò | Raster |
|---|---|
| Độ dốc | `slope_score_utm48n.tif` (Người 1) |
| Địa chất | `lithology_score_utm48n.tif` (Người 2) |
| Mưa kỳ Molave | Raster điểm mưa 26–28/10/2020 (Người 3) |
| Mưa kỳ đối chứng | Raster điểm mưa ít mưa (Người 3) |

## Kiểm tra trong QGIS
1. Nạp tất cả raster vào cùng dự án.
2. Mở Layer Properties → Information từng raster.
3. Ghi CRS, pixel size, extent, width, height, NoData.
4. So sánh các thông số. Cùng EPSG và 30 m vẫn chưa đủ; extent và origin/transform cũng phải trùng.
5. Nếu lệch grid, dùng Processing → GDAL → Align rasters, chọn raster slope của Người 1 làm reference. Với raster điểm phân loại, resampling Nearest neighbour.
6. Kiểm tra lại thông tin sau căn chỉnh và lưu bản đã căn chỉnh vào thư mục dẫn xuất, không ghi đè dữ liệu gốc.

## Kiểm tra giá trị
- Raster slope, lithology và rain phải theo thang điểm mà nhóm quy định.
- Xác định NoData của từng lớp; thống nhất quy tắc mask.
- Kiểm tra min/max và số pixel hợp lệ.
- Không thay NoData thành 0 vì sẽ làm giảm LSI giả tạo.
- Hai kỳ chạy chỉ được thay raster mưa; slope, lithology và trọng số phải giữ nguyên.

## Kiểm tra tính lặp lại
Lưu một bảng ghi: ngày chạy, phiên bản QGIS/GDAL, tên input, trọng số, biểu thức, output, số pixel hợp lệ và ghi chú. Chụp ảnh Properties → Information của ba raster và cửa sổ tham số model.

## Kết luận trạng thái
Tên file và quy ước lưới trong repository giúp thiết kế tích hợp. Chỉ đánh dấu “đã liên kết/đã đồng bộ” sau khi thực sự kiểm tra thông tin raster trong QGIS. Không suy ra sự đồng bộ chỉ từ tên file.
