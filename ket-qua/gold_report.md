# Báo cáo đối chiếu Gold · Nhóm Nước F Trái K

> **Trạng thái:** nhóm chưa nhận bảng Gold của coach. Các ô Gold bên dưới để trống, điền đúng số coach chiếu. Ba nhận xét hiện dựa trên số liệu nội bộ (audit, QC5 và đo lại bằng LiDAR/camera), **không phải số Gold**. Khi có bảng, đối chiếu lại từng nhận xét.

Bộ nhãn được chấm: bản v1 `snapshots/r2_L1_K2.csv` … `r2_L4_K2.csv` (183 hộp, 24 frame, phạm vi 30 m), khóa trước QC5 tại commit `594083c` theo [decision.md](decision.md).

## Bảng coach chiếu

| Lớp | Số hộp Gold | TP | FP | FN | F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Car | | | | | |
| Pedestrian | | | | | |
| Cyclist | | | | | |
| Truck | | | | | |
| Bus | | | | | |
| **F1 có trọng số theo số hộp Gold** | | | | | |

| Chỉ số hình học | Số ca |
| --- | ---: |
| Ngược đầu (sai hướng >90°) | |
| Sai đáy | |
| Sai kích thước | |

| Cặp lượt coach so | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) |
| --- | ---: | ---: | ---: |
| ______ → ______ | | | |

## Ba nhận xét (số nội bộ, chờ đối chiếu Gold)

1. **Lỗi còn sót sau v1: thiếu vật (E5) và chiều cao (E3).**
   - QC5 xác minh 1 E5 nặng ở L1 `s01f08`: người cưỡi xe sau hàng cây ở khoảng 15 m. Đây sẽ là 1 FN Cyclist nếu Gold có vật này.
   - Lượt kiểm thêm của Bình thấy L2 `s02f17 #357` đặt sai độ sâu 4,3 m so với cụm LiDAR của người đi bộ. Hộp này dễ thành 1 FP cộng 1 FN Pedestrian.
   - E3 chiều cao chiếm 7/15 dòng audit vòng 2. Thêm 3 hộp lệch chiều cao vượt ±5% trong mẫu kiểm của Bình: L1 #107, L1 #360, L2 #174.
   - Cần so với ô "Sai kích thước" và FN Cyclist/Pedestrian của coach.
2. **Thao tác kiểm có thể gây thêm lỗi: hạ đáy hộp mà không tăng chiều cao.**
   - Ở L3, K1 vòng 1 hạ đáy #209 và #256 nhưng giữ nguyên h, làm nóc xe bị cắt. Lỗi này chuyền qua T vòng 2 và chỉ được sửa ở K1 vòng 2 (`audit_log_r2_L3_K1.csv`, nguồn lỗi K1).
   - Cách phòng tránh: sau mỗi lần dịch z, so nóc hộp với điểm cao nhất của cụm LiDAR ở view Side, rồi chạy `checks.py` trước khi chuyền.
3. **Pre-label sai mà cả nhóm không sửa trong vòng 1: chiều cao hộp PointPillars.**
   - Bốn hộp L4 (#342, #344, #307, #332) giữ nguyên số đo pre-label từ r0 đến K1 vòng 2. Chúng thấp hơn xe thật 11–33% và chỉ được sửa ở K2 vòng 2.
   - Ba hộp trong mẫu QC5 của Bình (#107, #360, #174) vẫn còn lệch chiều cao trong bản v1.
   - Pre-label giữ nguyên ở 71/183 hộp v1, nên nhóm này cần đối chiếu với ô "Sai kích thước" của Gold.

Số liệu nguồn: [audit vòng 1](audit_log_r1.csv), [audit vòng 2](audit_log_r2.csv), [qc5.csv](qc5.csv), [qc5-frames.csv](qc5-frames.csv), [member_report_v1](member_report_v1.md).
