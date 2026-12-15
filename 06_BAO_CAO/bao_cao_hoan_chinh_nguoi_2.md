# BÁO CÁO PHẦN NGƯỜI 2
## ĐẶC ĐIỂM ĐỊA CHẤT, PHÂN NHÓM THẠCH HỌC VÀ PHƯƠNG PHÁP TÍCH HỢP MÔ HÌNH ĐÁNH GIÁ SẠT LỞ TẠI TRÀ LENG, NAM TRÀ MY, QUẢNG NAM

**Phạm vi:** Phần công việc của thành viên 2 – địa chất và phương pháp mô hình phân tích ba yếu tố.  
**Công cụ định hướng:** QGIS Desktop, thao tác bằng giao diện; không sử dụng SQL/PostgreSQL.

---

## TÓM TẮT

Báo cáo trình bày vai trò của yếu tố địa chất trong đánh giá sạt lở đất tại khu vực Trà Leng, huyện Nam Trà My, tỉnh Quảng Nam; tổng hợp các nhóm thạch học được tài liệu địa chất khu vực mô tả; xây dựng bảng đối chiếu và điểm địa chất tham khảo; đồng thời trình bày phương pháp tích hợp yếu tố địa chất với độ dốc và lượng mưa trong mô hình phân tích đa tiêu chí.

Nguồn địa chất tham khảo chính là Báo cáo tổng hợp đề tài BĐKH.29/16-20 (Liên đoàn Bản đồ Địa chất miền Bắc, 2020), trong đó mô tả các tổ hợp đá thuộc phức hệ Khâm Đức và phức hệ Chu Lai tại Trà Leng và vùng Trà My lân cận. Báo cáo đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ tỷ lệ 1:50.000 (Thái Quang và nnk., 2004) được dẫn lại trong tài liệu này.

Theo phạm vi đồ án đã thống nhất, phần Người 2 không tiếp tục thu thập hoặc số hóa bản đồ địa chất gốc. Vì vậy, phần địa chất được hoàn thiện ở mức tổng hợp tài liệu và bảng phân nhóm thạch học tham khảo. Báo cáo không trình bày raster địa chất thực tế hoặc bản đồ phân bố đơn vị địa chất khi chưa có dữ liệu polygon được xác minh. Các điểm 3/5 trong bảng là giá trị trung tính tham khảo, không phải kết quả đo đạc địa kỹ thuật.

## CHƯƠNG 1. GIỚI THIỆU

### 1.1. Đặt vấn đề

Sạt lở đất chịu ảnh hưởng đồng thời của điều kiện địa hình, địa chất, lượng mưa, thảm phủ, hoạt động sử dụng đất và các yếu tố khác. Tại khu vực miền núi như Trà Leng, địa hình dốc kết hợp với mưa lớn hoặc kéo dài có thể làm tăng khả năng mất ổn định của sườn dốc. Đặc điểm địa chất quyết định một phần tính chất cơ học của vật liệu nền, khả năng phong hóa, mức độ nứt nẻ và điều kiện thấm nước.

Việc đưa yếu tố địa chất vào mô hình đánh giá sạt lở giúp bổ sung thông tin về vật liệu cấu tạo sườn dốc, hỗ trợ nhận diện các khu vực có điều kiện nền địa chất khác nhau. Tuy nhiên, thông tin địa chất ở tỷ lệ bản đồ khu vực chỉ phù hợp với đánh giá sàng lọc, không thay thế khảo sát địa chất công trình tại hiện trường.

### 1.2. Mục tiêu

- Tổng hợp thông tin địa chất có liên quan đến Trà Leng từ tài liệu có nguồn tham khảo.
- Nhận diện và phân nhóm các tổ hợp thạch học được tài liệu mô tả.
- Xây dựng bảng đối chiếu đơn vị thạch học, đặc điểm chính, điểm tham khảo và mức độ tin cậy.
- Trình bày phương pháp xử lý và tích hợp yếu tố địa chất trong QGIS.
- Đề xuất công thức chồng xếp ba yếu tố độ dốc – địa chất – lượng mưa, đồng thời nêu điều kiện cần có để tính toán.

### 1.3. Phạm vi và giới hạn

Phạm vi nghiên cứu phần Người 2 thống nhất với phạm vi chung của nhóm tại Trà Leng, Nam Trà My, Quảng Nam. Báo cáo sử dụng các mô tả địa chất cấp khu vực/tờ bản đồ được công bố trong tài liệu tham khảo. Không thực hiện nắn ảnh, số hóa ranh giới địa chất hoặc tạo bản đồ phân bố địa chất vì đồ án không yêu cầu tiếp tục thu thập bản đồ địa chất gốc.

Các đơn vị thạch học được tổng hợp không đồng nghĩa với việc đã xác định chính xác ranh giới của từng đơn vị tại từng vị trí trong phạm vi nghiên cứu.

## CHƯƠNG 2. CƠ SỞ ĐỊA CHẤT VÀ VAI TRÒ ĐỐI VỚI SẠT LỞ

### 2.1. Vai trò của thạch học

Thạch học phản ánh thành phần và đặc điểm vật liệu cấu tạo nền địa chất. Các loại đá khác nhau có thể có mức độ gắn kết, cấu tạo, khả năng phong hóa và đặc điểm khe nứt khác nhau. Đá bị phong hóa mạnh hoặc dập vỡ có thể tạo thành lớp vật liệu rời, làm thay đổi điều kiện ổn định của sườn dốc.

### 2.2. Các yếu tố địa chất liên quan

- **Thành phần thạch học:** ảnh hưởng đến đặc tính vật liệu và sản phẩm phong hóa.
- **Cấu tạo phân phiến, gneis và mặt phân lớp:** có thể tạo các mặt yếu tùy theo hướng cắm và quan hệ với sườn dốc.
- **Khe nứt và đới dập vỡ:** có thể làm tăng khả năng thấm nước và giảm tính liên tục của khối đá.
- **Mức độ phong hóa:** ảnh hưởng đến chiều dày và tính chất của lớp phủ phong hóa.
- **Điều kiện địa chất công trình:** cần khảo sát tại chỗ nếu đánh giá ở quy mô công trình hoặc sườn dốc cụ thể.

Không thể chỉ dựa vào tên đá để kết luận một đơn vị có nguy cơ sạt lở cao hay thấp. Cần có thêm thông tin về phong hóa, nứt nẻ, cấu tạo, địa hình và điều kiện nước.

### 2.3. Nguồn tài liệu địa chất

Nguồn chính là Báo cáo tổng hợp đề tài BĐKH.29/16-20 của Liên đoàn Bản đồ Địa chất miền Bắc (2020). Báo cáo mô tả các tổ hợp amphibolit, plagiogneis amphibol, gneis biotit – plagiogneis biotit và metacarbonat thuộc phức hệ Khâm Đức; đồng thời mô tả khối Hòn Bà thuộc phức hệ Chu Lai kéo dài qua Trà Bui đến Trà Leng.

Báo cáo đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ, tỷ lệ 1:50.000 (Thái Quang và nnk., 2004) là công trình nền được tài liệu năm 2020 dẫn lại. Trong phạm vi báo cáo hiện tại, bản đồ gốc và dữ liệu polygon của công trình này không được sử dụng trực tiếp.

## CHƯƠNG 3. TỔNG HỢP VÀ PHÂN NHÓM THẠCH HỌC

### 3.1. Các nhóm thạch học tham khảo

| STT | Ký hiệu theo tài liệu | Đơn vị/nhóm thạch học | Đặc điểm được tài liệu mô tả |
|---:|---|---|---|
| 1 | a/NP-εikđ | Tổ hợp amphibolit, phức hệ Khâm Đức | Gồm amphibolit và đá phiến amphibol-plagioclas; tài liệu ghi nhận phân bố khá phổ biến ở Đông Bắc Trà Leng. |
| 2 | pg/NP-εkđ | Tổ hợp plagiogneis amphibol, phức hệ Khâm Đức | Các tập plagiogneis amphibol kéo dài, xen chỉnh hợp với tổ hợp gneis và cục bộ xen amphibolit. |
| 3 | g/NP-εkđ | Gneis biotit – plagiogneis biotit, phức hệ Khâm Đức | Gồm gneis biotit, plagiogneis biotit và một lượng nhỏ đá phiến thạch anh-felspat-biotit. |
| 4 | Ca/NP-εkđ | Tổ hợp metacarbonat, phức hệ Khâm Đức | Gồm các đá biến chất giàu carbonate như dolomit và đá hoa, có các thành phần quarzit/đá phiến xen kẹp theo mô tả tài liệu. |
| 5 | G/ε1cl | Phức hệ Chu Lai – khối Hòn Bà | Chủ yếu granit gneis biotit và granit hai mica; khối Hòn Bà được mô tả kéo dài qua Trà Bui đến Trà Leng. |

Các ký hiệu được giữ theo cách ghi trong tài liệu tham khảo. Khi sử dụng trong nghiên cứu chuyên sâu, cần đối chiếu với chú giải bản đồ địa chất gốc để xác nhận chính xác mã và ranh giới đơn vị.

### 3.2. Bảng điểm địa chất tham khảo

| Nhóm thạch học | Điểm tham khảo (1–5) | Giải thích |
|---|---:|---|
| Amphibolit | 3 | Điểm trung tính. Tài liệu mô tả thành phần và phân bố, nhưng chưa cung cấp bộ chỉ tiêu cơ học, phong hóa đồng nhất. |
| Plagiogneis amphibol | 3 | Điểm trung tính do chưa có số liệu định lượng về độ bền, khe nứt và phong hóa theo từng đơn vị. |
| Gneis biotit – plagiogneis biotit | 3 | Điểm trung tính; không suy luận mức ổn định chỉ từ tên đá hoặc diện lộ. |
| Metacarbonat | 3 | Điểm trung tính; cần thông tin bổ sung về nứt nẻ, hòa tan/karst và phong hóa trước khi phân cấp khác. |
| Granit gneis biotit – granit hai mica | 3 | Điểm trung tính; tài liệu có mô tả biến dạng cục bộ nhưng không thể áp dụng đặc điểm đó cho toàn bộ khối đá. |

**Giải thích cách chấm điểm:** Điểm 3/5 được sử dụng thống nhất như mức trung tính cho bảng tham khảo/kịch bản thử nghiệm. Tài liệu địa chất hiện có mô tả thành phần và quan hệ địa chất, nhưng không cung cấp bộ số liệu đồng nhất về cường độ đá, độ phong hóa, mật độ khe nứt và chiều dày vỏ phong hóa cho từng đơn vị. Vì vậy, việc tự phân biệt điểm 1, 2, 4 hoặc 5 chỉ dựa vào tên đá sẽ không có đủ căn cứ. Điểm này không phải kết quả khảo sát địa kỹ thuật và không đại diện cho mức nguy cơ sạt lở thực tế.

### 3.3. Mức độ tin cậy

- **Tương đối tốt về mô tả thạch học:** các nhóm đá được dẫn từ báo cáo địa chất khu vực.
- **Hạn chế về ranh giới không gian:** chưa có polygon địa chất gốc được đối chiếu với phạm vi nghiên cứu.
- **Hạn chế về thuộc tính cơ học:** chưa có số liệu định lượng đồng nhất để xác định mức độ ổn định của từng nhóm.
- **Phù hợp cho tổng hợp tài liệu và xây dựng phương pháp:** không dùng thay thế bản đồ địa chất số hoặc khảo sát thực địa.

## CHƯƠNG 4. PHƯƠNG PHÁP XỬ LÝ VÀ TÍCH HỢP TRONG QGIS

### 4.1. Quy trình xử lý địa chất theo phương pháp GIS

Trong trường hợp có dữ liệu địa chất vector hoặc bản đồ địa chất số, quy trình xử lý bằng QGIS gồm:

1. Nạp dữ liệu vào QGIS Desktop và kiểm tra hệ tọa độ, trường mã đơn vị, tên đơn vị và nguồn dữ liệu.
2. Đối chiếu mã đơn vị với bảng chú giải và bảng phân nhóm thạch học.
3. Tạo trường điểm địa chất theo quy tắc đã giải thích.
4. Cắt lớp dữ liệu theo ranh giới nghiên cứu.
5. Nếu đầu vào là vector polygon, sử dụng thuật toán Rasterize (Vector to Raster) trong Processing Toolbox để tạo raster điểm.
6. Kiểm tra CRS, độ phân giải, extent, số hàng/cột, pixel alignment và NoData so với raster độ dốc và raster mưa.

**Trong phạm vi báo cáo đã chốt:** quy trình trên được trình bày như phương pháp xử lý GIS; không khẳng định đã thực hiện raster hóa địa chất thực tế, vì không có lớp polygon địa chất đã xác minh và đồ án không tiếp tục yêu cầu thu thập bản đồ gốc.

### 4.2. Tích hợp ba yếu tố

Mô hình tổng hợp được định hướng kết hợp ba yếu tố:

- **S – Slope:** raster điểm độ dốc do Người 1 thực hiện.
- **L – Lithology:** điểm địa chất theo bảng phân nhóm thạch học.
- **R – Rainfall:** raster điểm lượng mưa do Người 3 thực hiện.

Công thức tổng quát:

**LSI = Ws × S + Wl × L + Wr × R**

Trong đó Ws, Wl và Wr lần lượt là trọng số của độ dốc, địa chất và lượng mưa; tổng ba trọng số bằng 1. Trọng số cần được nhóm thống nhất và nêu rõ phương pháp xác định. Chỉ được gọi là AHP khi có ma trận so sánh cặp, vector trọng số và kiểm tra tỷ số nhất quán CR. Nếu nhóm lựa chọn trọng số theo giả định hoặc kịch bản thử nghiệm, cần ghi đúng là trọng số giả định, không trình bày như kết quả AHP chính thức.

### 4.3. Điều kiện kỹ thuật khi chồng xếp raster

Trước khi tính toán, các raster phải có cùng hệ tọa độ, độ phân giải, extent, số hàng/cột và vị trí pixel tương ứng. Cần kiểm tra NoData để tránh coi vùng không có dữ liệu là giá trị 0. Sau khi chạy Raster Calculator, cần kiểm tra min, max, histogram và số pixel hợp lệ.

LSI là chỉ số sàng lọc tương đối theo các yếu tố đầu vào, không phải xác suất xảy ra sạt lở. Chỉ phân cấp thành các mức thấp, trung bình, cao khi đã có raster kết quả và xác định phương pháp phân lớp, ngưỡng rõ ràng.

## CHƯƠNG 5. KẾT QUẢ, GIỚI HẠN VÀ ĐÁNH GIÁ

### 5.1. Kết quả hoàn thành trong phần báo cáo Người 2

- Tổng hợp các nhóm thạch học được tài liệu địa chất khu vực mô tả tại Trà Leng và vùng Trà My lân cận.
- Xây dựng bảng đối chiếu gồm 5 nhóm thạch học, ký hiệu theo tài liệu, mô tả và điểm tham khảo.
- Làm rõ cơ sở và giới hạn của việc gán điểm địa chất.
- Hoàn thiện phương pháp xử lý địa chất và tích hợp ba yếu tố trong QGIS bằng giao diện.
- Xác định các điều kiện kỹ thuật cần kiểm tra trước khi chồng xếp raster.

### 5.2. Những nội dung không thực hiện trong phạm vi báo cáo

- Không thu thập, nắn ảnh hoặc số hóa bản đồ địa chất gốc tỷ lệ 1:50.000.
- Không tạo polygon địa chất hoặc raster điểm địa chất thực tế.
- Không tính toán chỉ số LSI cuối cùng nếu chưa có đủ ba raster đầu vào đã căn chỉnh và bộ trọng số được nhóm chốt.
- Không khẳng định mô hình QGIS đã chạy thực nghiệm nếu chưa có log và kết quả chạy được kiểm tra trực tiếp.

Các giới hạn trên được nêu công khai để phân biệt kết quả tổng hợp tài liệu với kết quả phân tích không gian thực tế.

### 5.3. Hướng phát triển

Nếu có điều kiện mở rộng, nhóm có thể bổ sung dữ liệu địa chất vector, khảo sát mức độ phong hóa và khe nứt, kiểm kê điểm sạt lở đã xảy ra và đánh giá độ chính xác của mô hình. Những dữ liệu này giúp cải thiện chất lượng phân cấp điểm và kiểm chứng kết quả sàng lọc.

## KẾT LUẬN

Phần Người 2 đã tổng hợp cơ sở địa chất khu vực Trà Leng từ tài liệu tham khảo, nhận diện năm nhóm thạch học chính được mô tả trong báo cáo địa chất khu vực và xây dựng bảng điểm tham khảo có giải thích. Báo cáo cũng trình bày quy trình xử lý dữ liệu địa chất bằng QGIS và phương pháp tích hợp địa chất với độ dốc, lượng mưa theo mô hình chồng xếp có trọng số.

Do không tiếp tục thu thập và số hóa bản đồ địa chất gốc theo phạm vi đồ án đã thống nhất, kết quả địa chất trong báo cáo dừng ở mức tổng hợp tài liệu và bảng phân nhóm tham khảo. Không có raster địa chất thực tế hoặc bản đồ phân bố địa chất được tạo ra. Các điểm 3/5 là giá trị trung tính tham khảo, không phải kết luận địa kỹ thuật. Chỉ số LSI, nếu được triển khai ở cấp nhóm, cần dựa trên raster đầu vào hợp lệ, trọng số có căn cứ và kiểm tra tính nhất quán không gian.

Như vậy, phần báo cáo Người 2 hoàn thành về mặt thuyết minh, tổng hợp tài liệu, bảng phân nhóm và mô tả phương pháp; các sản phẩm phân tích không gian chưa được xem là kết quả thực nghiệm.

## TÀI LIỆU THAM KHẢO

1. Liên đoàn Bản đồ Địa chất miền Bắc (2020), *Báo cáo tổng hợp đề tài BĐKH.29/16-20*, phần mô tả các tổ hợp amphibolit, plagiogneis amphibol, gneis biotit, metacarbonat và phức hệ Chu Lai, tr.190–194. PDF: https://adaptation.dcc.mae.gov.vn/wp-content/uploads/2022/06/Bao-cao-tong-hop-BDKH.29-sau-HD.pdf
2. Thái Quang và nnk. (2004), *Báo cáo đo vẽ bản đồ địa chất và điều tra khoáng sản nhóm tờ Trà My – Tắc Pỏ, tỷ lệ 1:50.000*, tài liệu lưu trữ địa chất, Hà Nội (được dẫn trong tài liệu tham khảo của báo cáo BĐKH.29/16-20).
3. Liên đoàn Bản đồ và Địa chất biển miền Nam, danh mục công trình lập bản đồ địa chất tỷ lệ 1:50.000: https://bddcmn.vn/lập-bản-đồ-địa-chất-150000
4. QGIS Documentation, *QGIS User Guide – Processing and Raster Calculator*: https://docs.qgis.org/

---

**Ghi chú sử dụng:** Đây là báo cáo thuyết minh phần Người 2. Khi ghép vào báo cáo chung, cần đồng bộ cách đánh số chương, tên đề tài, phạm vi nghiên cứu, danh mục hình/bảng và định dạng trích dẫn theo quy định của nhóm.
