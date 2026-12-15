# Bảng đối chiếu thạch học và điểm địa chất – Trà Leng

## 1. Nguồn và phạm vi sử dụng

Nguồn địa chất khu vực trực tiếp được kiểm tra là Báo cáo tổng hợp đề tài BĐKH.29/16-20 (Liên đoàn Bản đồ Địa chất miền Bắc, 2020), phần mô tả các tổ hợp đá thuộc phức hệ Khâm Đức và phức hệ Chu Lai ở khu vực Trà Bồng – Trà My. Báo cáo dẫn lại công trình đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ tỷ lệ 1:50.000 (Thái Quang và nnk., 2004).

**Phân biệt bắt buộc:** ký hiệu trong CSV dưới đây được chép theo báo cáo BĐKH.29/16-20. Chúng là các đơn vị/nhóm thạch học có mô tả trong tài liệu, chưa phải lớp polygon địa chất đã trích xuất từ bản đồ 1:50.000. Không được gán chúng lên toàn bộ vùng nghiên cứu hoặc raster hóa như thể đã biết ranh giới không gian.

## 2. Đơn vị địa chất có mô tả trực tiếp

| Ký hiệu theo báo cáo | Đơn vị | Bằng chứng địa chất | Điểm thử nghiệm |
|---|---|---|---:|
| a/NP-εikđ | Tổ hợp amphibolit | Báo cáo nói phân bố khá phổ biến ở Đông Bắc Trà Leng; gồm amphibolit và đá phiến amphibol-plagioclas. | 3 |
| pg/NP-εkđ | Tổ hợp plagiogneis amphibol | Các tập kéo dài 5–10 km, xen chỉnh hợp với tổ hợp gneis; cục bộ xen amphibolit. | 3 |
| g/NP-εkđ | Gneis biotit – plagiogneis biotit | Gồm gneis biotit, plagiogneis biotit và ít đá phiến thạch anh-felspat-biotit; chiếm tỷ lệ diện lộ lớn của phức hệ Khâm Đức. | 3 |
| Ca/NP-εkđ | Tổ hợp metacarbonat | Gồm dolomit-olivin-diopsit, đá hoa và các lớp quarzit/đá phiến xen kẹp; báo cáo ghi nhận quan hệ xen kẹp với các tổ hợp biến chất khu vực Trà Leng. | 3 |
| G/ε1cl | Phức hệ Chu Lai – khối Hòn Bà | Khối granit gneis kéo dài từ Hòn Bà qua Trà Bui đến Trà Leng; thành phần granit gneis biotit và granit hai mica. | 3 |

Điểm 3/5 là mức trung tính tạm dùng cho kịch bản chạy thử, không phải kết luận đá có độ ổn định trung bình theo khảo sát địa kỹ thuật. Báo cáo địa chất mô tả thành phần, cấu tạo và quan hệ địa chất, nhưng không cung cấp bộ số liệu đồng nhất về cường độ đá, mức phong hóa, mật độ khe nứt hoặc chiều dày vỏ phong hóa cho từng polygon. Vì vậy chưa có cơ sở khoa học để tự tạo thứ tự điểm 1–5 chỉ từ tên đá.

## 3. Cách diễn giải trong đồ án

- Lớp địa chất biểu diễn loại đá/đơn vị thạch học; lớp điểm địa chất là lớp đánh giá tương đối được xây dựng từ quy tắc có nêu rõ.
- Điểm 1–5 không phải xác suất sạt lở và không thay thế khảo sát địa chất công trình.
- Các đới đứt gãy, dập vỡ, mylonit và mức phong hóa có thể làm thay đổi tính chất đá cục bộ; không được áp đặc điểm của một điểm lộ cho toàn bộ diện phân bố của phức hệ.
- Các đơn vị trong CSV được đánh dấu `LITERATURE_CANDIDATE` vì chưa được số hóa/đối chiếu ranh giới từ bản đồ gốc.

## 4. Tài liệu tham khảo

1. Liên đoàn Bản đồ Địa chất miền Bắc (2020), Báo cáo tổng hợp đề tài BĐKH.29/16-20, phần mô tả amphibolit, plagiogneis amphibol, gneis biotit, metacarbonat và phức hệ Chu Lai, tr.190–194. PDF: https://adaptation.dcc.mae.gov.vn/wp-content/uploads/2022/06/Bao-cao-tong-hop-BDKH.29-sau-HD.pdf
2. Thái Quang và nnk. (2004), Báo cáo đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ, tỷ lệ 1:50.000, lưu trữ địa chất, Hà Nội (được dẫn trong danh mục tài liệu tham khảo của báo cáo BĐKH.29/16-20).
3. Liên đoàn Bản đồ và Địa chất biển miền Nam, danh mục công trình bản đồ địa chất 1:50.000 – có liệt kê nhóm tờ Trà My – Tắc Pỏ: https://bddcmn.vn/lập-bản-đồ-địa-chất-150000

## 5. Điều kiện để tạo raster địa chất đúng

Cần có bản đồ địa chất gốc (ảnh quét có khung tọa độ và chú giải hoặc dữ liệu vector) của nhóm tờ Trà My – Tắc Pỏ. Sau đó mới thực hiện:

1. Nắn ảnh bản đồ trong QGIS Georeferencer theo lưới tọa độ/điểm khống chế bản đồ.
2. Số hóa ranh giới polygon theo đúng ký hiệu chú giải, không vẽ theo suy đoán.
3. Gán mã đơn vị và thuộc tính điểm theo CSV sau khi đối chiếu.
4. Clip polygon theo phạm vi Người 1.
5. Rasterize theo trường `score_lith`, CRS EPSG:32648, pixel 30 m; căn extent, kích thước và origin khớp raster slope.
6. Kiểm tra NoData, vùng phủ và sự trùng khớp lưới trước khi đưa vào mô hình 3 lớp.

**Trạng thái hiện tại:** đã hoàn thiện bảng đối chiếu thạch học có nguồn dẫn; chưa có dữ liệu polygon gốc nên raster địa chất thực tế chưa thể tạo trung thực. Không sử dụng raster mô phỏng từ DEM của repository nhóm như dữ liệu địa chất thực.
