# Phiên thực hành Day 24 · Nước F Trái K, L2

- Quy mô nhóm 4 người, 4 phần việc L1–L4, 6 frame mỗi phần.
- [Bảng phân vai hai vòng](TEAM.md)
- Data-VF đã tìm thấy tại máy làm việc, gồm 5 sequence và 300 file LiDAR BIN.
- Phần việc chính thức chờ mã nhóm, SEED và danh sách 24 frame Coach giao. Khi nhận, lưu danh sách theo đúng thứ tự vào `local/frames.txt`, tạo hai lịch bằng lệnh dưới và ghi SHA256 của danh sách cùng SEED vào đây.

```sh
python scripts/session.py local/frames.txt Bình Huyền Nam Ngọc --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt Bình Huyền Nam Ngọc --round 2 --out ket-qua/schedule_r2.csv
```

Giữ snapshot riêng ở các mốc r0, T, K1 và K2 theo từng phần việc. Chốt snapshot K2 vòng 2 trước khi lấy mẫu QC5 và đối chiếu Gold.

## Kiểm tra môi trường trước khi nhận frame

CVAT local và SDK cùng phiên bản 2.84.0. Đăng nhập, API task và ảnh ngữ cảnh đều đã kiểm tra. Task pilot số 1 dùng hai frame Day 14 (`s02f20`, `s04f54`). Đã nạp 48 cuboid Shape, xuất lại 48 cuboid và chạy checker trên snapshot đã xuất. Pilot lưu riêng ở `local/` phục vụ thử quy trình.

Đã chạy PointPillars CPU với cấu hình Day 14 trên frame pilot `s02f20`. Lần chạy tạo mới 14 hộp, gồm 12 Car và 2 Cyclist. Kết quả này dùng để xác nhận môi trường pre-label.
