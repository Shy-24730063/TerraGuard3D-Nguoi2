# THUYẾT MINH PHẦN NGƯỜI 2 – ĐỊA CHẤT VÀ MÔ HÌNH

## 1. Mục tiêu

Phần công việc của thành viên 2 tập trung xây dựng lớp thông tin địa chất (Lithology), chuyển thông tin địa chất thành raster điểm và chuẩn bị mô hình phân tích đa tiêu chí kết hợp độ dốc, địa chất và lượng mưa. Kết quả là một lớp đầu vào trong quy trình đánh giá nguy cơ sạt lở đất tại khu vực Nam Trà My, tỉnh Quảng Nam.

## 2. Vai trò của yếu tố địa chất

Đặc điểm thạch học, mức độ gắn kết, phong hóa, phân phiến và nứt nẻ có thể ảnh hưởng đến độ bền của vật liệu sườn dốc. Khi kết hợp với độ dốc và lượng mưa, thông tin địa chất giúp nhận diện những khu vực có điều kiện nền vật liệu bất lợi hơn. Tuy nhiên, bản đồ địa chất tỷ lệ nhỏ không phản ánh đầy đủ biến đổi địa chất ở quy mô từng sườn dốc; kết quả cần được hiểu là đánh giá sàng lọc theo dữ liệu hiện có.

## 3. Dữ liệu và tiền xử lý

Dữ liệu Lithology cần lấy từ nguồn có thể kiểm chứng, kèm tên tài liệu, cơ quan phát hành, tỷ lệ bản đồ, năm xuất bản, hệ tọa độ và chú giải. Sau khi nạp vào QGIS, lớp dữ liệu được kiểm tra hình học, trường mã đơn vị và tên thành tạo; sau đó cắt theo ranh giới nghiên cứu. Việc phân loại phải giữ nguyên mã và tên địa chất gốc.

## 4. Phân cấp điểm

Các đơn vị địa chất được nhóm theo đặc điểm vật liệu và được gán điểm từ 1 đến 5. Điểm thấp thể hiện nhóm vật liệu tương đối ít bất lợi trong phạm vi mô hình; điểm cao thể hiện nhóm vật liệu có đặc điểm bất lợi hơn theo chú giải và tài liệu tham khảo. Điểm không được gán chỉ dựa vào tên đá nếu thiếu thông tin về mức độ phong hóa, nứt nẻ hoặc cấu tạo. Bảng đối chiếu cần nêu rõ lý do và mức độ tin cậy.

## 5. Chuyển đổi sang raster

Sau khi hoàn thành trường `score_lith`, sử dụng thuật toán Rasterize (Vector to Raster) trong QGIS để chuyển lớp địa chất thành raster điểm. Raster phải thống nhất hệ tọa độ, độ phân giải, phạm vi, số hàng/cột và căn chỉnh pixel với raster độ dốc và raster mưa của nhóm. Đây là điều kiện cần để phép chồng xếp theo từng pixel có ý nghĩa.

## 6. Mô hình chồng xếp

Chỉ số tổng hợp được xác định theo công thức:

`LSI = Ws × S + Wl × L + Wr × R`

Trong đó S, L và R lần lượt là điểm độ dốc, địa chất và mưa; Ws, Wl và Wr là trọng số tương ứng, có tổng bằng 1. Trọng số phải được nhóm thống nhất và giải thích bằng phương pháp phù hợp. Chỉ gọi là AHP khi có ma trận so sánh cặp và kiểm tra tính nhất quán.

## 7. Kiểm tra và hạn chế

Trước khi chạy mô hình cần kiểm tra CRS, độ phân giải, extent, alignment, NoData và thống kê raster. Kết quả là chỉ số sàng lọc tương đối, không phải xác suất sạt lở. Độ tin cậy phụ thuộc tỷ lệ và độ chi tiết của bản đồ địa chất, chất lượng dữ liệu mưa, DEM và cách lựa chọn trọng số. Các vị trí có nguy cơ cần được kiểm chứng bằng dữ liệu hiện trường hoặc kiểm kê sạt lở độc lập.

## 8. Sản phẩm bàn giao

- Dữ liệu Lithology gốc và lớp đã chuẩn hóa.
- Bảng đối chiếu đơn vị địa chất với nhóm vật liệu và điểm.
- Raster điểm địa chất GeoTIFF.
- Mô hình QGIS `.model3`.
- Dự án QGIS `.qgz` và kết quả chạy thử.
- Ảnh minh chứng quá trình xử lý và bản đồ đầu ra.

## 9. Trạng thái hoàn thiện

Tài liệu này là bản thuyết minh phương pháp ban đầu. Các đơn vị địa chất thực tế, nguồn dữ liệu cụ thể, điểm cuối cùng, trọng số và kết quả raster phải được cập nhật sau khi nhận dữ liệu Lithology và các raster chuẩn từ hai thành viên còn lại. Không sử dụng dữ liệu minh họa như kết quả thực nghiệm.
