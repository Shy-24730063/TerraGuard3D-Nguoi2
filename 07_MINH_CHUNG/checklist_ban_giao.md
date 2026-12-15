# Checklist bàn giao Người 2

Đánh dấu hoàn thành chỉ sau khi có file và bằng chứng tương ứng.

## Dữ liệu
- [ ] Có nguồn Lithology và thông tin chú giải.
- [ ] Giữ mã địa chất gốc, có trường tên đơn vị.
- [ ] Có GeoPackage trong phạm vi Trà Leng.
- [ ] Nếu dùng lớp mô phỏng: ghi rõ MOCK/SIMULATED ở tên, metadata, bản đồ và báo cáo.

## Chấm điểm
- [ ] Có bảng mã đơn vị – nhóm đá – điểm – căn cứ – nguồn.
- [ ] Điểm chỉ nằm trong 1–5; NoData tách biệt.
- [ ] Có giải thích giới hạn của thang điểm.

## Raster
- [ ] Có `lithology_score_utm48n.tif`.
- [ ] CRS EPSG:32648.
- [ ] Pixel size 30 m.
- [ ] Extent, width/height, transform khớp raster tham chiếu.
- [ ] NoData đúng và không bị biến thành điểm hợp lệ.
- [ ] Có ảnh Properties → Information và bản đồ raster.

## AHP/MCDA
- [ ] Có ma trận so sánh cặp được xác nhận.
- [ ] Có vector trọng số, lambda_max, CI, RI, CR.
- [ ] Tổng trọng số = 1.
- [ ] Nếu chỉ dùng trọng số thử nghiệm, đã ghi rõ.
- [ ] Có biểu thức LSI và quy tắc NoData.

## Mô hình và kết quả
- [ ] Model `.model3` mở được trong QGIS.
- [ ] Chạy thử bằng dữ liệu mock, đặt nhãn TEST.
- [ ] Chạy kỳ Molave và kỳ đối chứng.
- [ ] Hai lần chạy giữ nguyên slope, lithology, weights.
- [ ] Có hai raster LSI, thống kê và bản đồ cùng chú giải.
- [ ] Có ảnh chụp model và kết quả chạy.

## Dự án và báo cáo
- [ ] Dự án `.qgz` mở không mất đường dẫn.
- [ ] Dữ liệu được đóng gói hoặc đường dẫn tương đối.
- [ ] Có tiêu đề, chú giải, tỷ lệ, mũi tên Bắc, nguồn, ngày.
- [ ] Báo cáo ghi rõ dữ liệu mô phỏng/thực tế và hạn chế.
- [ ] Không tuyên bố LSI là xác suất sạt lở.
- [ ] Không tuyên bố QGIS đã chạy thành công nếu chưa có bằng chứng.
