# Bắt đầu phần việc Day 24

Mỗi người nhận 6 frame trong Data‑VF. PointPillars đã chạy cho cả 24 frame. Tải danh sách frame và dùng snapshot r0 đúng phần việc để bắt đầu.

| Tác giả | Phần việc | Danh sách frame | Snapshot r0 | Ai kiểm vòng 1 |
| --- | --- | --- | --- | --- |
| Bình | L1 | [6 frame](frames/L1.txt) | [77 cuboid](snapshots/r0_L1.csv) | Huyền → Nam |
| Huyền | L2 | [6 frame](frames/L2.txt) | [64 cuboid](snapshots/r0_L2.csv) | Nam → Ngọc |
| Nam | L3 | [6 frame](frames/L3.txt) | [87 cuboid](snapshots/r0_L3.csv) | Ngọc → Bình |
| Ngọc | L4 | [6 frame](frames/L4.txt) | [73 cuboid](snapshots/r0_L4.csv) | Bình → Huyền |

[Lịch vòng 1](schedule.csv) · [Lịch vòng 2](schedule_r2.csv) · [Guideline v0](guideline_v0.md)

## Tác giả mở task và sửa 6 frame

- Trên máy Ngọc đã có task CVAT local 2, 3, 4 và 5 tương ứng L1, L2, L3 và L4. Nếu cả nhóm dùng máy này, mở task đúng phần, kiểm 6 frame và ảnh camera.
- Trên máy khác, bật CVAT local và dùng `scripts/vf_cvat.py prelabel` của repo Day 14 để tạo task trống. Truyền `--frames` là đường dẫn đến đúng file `ket-qua/frames/L<n>.txt` từ bảng trên. Dùng một tên task riêng theo phần việc. Sau khi kiểm 6 frame và ảnh camera, nạp r0 bằng lệnh dưới từ gốc repo Day 24. Ví dụ dùng L1, thay `123` và tài khoản bằng giá trị của máy bạn.

```sh
python scripts/prelabel.py push ket-qua/snapshots/r0_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task 123
```

CVAT cấp ID hộp mới khi tạo task trên máy khác. Trước khi sửa, xuất một bản r0 kiểm tra ở `local/`, đối chiếu số hộp, frame và hình học với r0 trên Git. Sau đó giữ nguyên task cho cả T, K1 và K2 để mã ID trong audit khớp snapshot của từng lượt.

## Kết thúc từng lượt

1. **Tác giả** sửa nhãn theo guideline v0, lưu trong CVAT và xuất `ket-qua/snapshots/r1_L<n>_T.csv`. Báo cho K1 khi đã lưu.
2. **K1** kiểm đúng bản T, ghi lỗi vào `audit_log_r1.csv` theo [mẫu](../templates/audit_log_r1.csv). Dùng `luot=2` và ID của bản T. Lưu rồi xuất `r1_L<n>_K1.csv`.
3. **K2** kiểm đúng bản K1, dùng `luot=3` và ID của bản K1. Lưu rồi xuất `r1_L<n>_K2.csv`. Bình tổng hợp audit vòng 1 từ các thành viên.
4. **Vòng 2** giữ tác giả và frame, đổi K1/K2 theo lịch. Sau khi chốt guideline v1, chạy [checker](checks.py) trước khi chuyền và xuất ba snapshot `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`.

Ví dụ xuất snapshot sau lượt T của L1:

```sh
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task 123 --out ket-qua/snapshots/r1_L1_T.csv
```

Mỗi thành viên chỉ đưa lên Git các snapshot và phần audit mình phụ trách. Ảnh camera, LiDAR BIN/PCD, BEV và mật khẩu giữ trên máy local. [Hướng dẫn đầy đủ](../ngay-24/lab-24.md)
