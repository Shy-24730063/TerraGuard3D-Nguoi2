# Bảng Giải thích Điểm số và Trọng số Mô hình MCDA 3 lớp

**Công thức chồng lớp (Map Algebra – IE402 Ch8):**
$$LSI = 0.40 \times \text{Điểm Độ dốc} + 0.30 \times \text{Điểm Đá (Lithology)} + 0.30 \times \text{Điểm Mưa 3 ngày}$$

- **CR của ma trận tỷ lệ suy ra từ vector trọng số:** `0.0000`. CR được suy ra từ ma trận tỷ lệ tạo trực tiếp từ vector trọng số; đây không phải kiểm định độc lập từ đánh giá chuyên gia.

## 1. Trọng số 3 lớp nhân tố (đọc từ `inputs/ahp_weights.csv`)
| Lớp dữ liệu | Trọng số kịch bản | Vai trò vật lý |
|---|---|---|
| **Độ dốc địa hình (DEM Slope)** | **40%** | Quyết định thành phần lực cắt trọng trường trên mái dốc |
| **Địa chất / Nhóm đá (Lithology)** | **30%** | Phản ánh độ bền cơ lý, mức độ phong hóa và nứt nẻ |
| **Lượng mưa tích lũy 3 ngày** | **30%** | Tác nhân kích hoạt bão hòa nước lỗ rỗng và trượt nông |

Lớp thạch học được mô phỏng từ DEM và độ dốc để kiểm thử quy trình; các mã lớp không phải ranh giới địa chất đã xác minh.

## 2. Bảng chấm điểm Nhóm đá / Thạch học (đọc từ `inputs/lithology_rules.csv`)
| Mã thành tạo | Nhóm đá (Lithology) | Điểm | Giải thích |
|---|---|---|---|
| `Q_al` | Trầm tích sườn tích – aluvi thung lũng Sông Leng | **2** | Quy ước lớp thử nghiệm; tên và điểm lấy theo cấu hình mô hình hiện có, chưa xác nhận bằng polygon địa chất khảo sát. |
| `PR_kd` | Đá phiến kết tinh hệ tầng Khâm Đức (nứt nẻ trung bình) | **3** | Quy ước lớp thử nghiệm; cần đối chiếu chú giải bản đồ địa chất gốc và dữ liệu phong hóa/nứt nẻ. |
| `PZ_bg` | Granitoid phức hệ Bến Giằng – Quế Sơn phong hóa sâu | **4** | Quy ước lớp thử nghiệm; mô tả phong hóa sâu chưa được xác nhận theo từng polygon trong phạm vi nghiên cứu. |
| `FZ_tm` | Đới dập vỡ kiến tạo – đứt gãy Trà My – Trà Leng | **5** | Quy ước lớp thử nghiệm; không đại diện cho ranh giới đứt gãy đã được số hóa/kiểm chứng. |

## 3. Phân cấp Chỉ số Nguy cơ Sạt lở (LSI)
| Cấp nguy cơ | Ngưỡng LSI | Ý nghĩa cảnh báo |
|---|---|---|
| **Thấp** | `< 2.2` | Sườn ổn định tương đối |
| **Trung bình** | `2.2 – 3.0` | Theo dõi khi mưa kéo dài |
| **Cao** | `3.0 – 3.8` | Nguy cơ sạt lở cao, cảnh báo dân cư |
| **Rất cao** | `≥ 3.8` | Xung yếu đặc biệt, cần sơ tán khẩn cấp |
