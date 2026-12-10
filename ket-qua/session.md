# Phiên thực hành Day 24 · Nước F Trái K, L2

- Quy mô nhóm 4 người, 4 phần việc L1–L4, 6 frame mỗi phần.
- [Bảng phân vai hai vòng](TEAM.md)
- Data-VF đã tìm thấy tại máy làm việc, gồm 5 sequence và 300 file LiDAR BIN.
- Nhóm tự chọn 24 frame từ Data-VF với SEED `20261210`. Mỗi người có 6 frame riêng, gồm ít nhất một frame của mỗi sequence. Hai frame pilot được loại khỏi mẫu.
- Chọn theo các dải chỉ số dài 12 frame trong từng sequence để rải mẫu theo thời gian. Giữ thứ tự 6 frame của từng phần việc khi tạo lịch.
- SHA256 của danh sách 24 frame dùng cho cả hai vòng: `7baa971ac59bab57986d737be398ca045fb313dd618bb6ed770d4502ad558140`.
- Lịch chuyền: [vòng 1](schedule.csv) và [vòng 2](schedule_r2.csv).

Giữ snapshot riêng ở các mốc r0, T, K1 và K2 theo từng phần việc. Chốt snapshot K2 vòng 2 trước khi lấy mẫu QC5 và đối chiếu Gold.

## Kiểm tra môi trường trước khi nhận frame

CVAT local và SDK cùng phiên bản 2.84.0. Đăng nhập, API task và ảnh ngữ cảnh đều đã kiểm tra. Task pilot số 1 dùng hai frame Day 14 (`s02f20`, `s04f54`). Đã nạp 48 cuboid Shape, xuất lại 48 cuboid và chạy checker trên snapshot đã xuất. Pilot lưu riêng ở `local/` phục vụ thử quy trình.

Đã chạy PointPillars CPU với cấu hình Day 14 trên frame pilot `s02f20`. Lần chạy tạo mới 14 hộp, gồm 12 Car và 2 Cyclist. Kết quả này dùng để xác nhận môi trường pre-label.

## Snapshot đầu vào r0

PointPillars chạy trên 24 frame tự chọn với cấu hình Day 14. Đã đối chiếu hộp từ CSV pre-label với snapshot xuất lại từ CVAT theo frame, lớp và hình học.

| Phần việc | Tác giả | ID task CVAT local | Số frame | Số cuboid r0 |
| --- | --- | ---: | ---: | ---: |
| L1 | Bình | 2 | 6 | 77 |
| L2 | Huyền | 3 | 6 | 64 |
| L3 | Nam | 4 | 6 | 87 |
| L4 | Ngọc | 5 | 6 | 73 |

Tổng 301 cuboid trên 24 frame. Các task trên máy này đã sẵn sàng cho lượt tác giả.

## Chuyển L2 sang CVAT local của Nam để kiểm K1

Nam tạo task `D14-DAY24-NFTK-L2-A` (ID 24) trên CVAT local 2.81.0 và nạp bản `r1_L2_T.csv` của Huyền. Bản xuất lại có 53 cuboid trên đúng sáu frame; lớp, hình học và `occluded` khớp bản của Huyền. CVAT cấp ID hộp mới khi nạp, nên `snapshots/r1_L2_T.csv` dùng ID của task 24 làm mốc nối audit K1. Bản CSV gốc của Huyền được giữ trong lịch sử Git trước lần chuyển này. Ngọc kiểm K2 của L2 trên cùng task 24 để giữ ID nhất quán.

Nam kiểm K2 của L1 trên CVAT local task 25 sau khi Huyền hoàn tất K1. Task dùng đúng 6 frame L1 và 60 hộp. Nam xác nhận đã kiểm đủ các frame, không phát hiện lỗi và không sửa hộp. Snapshot K2 giữ ID chuẩn của snapshot K1 để audit và so sánh nối đúng; bản xuất thô theo ID task local lưu riêng trong `local/r1_L1_K2_task25.csv`.

## L3 K2 và guideline v1

CVAT local task 23 là bản T L3 (86 hộp), không phải K1. Đã tạo task 26 `D14-DAY24-NFTK-L3K2-A` trên CVAT local từ Data-VF, nạp snapshot `r1_L3_K1.csv` (84 cuboid, 6 frame) để làm đầu vào K2. Task 26 cần được kiểm trực tiếp đủ sáu frame trước khi xuất K2 và audit; chưa ghi kết quả K2 khi chưa hoàn tất kiểm bằng camera/LiDAR.

Guideline v1 và form CR áp dụng Đơn A: phạm vi 30 m, dung sai kích thước ±5% cho Car/Truck/Bus và ±10% cho Pedestrian/Cyclist. Đơn B không áp dụng. ĐX-02 và ĐX-03 được ghi chờ duyệt, không áp dụng ở vòng 2.


## L3 ? t?c gi? v?ng 2 c?a Nam

Nam r? snapshot K2 v?ng 1 tr?n CVAT local task 26 theo guideline v1, ??i chi?u ?? s?u frame v?i camera v? LiDAR. Gi? 84 h?p; s?a c? `occluded` cho `s03f20 #228` v? xe b? ph??ng ti?n kh?c che m?t ph?n r? tr?n camera. Theo ph?m vi 30 m c?a v1, ?? lo?i 29 h?p ngo?i ph?m vi. Snapshot l??t t?c gi? v?ng 2: `snapshots/r2_L3_T.csv` (55 h?p tr?n s?u frame, c?ng ID chu?n K2). Ch?a c? ch?nh s?a h?nh h?c/l?p n?o ?? b?ng ch?ng ?? thay ??i th?m.

## L2 K2 vòng 2 của Nam

Nam kiểm đủ sáu frame trên CVAT local task 24 từ snapshot r2_L2_K1.csv. Giữ 36 cuboid; đã rà các cờ checks.py và trường hợp người/xe bằng camera và LiDAR. Sáu cờ còn lại đều có lý do giữ được ghi trong L2_K2_r2.md; không phát hiện lỗi nhãn mới. Snapshot K2 r2_L2_K2.csv khớp K1 và giữ ID chuẩn để nối audit. Nhật ký K2 chỉ có hàng tiêu đề.
