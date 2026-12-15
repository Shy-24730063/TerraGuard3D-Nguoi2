# THUYẾT MINH PHẦN NGƯỜI 2 – ĐỊA CHẤT VÀ MÔ HÌNH

## 1. Mục tiêu
Phần Người 2 tổng hợp tài liệu địa chất khu vực Trà Leng, xây dựng bảng đối chiếu nhóm thạch học và trình bày phương pháp tích hợp yếu tố địa chất với độ dốc, lượng mưa trong mô hình đánh giá sạt lở.

## 2. Nguồn dữ liệu
Nguồn chính là Báo cáo tổng hợp đề tài BĐKH.29/16-20 (Liên đoàn Bản đồ Địa chất miền Bắc, 2020), có mô tả các tổ hợp đá thuộc phức hệ Khâm Đức và phức hệ Chu Lai tại Trà Leng và vùng Trà My lân cận. Báo cáo đo vẽ bản đồ địa chất nhóm tờ Trà My – Tắc Pỏ tỷ lệ 1:50.000 (Thái Quang và nnk., 2004) được dẫn lại trong tài liệu này.

Theo phạm vi đồ án đã thống nhất, phần Người 2 không tiếp tục thu thập và số hóa bản đồ địa chất gốc. Vì vậy, kết quả địa chất được trình bày ở mức tổng hợp tài liệu và bảng phân nhóm thạch học tham khảo; không tạo hoặc tuyên bố có raster địa chất thực tế.

## 3. Vai trò của yếu tố địa chất
Thành phần thạch học, mức độ phong hóa, cấu tạo phân phiến và khe nứt có thể ảnh hưởng đến độ bền vật liệu sườn dốc và điều kiện thấm nước. Khi kết hợp với độ dốc và lượng mưa, yếu tố địa chất bổ sung thông tin về điều kiện nền vật liệu. Tuy nhiên, tên đá đơn lẻ không đủ để kết luận mức độ ổn định; cần thêm dữ liệu phong hóa, nứt nẻ và khảo sát hiện trường.

## 4. Các nhóm thạch học tổng hợp
| STT | Ký hiệu theo tài liệu | Đơn vị/nhóm thạch học | Điểm tham khảo |
|---:|---|---|---:|
| 1 | a/NP-εikđ | Tổ hợp amphibolit, phức hệ Khâm Đức | 3 |
| 2 | pg/NP-εkđ | Tổ hợp plagiogneis amphibol, phức hệ Khâm Đức | 3 |
| 3 | g/NP-εkđ | Gneis biotit – plagiogneis biotit, phức hệ Khâm Đức | 3 |
| 4 | Ca/NP-εkđ | Tổ hợp metacarbonat, phức hệ Khâm Đức | 3 |
| 5 | G/ε1cl | Phức hệ Chu Lai – khối Hòn Bà | 3 |

Điểm 3/5 là mức trung tính dùng cho bảng tham khảo/kịch bản thử nghiệm. Tài liệu hiện có mô tả thành phần và quan hệ địa chất nhưng không cung cấp bộ số liệu đồng nhất về cường độ đá, mức phong hóa, mật độ khe nứt hoặc chiều dày vỏ phong hóa cho từng đơn vị. Do đó, không tự tạo chênh lệch điểm chỉ dựa trên tên đá.

## 5. Phương pháp xử lý và tích hợp trong QGIS
Nếu có lớp địa chất vector đã xác minh, quy trình gồm: nạp và kiểm tra dữ liệu; đối chiếu mã đơn vị với chú giải; tạo trường điểm; cắt theo ranh giới nghiên cứu; dùng Rasterize (Vector to Raster) để tạo raster; kiểm tra CRS, độ phân giải, extent, số hàng/cột, pixel alignment và NoData.

Mô hình ba yếu tố được biểu diễn bằng công thức:

**LSI = Ws × S + Wl × L + Wr × R**

Trong đó S là raster điểm độ dốc, L là raster điểm địa chất, R là raster điểm mưa; các trọng số có tổng bằng 1. Chỉ gọi là AHP khi có ma trận so sánh cặp, vector trọng số và kiểm tra CR. LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở.

Trong phạm vi báo cáo này, quy trình QGIS được trình bày ở mức phương pháp; không khẳng định đã raster hóa địa chất hoặc chạy mô hình thực nghiệm khi chưa có đủ raster đầu vào và log kiểm thử.

## 6. Kết luận và giới hạn
Phần Người 2 hoàn thành việc tổng hợp tài liệu địa chất, lập bảng năm nhóm thạch học tham khảo, giải thích điểm số và trình bày phương pháp tích hợp ba yếu tố. Do không thu thập/số hóa bản đồ địa chất gốc theo phạm vi đồ án đã thống nhất, báo cáo không có polygon hoặc raster địa chất thực tế. Kết quả phù hợp với mục tiêu thuyết minh phương pháp và tổng hợp tài liệu, không thay thế bản đồ địa chất số hoặc khảo sát địa chất công trình.

## Tài liệu tham khảo
1. Liên đoàn Bản đồ Địa chất miền Bắc (2020), Báo cáo tổng hợp đề tài BĐKH.29/16-20, tr.190–194. https://adaptation.dcc.mae.gov.vn/wp-content/uploads/2022/06/Bao-cao-tong-hop-BDKH.29-sau-HD.pdf
2. Thái Quang và nnk. (2004), Báo cáo đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ, tỷ lệ 1:50.000 (được dẫn trong báo cáo BĐKH.29/16-20).
3. QGIS Documentation: https://docs.qgis.org/
