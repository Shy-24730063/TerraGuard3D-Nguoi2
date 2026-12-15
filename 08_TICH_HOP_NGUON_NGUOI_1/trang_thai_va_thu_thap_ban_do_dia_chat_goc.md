# Trạng thái dữ liệu địa chất và thủ tục lấy bản đồ gốc

## Kết quả xác minh nguồn

- Cơ quan chuyên ngành Liên đoàn Bản đồ và Địa chất biển miền Nam có danh mục công trình “Báo cáo đo vẽ Bản đồ địa chất và tìm kiếm khoáng sản nhóm tờ Trà My – Tắc Pỏ 1/50.000”. Trang danh mục hiển thị phương thức “Liên hệ tham khảo”, không cung cấp nút tải công khai.
- Báo cáo BĐKH.29/16-20 (2020) có mô tả các tổ hợp thạch học trực tiếp ở Trà Leng và dẫn công trình bản đồ Trà My – Tắc Pỏ (2004).
- Nghiên cứu WebMap khoáng sản Quảng Nam cho biết dữ liệu bản đồ địa chất số hóa cấp tỉnh được xây dựng chủ yếu từ bản đồ MapInfo tỷ lệ 1:100.000, hệ VN-2000; bài báo không đính kèm tệp dữ liệu địa chất tải trực tiếp.
- Hệ thống bản đồ trực tuyến của Cục Địa chất và Khoáng sản được tìm thấy nhưng phiên truy cập công khai không hiển thị lớp dữ liệu địa chất có thể xuất tại thời điểm kiểm tra.

## Kết luận về khả năng hoàn thiện

Không tìm thấy tệp vector/ảnh quét bản đồ địa chất 1:50.000 có thể tải công khai và kiểm chứng được trong phiên tra cứu này. Do đó, không thể hợp lệ hóa polygon hoặc raster hóa chỉ dựa vào mô tả thạch học trong báo cáo. Làm vậy sẽ tạo ra hình học không có căn cứ.

## Đề nghị cấp dữ liệu gốc

Đề nghị liên hệ Liên đoàn Bản đồ và Địa chất biển miền Nam hoặc Trung tâm Thông tin, Lưu trữ và Bảo tàng địa chất để xin bản đồ và chú giải nhóm tờ Trà My – Tắc Pỏ (2004), ưu tiên:
- Bản đồ địa chất tỷ lệ 1:50.000 có khung tọa độ và chú giải;
- Báo cáo thuyết minh kèm bảng giải thích ký hiệu địa tầng/thạch học;
- Tệp số nếu được phép cung cấp (MapInfo TAB, SHP, GeoPackage, GeoTIFF) hoặc bản scan độ phân giải cao.

Trang danh mục chính thức: https://bddcmn.vn/lập-bản-đồ-địa-chất-150000
Liên hệ cơ quan: https://bddcmn.vn/lien-he

## Không được làm

- Không tự vẽ polygon địa chất từ DEM, slope hoặc ảnh vệ tinh.
- Không lấy lớp lithology MOCK/SIMULATED của repository nhóm làm bản đồ địa chất thật.
- Không gán một đơn vị đá cho toàn xã Trà Leng chỉ vì báo cáo nói đơn vị đó xuất hiện ở một phần khu vực.
- Không rasterize bảng thuộc tính khi chưa có geometry polygon.
