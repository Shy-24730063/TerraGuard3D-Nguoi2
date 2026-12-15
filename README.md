# TerraGuard3D – Người 2: Địa chất và mô hình

**Phạm vi:** Trà Leng, Nam Trà My, theo Người 1. **Công cụ:** QGIS Desktop, ưu tiên giao diện, không SQL/PostgreSQL.

## Sản phẩm mục tiêu
- Lithology GeoPackage đã chuẩn hóa, giữ mã nguồn.
- Bảng đối chiếu mã địa chất – nhóm đá – điểm 1–5 – căn cứ.
- Raster điểm địa chất GeoTIFF cùng lưới Người 1.
- Ma trận AHP, vector trọng số, CI/CR.
- QGIS Graphical Modeler chồng ba lớp độ dốc, địa chất, mưa.
- Hai raster LSI cho kỳ Molave và kỳ đối chứng, bản đồ và minh chứng.

- Người 1: `slope_score_utm48n.tif`.
- Người 2: `lithology_score_utm48n.tif`.
- Người 3: hai raster điểm mưa tương ứng hai kỳ.

`shared/grid_contract.py` khai báo EPSG:32648, pixel 30 m, 382 × 375. Đây là quy chuẩn thiết kế; phải kiểm tra trực tiếp extent, width/height, affine transform, pixel origin và NoData của từng raster trước khi chồng lớp.

## Cảnh báo dữ liệu
Repository nhóm có lớp lithology mô phỏng từ DEM/độ dốc để kiểm thử. Nếu sử dụng lại, bắt buộc ghi `MOCK/SIMULATED`; không gọi là bản đồ địa chất khảo sát thực tế. Khung điểm 1–5 ở đây không tự động xác định điểm cho các mã địa chất; phải đối chiếu chú giải nguồn.

## Cấu trúc
- `01_DU_LIEU_GOC/`: nguồn và metadata.
- `02_XU_LY_DIA_CHAT/`: quy trình QGIS.
- `03_BANG_DIEM_TRONG_SO/`: bảng điểm và AHP.
- `04_MO_HINH_QGIS/`: Modeler và kiểm tra tích hợp.
- `05_KET_QUA_CHAY_THU/`: đầu ra kiểm thử.
- `06_BAO_CAO/`: thuyết minh.
- `07_MINH_CHUNG/`: checklist và ảnh minh chứng.

## Tích hợp dữ liệu từ kho nhóm

- [Hướng dẫn tích hợp dữ liệu GIS từ kho Người 1/Người 3 và hiện trạng sản phẩm](08_TICH_HOP_NGUON_NGUOI_1/huong_dan_tich_hop_du_lieu_gis.md)

## Trạng thái
Nhánh `complete-nguoi-2-qgis` bổ sung quy trình giao diện QGIS, thuyết minh, thiết kế Modeler, hướng dẫn AHP, kiểm tra raster và checklist. Chưa tuyên bố raster/model đã chạy thành công trong QGIS Desktop nếu chưa có file đầu ra và ảnh kiểm chứng.

## Tài liệu
- [Thuyết minh](06_BAO_CAO/thuyet_minh_nguoi_2.md)
- [Quy trình QGIS](02_XU_LY_DIA_CHAT/quy_trinh_qgis_chi_tiet.md)
- [Bảng điểm](03_BANG_DIEM_TRONG_SO/bang_diem_dia_chat_du_thao.md)
- [AHP và CR](03_BANG_DIEM_TRONG_SO/ahp_va_kiem_tra_cr.md)
- [Đặc tả Modeler](04_MO_HINH_QGIS/dac_ta_modeler.md)
- [Kiểm tra tích hợp](04_MO_HINH_QGIS/kiem_tra_tich_hop.md)
- [Checklist](07_MINH_CHUNG/checklist_ban_giao.md)

LSI = Ws × S + Wl × L + Wr × R. LSI là chỉ số sàng lọc tương đối, không phải xác suất sạt lở.
