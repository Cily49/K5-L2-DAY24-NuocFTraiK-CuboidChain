# Báo cáo kiểm luật · Day 24

## Luật trong checker

| Luật | Mã | Điều kiện gắn cờ và điểm cần đối chiếu |
| --- | --- | --- |
| R_DAY | E2 | Khoảng cách từ đáy hộp tới nền địa phương >0,30 m, khi vùng lân cận có đủ điểm để ước lượng nền. Đường dốc hoặc vỉa hè cần xem ở Side. |
| R_SIZE | E3 | Sàng lọc hộp ngoài khoảng chuẩn của lớp, với biên ±5% cho Car/Truck/Bus và ±10% cho Pedestrian/Cyclist theo Đơn A. Đây là cờ để người kiểm đối chiếu kích thước với vật trên camera/LiDAR, không tự kết luận vật sai kích thước chỉ từ khoảng lớp. Xe đặc chủng có thể hợp lệ. |
| R_PTS | E6 | Dưới 5 điểm LiDAR trong hộp. Mở camera để phân biệt hộp ma với vật thật bị che hoặc ở xa. |
| R_TRUC_DIEM | E1 | Hộp phương tiện thấy rõ có ít nhất 25 điểm thân. Trục chính của cụm điểm thu được qua PCA lệch trục hộp >30°. Chỉ đo theo trục, phải xem camera để xác định đầu và đuôi. |
| R_HOP_TRUNG | E6 | Hai hộp cùng lớp có BEV-IoU >0,30 và chồng theo z ít nhất 50% chiều cao hộp thấp hơn. Dùng ID lớn hơn theo thứ tự chuỗi làm khóa cờ. Chọn giữ hộp nào sau khi xem ảnh. |
| R_LECH_TAM | E7 | Hộp xe thấy rõ có ít nhất 25 điểm thân. Độ phủ giữa phân vị 10–90 dọc và ngang ít nhất bằng nửa chiều tương ứng. Tâm khoảng điểm lệch tâm hộp >0,30 m. Bề mặt xe lấy mẫu bất đối xứng vẫn có thể tạo cờ. |

## Kiểm thử

Trên lô tự tạo với nền phẳng và ba cụm xe, bộ đối chứng 3 hộp chuẩn sinh **0 cờ**. Bộ sửa cố ý sinh **6 cờ** đúng thiết kế. Hộp 10 quay 90° gây E1, hộp trùng 21 gây E6, hộp 30 dịch 0,55 m gây E7, và hộp 40 sai đáy, sai kích thước và thiếu điểm gây E2/E3/E6. Bài thử có thể lặp ở máy nhóm bằng `python local/checker_demo.py`.

Checker cũng đọc LiDAR thật của 3 frame dùng trong Day 14 để kiểm đường dẫn và định dạng. Trên pre-label, 74 hộp cho 54 cờ. Trên bản hộp đã sửa của cùng 3 frame, 38 hộp cho 22 cờ. Trong 22 cờ còn lại có 15 cờ R_LECH_TAM, nên quy tắc này chỉ dùng chọn ca cần xem bằng mắt. Hai lần chạy thử sử dụng dữ liệu kiểm tra kỹ thuật và chưa phân xử từng cờ.

Trên task CVAT pilot gồm hai frame, checker đọc đúng snapshot 48 cuboid vừa xuất và sinh 36 cờ để rà thử luồng.

## Cách đo trên lô chính thức

Đo trên snapshot T và K1 của cả 4 phần việc. Dùng khóa phiên bản, frame, ID hộp và mã lỗi để nối audit. Ca E5 không có ID hộp đi vào lượt quét frame. Cờ chưa khớp audit phải mở lại đúng chứng cứ trước khi quyết định cờ nhầm.

Chưa có lịch frame, audit và snapshot Day 24. Precision và recall của lô chính thức chờ tử số và mẫu số từ `scripts/script_eval.py`.

```sh
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```
