# Quy trình xử lý Lithology bằng giao diện QGIS (không SQL)

Tài liệu này mô tả thao tác giao diện. Tên thuật toán có thể hơi khác theo phiên bản QGIS/GDAL; chọn thuật toán tương đương trong Processing Toolbox.

## A. Chuẩn bị
1. Mở QGIS Desktop.
2. Tạo thư mục làm việc riêng, không chỉnh sửa trực tiếp file gốc của Người 1.
3. Thêm ranh giới Trà Leng, raster `slope_score_utm48n.tif` và lớp Lithology đầu vào.
4. Lưu dự án mới dưới dạng `nguoi_2_dia_chat.qgz`.
5. Mở Properties → Information của từng lớp để ghi lại CRS, extent và kích thước raster.

## B. Chuẩn hóa Lithology vector
1. Chuột phải lớp Lithology → Export → Save Features As.
2. Format: GeoPackage; CRS: EPSG:32648; file: `lithology_tra_leng.gpkg`.
3. Nếu lớp vượt phạm vi nghiên cứu: Processing Toolbox → Vector overlay → Clip; Input là Lithology, Overlay là ranh giới Trà Leng.
4. Mở Attribute Table. Xác định trường mã địa chất và tên đơn vị từ dữ liệu nguồn.
5. Bật Toggle Editing → Field Calculator; tạo trường `score` kiểu Integer, trường `rock_group` kiểu Text, trường `score_basis` kiểu Text.
6. Gán giá trị theo bảng đối chiếu đã được nhóm thống nhất. Không tự gán mã thành tạo địa chất khi không có trong chú giải.
7. Lưu chỉnh sửa. Giữ nguyên các trường nguồn để truy xuất.

## C. Trường hợp chỉ có lớp mô phỏng của repository Người 1
Có thể dùng lớp này để chứng minh workflow chạy được, nhưng phải ghi rõ `SIMULATED / MOCK` trong tên layer, metadata và bản đồ. Không mô tả mã giả lập là loại đá đã khảo sát tại Trà Leng. Không dùng kết quả đó làm bằng chứng địa chất thực tế.

## D. Raster hóa điểm địa chất
1. Mở Processing Toolbox → GDAL → Raster conversion → Rasterize (vector to raster).
2. Input layer: GeoPackage đã chuẩn hóa.
3. Attribute field: `score`.
4. Burn value: lấy từ trường score (không dùng fixed burn value).
5. Output raster size units: georeferenced units; pixel X = 30, pixel Y = 30.
6. Thiết lập extent theo raster điểm độ dốc của Người 1. Dùng nút chọn extent từ layer tham chiếu nếu có.
7. Đặt NoData rõ ràng, không trùng với điểm 1–5 (ví dụ -9999 nếu thuật toán và kiểu dữ liệu cho phép).
8. Chọn Float32 hoặc Int16 phù hợp; xuất `lithology_score_utm48n.tif`.
9. Nếu raster không khớp hoàn toàn grid, dùng GDAL → Align rasters với raster điểm độ dốc làm reference layer. Chọn resampling Nearest neighbour vì đây là dữ liệu phân loại.
10. Mở Properties → Information và so sánh CRS, pixel size, extent, width/height với raster tham chiếu.

## E. Kiểm tra raster
- Dùng Identify Features tại một số pixel để xác nhận giá trị chỉ thuộc 1–5 hoặc NoData.
- Mở Layer Styling → Singleband pseudocolor hoặc Paletted/Unique values để tô màu 5 cấp.
- Kiểm tra vùng ngoài phạm vi dữ liệu không bị gán thành điểm 1.
- Ghi lại số pixel NoData và min/max.
- Lưu ảnh màn hình bảng thuộc tính vector, bản đồ raster và Properties → Information.

## F. Lưu trữ
- Vector: `02_XU_LY_DIA_CHAT/lithology_tra_leng.gpkg`
- Raster: `02_XU_LY_DIA_CHAT/lithology_score_utm48n.tif`
- Dự án: `04_MO_HINH_QGIS/nguoi_2_dia_chat.qgz`
- Ảnh: `07_MINH_CHUNG/`

Không commit dữ liệu lớn trước khi kiểm tra dung lượng và chính sách lưu trữ của repository. Nếu raster/GPKG vượt giới hạn GitHub, lưu ở kho dữ liệu nhóm hoặc Git LFS theo thống nhất của nhóm và ghi link/metadata trong README.
