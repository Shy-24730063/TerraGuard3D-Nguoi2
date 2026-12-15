# Bảng phân loại điểm địa chất – Trà Leng, Nam Trà My

## 1. Nguồn dữ liệu và mức độ xác thực

Bảng này được lập từ tài liệu địa chất khu vực Trà Bồng – Trà My của Liên đoàn Bản đồ Địa chất miền Bắc (Báo cáo tổng hợp đề tài BĐKH.29/16-20, 2020), kết hợp thông tin về công trình đo vẽ bản đồ địa chất – khoáng sản nhóm tờ Trà My – Tắc Pỏ tỷ lệ 1:50.000 do Thái Quang chủ biên (2004). Danh mục công trình 1:50.000 được Liên đoàn Bản đồ và Địa chất biển miền Nam công bố.

**Lưu ý quan trọng:** Đây là bảng đối chiếu các đơn vị địa chất được tài liệu mô tả có mặt tại Trà Leng hoặc vùng Trà My lân cận. Bản đồ vector địa chất gốc có polygon và chú giải đầy đủ chưa được tải/kiểm tra trực tiếp. Vì vậy các dòng được đánh dấu `LITERATURE_CANDIDATE`, không được hiểu là đã xác nhận từng polygon trong khung nghiên cứu GIS. Không dùng các dòng này để raster hóa chính thức cho đến khi đối chiếu ranh giới bản đồ 1:50.000 với phạm vi nghiên cứu.

## 2. Bảng điểm sơ bộ

| Mã/ký hiệu trong tài liệu | Đơn vị/nhóm thạch học | Điểm thử nghiệm | Căn cứ và giới hạn |
|---|---|---:|---|
| a/NP-ε1kđ | Tổ hợp amphibolit phức hệ Khâm Đức | 3 | Đá biến chất mafic, có phân phiến; tài liệu nêu phân bố khá phổ biến ở Đông Bắc Trà Leng. Chưa có chỉ tiêu phong hóa riêng. |
| pg/NP-εkđ | Tổ hợp plagiogneis amphibol | 3 | Gneis/amphibol phân bố trong mặt cắt biến chất; cần dữ liệu phong hóa và nứt nẻ tại chỗ. |
| g/NP-εkđ | Gneis biotit – plagiogneis biotit | 3 | Tổ hợp gneis chiếm diện lộ đáng kể của phức hệ Khâm Đức; chưa đủ căn cứ để phân cấp thấp/cao hơn. |
| Ca/NP-εkđ | Tổ hợp metacarbonat | 3 | Gồm đá hoa dolomit và các lớp đá biến chất xen kẹp; không tự động gán điểm cao nếu chưa có bằng chứng karst/nứt nẻ. |
| PG/NP-εkđ | Plagiogranit gneis – tonalit gneis | 3 | Dạng thấu kính, cấu tạo gneis; tài liệu ghi nhận ở Nam Trà Leng và khu vực lân cận. |
| G/ε1cl | Phức hệ Chu Lai – khối Hòn Bà | 3 | Khối granit gneis biotit/granit hai mica kéo dài qua Trà Bui đến Trà Leng; có ghi nhận biến dạng và đới dập nát ở một số vị trí. |
| GbDi-GDi-G/O₃-S₁tb | Phức hệ Trà Bồng | 3 | Nhóm đá xâm nhập diorit–tonalit–granodiorit; cần phân biệt pha và mức độ biến dạng/phong hóa. Chưa xác nhận polygon giao với phạm vi. |

**Tại sao các điểm hiện đều là 3?** Đây là mức trung tính dùng để khởi tạo kịch bản thử nghiệm khi tài liệu hiện có chưa cung cấp bộ chỉ tiêu định lượng đồng nhất cho từng polygon (độ bền, mức phong hóa, mật độ khe nứt, chiều dày vỏ phong hóa). Không nên tạo chênh lệch điểm 2–5 chỉ dựa trên tên đá. Khi có bản đồ địa chất gốc và dữ liệu hiện trường, nhóm có thể điều chỉnh điểm theo tiêu chí thống nhất.

## 3. Bằng chứng riêng cho Trà Leng

- Báo cáo BĐKH.29/16-20 mô tả tổ hợp amphibolit phân bố khá phổ biến ở khu vực Đông Bắc Trà Leng (tr.190–191).
- Tài liệu mô tả các tổ hợp plagiogneis amphibol, gneis biotit–plagiogneis biotit và metacarbonat trong phức hệ Khâm Đức; riêng metacarbonat có quan hệ xen kẹp với gneis/plagiogneis và amphibolit khu vực Trà Leng (tr.192–193).
- Báo cáo mô tả khối Hòn Bà của phức hệ Chu Lai kéo dài từ Hòn Bà qua Trà Bui đến Trà Leng; thành phần chủ yếu granit gneis biotit và granit hai mica (tr.194–195).
- Tài liệu về trượt lở tại thôn 1 xã Trà Leng ghi nhận đá gốc là nhóm đá biến chất giàu sét thuộc phức hệ Khâm Đức; đới đứt gãy làm đá dập vỡ và tạo điều kiện phong hóa sâu. Thông tin này là căn cứ cảnh báo về vai trò của biến dạng/đới yếu, không đại diện cho mọi đá thuộc phức hệ Khâm Đức.

## 4. Quy tắc dùng trong QGIS

1. Giữ nguyên mã và tên theo chú giải gốc; không đổi tên các đơn vị địa tầng.
2. Trước khi raster hóa, phải có lớp polygon địa chất được cắt theo đúng phạm vi nghiên cứu. Dùng trường `score_lith` để rasterize.
3. Raster đầu ra dùng CRS EPSG:32648, pixel 30 m, extent và kích thước khớp raster slope của Người 1.
4. Các dòng có `spatial_status` chưa xác nhận không được tự động gán lên toàn vùng. Nếu chưa có polygon, chỉ dùng bảng này làm bảng tham chiếu và ghi rõ dữ liệu địa chất chưa hoàn chỉnh.
5. Không biến vùng không có dữ liệu thành điểm 1; giữ NoData.
6. Điểm 1–5 là điểm bất lợi tương đối cho mô hình sàng lọc, không phải xác suất sạt lở.

## 5. Tài liệu tham khảo

1. Liên đoàn Bản đồ Địa chất miền Bắc (2020), Báo cáo tổng hợp đề tài BĐKH.29/16-20, *Nghiên cứu xác lập tổ hợp phương pháp điều tra một số loại hình khoáng sản kim loại nội sinh ẩn sâu…*, các trang 187–195 và phần cấu trúc khu vực Trà Bồng – Trà My. PDF: https://adaptation.dcc.mae.gov.vn/wp-content/uploads/2022/06/Bao-cao-tong-hop-BDKH.29-sau-HD.pdf
2. Thái Quang (chủ biên) (2004), *Báo cáo kết quả đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ, tỷ lệ 1:50.000*, lưu trữ Trung tâm Thông tin – Lưu trữ Địa chất, Hà Nội. Công trình được dẫn trong danh mục tài liệu tham khảo của báo cáo BĐKH.29/16-20.
3. Liên đoàn Bản đồ và Địa chất biển miền Nam, danh mục công trình đo vẽ bản đồ địa chất tỷ lệ 1:50.000: https://bddcmn.vn/lập-bản-đồ-địa-chất-150000
4. Tạp chí Môi trường (2020), bài viết về điều kiện địa chất và trượt lở tại thôn 1, xã Trà Leng: https://tapchimoitruong.vn/uploads/pdf/122020/Tap%20chi%20MT%20so%2011-2020%20%28full%29_9265f1aa.pdf

## 6. Việc còn thiếu để hoàn thiện raster địa chất

Cần lấy bản đồ/ảnh bản đồ và chú giải gốc của nhóm tờ Trà My – Tắc Pỏ (1:50.000), sau đó georeference hoặc số hóa polygon theo phạm vi đã thống nhất. Bảng CSV này hiện là bảng đối chiếu thạch học và điểm thử nghiệm có nguồn dẫn, chưa phải dữ liệu polygon địa chất và chưa thay thế bản đồ gốc.
