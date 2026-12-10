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

## Kết quả trên lô chính thức vòng 1

Chạy checker hiện tại trên 8 snapshot T và K1 của L1–L4, dùng lịch `schedule.csv` và LiDAR Data-VF của 24 frame. Nối 104 dòng audit từ tám lượt kiểm theo khóa snapshot, frame, ID hộp và mã lỗi. Lượt 2 được so với T và lượt 3 được so với K1, tức bản người kiểm nhận trước khi sửa.

Checker sinh **174 cờ**, trong đó **11 cờ khớp audit**. Recall theo audit là **11/69 = 15,9%** và precision tối thiểu là **11/174 = 6,3%**. Trong 104 dòng audit, 10 E5 không có ID hộp và 25 dòng có ID không tìm thấy trong snapshot tương ứng (17 E8, 5 E6, 2 E2, 1 E4). Các dòng đó nằm ngoài mẫu đo theo hộp.

| Mã lỗi | Cờ | Audit đối chiếu được | Khớp | Recall theo audit | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 5 | 3 | 0 | 0/3 | 0/5 |
| E2 | 41 | 8 | 7 | 7/8 (87,5%) | 7/41 (17,1%) |
| E3 | 29 | 7 | 4 | 4/7 (57,1%) | 4/29 (13,8%) |
| E4 | 0 | 4 | 0 | 0/4 | `null` |
| E6 | 2 | 17 | 0 | 0/17 | 0/2 |
| E7 | 97 | 3 | 0 | 0/3 | 0/97 |
| E8 | 0 | 27 | 0 | 0/27 | `null` |

Precision là cận dưới vì audit có thể bỏ sót lỗi. Trong 163 cờ chưa khớp có 97 cờ R_LECH_TAM. Cần xem lại bằng chứng từng trường hợp để kết luận cờ nhầm. Với `r1_L2_K1.csv`, `s02f17 #3366` có cờ E3 khớp audit và cờ E6 không khớp. Audit K2 xác nhận người đi bộ trên cam01/cam03/cam07 và ghi sửa kích thước hộp, nên cờ thưa điểm không phải căn cứ để xóa hộp. Ở `s01f31 #3344` trên cùng snapshot, audit ghi E8 vì hàng cây che dưới thân xe. Checker hiện chưa có luật đánh giá mức che khuất. `null` nghĩa là không có cờ để tính precision cho mã đó.

E3 được đo bằng ngưỡng hiện tại theo Đơn A trên nhãn vòng 1. Báo cáo ghi hiệu năng của checker hiện tại trên dữ liệu và audit vòng 1. Vòng 2 đã dùng checker để sàng lọc. Ví dụ, K2 của L1 kiểm 20 cờ trên 39 hộp và chuyển một ca E5 cấp frame ở `s01f08` sang QC5. Đo đủ vòng 2 còn chờ snapshot và audit L3 K1 của Bình, sau đó là kiểm K2 của L3 và L4.

### Chạy lại

Chạy từ thư mục gốc của repo. Gộp các audit theo lượt vào thư mục local để đo. Báo cáo gộp chính thức thuộc phần của Bình.

```sh
mkdir -p local/script_eval
awk 'FNR > 1 || NR == 1' ket-qua/audit_log_r1_L*_K*.csv > local/script_eval/audit_log_r1_working.csv
python scripts/script_eval.py ket-qua/checks.py local/script_eval/audit_log_r1_working.csv \
  --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv \
  --data-vf "DUONG_DAN_DATA_VF" --round 1 \
  --flags-out local/script_eval/flags_r1.csv --out local/script_eval/r1.json
```
