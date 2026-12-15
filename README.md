# TerraGuard3D – Người 2: Địa chất và mô hình

**Đề tài:** Ứng dụng GIS 3D trong đánh giá nguy cơ sạt lở đất và cảnh báo thiên tai tại khu vực Nam Trà My, Quảng Nam.

Repository này lưu trữ phần báo cáo của thành viên 2: tổng hợp tài liệu địa chất khu vực Trà Leng, phân nhóm thạch học tham khảo, giải thích điểm số và trình bày phương pháp tích hợp yếu tố địa chất với độ dốc và lượng mưa.

## Trạng thái bàn giao

**Hoàn thành báo cáo thuyết minh phần Người 2.**

- Đã tổng hợp 5 nhóm thạch học được tài liệu địa chất khu vực mô tả.
- Đã lập bảng đối chiếu và điểm tham khảo 3/5, kèm giải thích và giới hạn dữ liệu.
- Đã hoàn thiện báo cáo phần Người 2 và mô tả công thức chồng xếp ba yếu tố.
- Theo phạm vi đồ án đã thống nhất, không tiếp tục thu thập hoặc số hóa bản đồ địa chất gốc.

**Giới hạn cần ghi rõ:** chưa có polygon/raster địa chất thực tế; điểm 3/5 là mức trung tính tham khảo, không phải kết quả khảo sát địa kỹ thuật. Không tuyên bố đã chạy mô hình ba raster thực nghiệm nếu chưa có đủ đầu vào đã căn chỉnh và log kiểm thử.

## Tài liệu chính

- [Báo cáo hoàn chỉnh phần Người 2](06_BAO_CAO/bao_cao_hoan_chinh_nguoi_2.md)
- [Thuyết minh tóm tắt phần Người 2](06_BAO_CAO/thuyet_minh_nguoi_2.md)
- [Bảng đối chiếu thạch học và điểm tham khảo](03_BANG_DIEM_TRONG_SO/bang_diem_dia_chat_du_thao.md)
- [Bảng CSV đối chiếu Lithology](03_BANG_DIEM_TRONG_SO/mau_bang_doi_chieu_lithology.csv)
- [Trọng số và công thức mô hình](03_BANG_DIEM_TRONG_SO/trong_so_va_cong_thuc.md)
- [Đặc tả QGIS Graphical Modeler](04_MO_HINH_QGIS/dac_ta_modeler.md)

## Công cụ và quy ước

- QGIS Desktop, thao tác bằng giao diện; không sử dụng SQL/PostgreSQL.
- Công thức mô hình: LSI = Ws × S + Wl × L + Wr × R, với tổng trọng số bằng 1.
- LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở.

Repository này là phần báo cáo Người 2; không chỉnh sửa dữ liệu trong repository Người 1.
