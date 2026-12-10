# Báo cáo điểm yếu v1 · Nhóm Nước F Trái K

Nguồn: [audit_log_r1.csv](audit_log_r1.csv) (104 dòng) và [audit_log_r2.csv](audit_log_r2.csv) (15 dòng, gom từ 7 tệp audit theo lượt). Lịch: [vòng 1](schedule.csv), [vòng 2](schedule_r2.csv). Bảng 1 và 2 của vòng 1 giữ nguyên như [v0](member_report_v0.md).

> **Bản tạm:** vòng 2 chưa có K2 của L3 (Ngọc). Khi lượt này xong, gom lại `audit_log_r2.csv` và cập nhật các ô đánh dấu \*.

## Bảng 1 · Mã lỗi × tác giả, vòng 2

| Tác giả | Phần | Hộp bản T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Do T | Lỗi / 10 hộp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bình | L1 | 39 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 3 | 0 | 0,77 |
| Huyền | L2 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0,28 |
| Nam | L3 | 55 | 0 | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 5\* | 2 | 0,91\* |
| Ngọc | L4 | 52 | 0 | 1 | 4 | 0 | 0 | 0 | 0 | 1 | 6 | 0 | 1,15 |
| **Nhóm** | | 182 | 0 | 2 | 7 | 1 | 3 | 0 | 0 | 2 | 15\* | 2 | 0,82\* |

Mức độ: 3 nặng, 10 chính, 2 nhẹ (vòng 1: 9 nặng, 51 chính, 44 nhẹ).

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm, vòng 2

| Người kiểm K1 | Phần | K2 | Tổng bỏ lọt | Gây thêm | Mã bị bỏ lọt |
| --- | --- | --- | ---: | ---: | --- |
| Nam | L1 | Huyền | 0 | 0 | K2 ghi lại đúng ca E5 ở s01f08 mà K1 đã ghi, không có lỗi mới |
| Ngọc | L2 | Nam | 0 | 0 | — |
| Bình | L3 | Ngọc | \* | \* | chưa có K2 |
| Huyền | L4 | Bình | 5 | 0 | E2 1, E3 4 (chiều cao hộp thấp hơn xe 11–33%) |

## Mỗi người một điểm yếu, một hành động · kết quả vòng 2

Chỉ số: lỗi xác nhận trên 10 hộp trong phần mình làm tác giả. Tỷ lệ đạt = (vòng 2 − vòng 1) / (mục tiêu − vòng 1), giới hạn 0–1 theo [rubric](../RUBRIC.md).

| Thành viên | Điểm yếu vòng 1 | Hành động | Vòng 1 | Mục tiêu | Kết quả vòng 2 | Tỷ lệ đạt |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Bình | E6 21/48, E8 13/48 ở L1 | Camera cho hộp < 5 điểm, kiểm `occluded` | 6,23 | 3,12 | 0,77 (3/39) | 1,00 |
| Huyền | E8 5/9 ở L2 | Duyệt `occluded` trên hai camera | 1,70 | 0,85 | 0,28 (1/36) | 1,00 |
| Nam | E8 21/35, E2 8/35 ở L3 | Kiểm `occluded` và đáy ở Side | 4,07 | 2,04 | 0,91\* (5/55) | 1,00\* |
| Ngọc | E5 5/12 ở L4 | Quét frame tìm cụm chưa có hộp | 1,88 | 0,94 | 1,15 (6/52) | 0,78 |

Điểm cải thiện tạm tính: 7 × trung bình (1,00; 1,00; 1,00; 0,78) = **6,6 / 7**\*.

## Khác biệt giữa hai vòng cần lưu ý khi đọc số

- **Phạm vi và quy tắc:** vòng 2 áp dụng guideline v1 (Đơn A): chỉ gán trong 30 m thay vì 50 m, dung sai kích thước ±5% (xe) / ±10% (người). Số hộp bản T giảm từ 280 xuống 182. Hộp xa, thưa điểm, nơi tập trung E6/E8 ở vòng 1, đã ra khỏi phạm vi.
- **Vai đổi:** K1/K2 đổi chỗ theo lịch vòng 2. L1 vòng 1 có K1 Huyền ghi 48 dòng; vòng 2 K1 Nam ghi 2 dòng.
- **Kiểu lỗi đổi:** vòng 1 chủ yếu E8/E6 (66/104); vòng 2 chủ yếu E3 chiều cao (7/15) do dung sai ±5% chặt hơn.

## Ba kết luận có số

1. Lỗi trên 10 hộp của cả nhóm giảm từ **3,71** (104/280) xuống **0,82\*** (15/182). Phần lớn mức giảm đến từ việc thu phạm vi 30 m và kiểm `occluded` kỹ hơn: E8 giảm từ 44 xuống 2 dòng, E6 từ 22 xuống 0.
2. Lỗi còn lại ở vòng 2 tập trung ở **E3 chiều cao: 7/15 dòng**. Có 2 trường hợp do một lượt trước hạ đáy hộp mà không nới chiều cao (L3 #209, #256). Hành động tiếp theo: sau mỗi lần dịch z, so nóc hộp với điểm cao nhất của cụm LiDAR ở view Side.
3. Ba trên bốn thành viên đạt 100% mục tiêu, Ngọc đạt 78%. Tạm tính điểm cải thiện là **6,6 / 7**, cần chốt lại sau khi có K2 của L3. Ca E5 ở L1 s01f08 (người ngồi trên xe sau hàng cây) được K1 và K2 ghi hai dòng, chưa dựng được cuboid và chuyển QC5 phân xử.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Mục tiêu từng người chưa được ghi lên repo trước vòng 2; nhóm cần xác nhận bảng mục tiêu trước khi nộp.
