# AHP: ma trận so sánh cặp và kiểm tra tính nhất quán

## 1. Không suy ra ma trận từ trọng số có sẵn
AHP cần ma trận so sánh cặp được xây dựng từ đánh giá tầm quan trọng tương đối giữa từng cặp tiêu chí. Không được lấy bộ trọng số 0,40–0,30–0,30 rồi tạo ngược ma trận và tuyên bố CR=0 là bằng chứng đã đánh giá chuyên gia.

## 2. Ma trận ví dụ để minh họa phép tính
Ma trận sau chỉ là **ví dụ tính toán**, không phải kết quả khảo sát chuyên gia hoặc trọng số chính thức của nhóm. Nhóm cần thảo luận và xác nhận trước khi sử dụng trong đồ án.

| Tiêu chí | Độ dốc S | Địa chất L | Mưa R |
|---|---:|---:|---:|
| Độ dốc S | 1 | 2 | 2 |
| Địa chất L | 1/2 | 1 | 1 |
| Mưa R | 1/2 | 1 | 1 |

Đây là ma trận nhất quán vì S được đánh giá gấp đôi L và R, còn L và R ngang nhau. Vector trọng số xấp xỉ (0,50; 0,25; 0,25). Với ma trận nhất quán hoàn hảo, lambda_max = 3, CI = 0, CR = 0. Kết quả này chỉ minh họa cách tính; nó không chứng minh lựa chọn mức ưu tiên là phù hợp thực địa.

## 3. Công thức
- Tổng từng cột của ma trận A.
- Chuẩn hóa từng phần tử: a'ij = aij / tổng cột j.
- Trọng số w_i = trung bình hàng i của ma trận chuẩn hóa.
- Tính vector Aw.
- lambda_i = (Aw)_i / w_i; lambda_max = trung bình các lambda_i.
- CI = (lambda_max − n)/(n − 1).
- CR = CI / RI.

Với n=3, RI thường dùng = 0,58. CR < 0,10 là ngưỡng tham khảo phổ biến. Với ma trận nhất quán hoàn hảo, CR bằng 0.

## 4. Bảng kết quả phải điền
| Thông số | Kết quả nhóm |
|---|---|
| Ma trận so sánh cặp được nhóm xác nhận | Chưa xác nhận |
| Vector trọng số S, L, R | Chưa chốt |
| lambda_max | Chưa tính từ ma trận chính thức |
| CI | Chưa tính từ ma trận chính thức |
| RI (n=3) | 0,58 |
| CR | Chưa tính từ ma trận chính thức |
| Người/nhóm xác nhận đánh giá | Cần bổ sung |

## 5. Lưu ý
Nếu nhóm chưa có chuyên gia/phiếu đánh giá, hãy gọi đây là “trọng số giả định phục vụ thử nghiệm” hoặc dùng trọng số kịch bản, không gắn nhãn AHP chính thức. Khi thay đổi trọng số, chạy lại cả hai kỳ mưa với cùng một bộ trọng số để đảm bảo so sánh công bằng.
