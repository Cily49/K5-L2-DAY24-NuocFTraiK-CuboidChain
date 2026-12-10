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

E3 được đo bằng ngưỡng hiện tại theo Đơn A trên nhãn vòng 1. Kết quả dùng [audit gộp vòng 1](audit_log_r1.csv) và khớp lần chạy trên tám audit theo lượt.

## Kết quả trên lô chính thức vòng 2

Chạy 8 snapshot T và K1 của L1–L4 theo [lịch vòng 2](schedule_r2.csv) và [audit gộp vòng 2](audit_log_r2.csv). Cả bốn lượt K2 đã có snapshot. L3 K2 không phát sinh dòng lỗi, nên nội dung dữ liệu của audit gộp đã đủ để chạy. Checker sinh **140 cờ** và khớp **2 cờ**. Recall theo audit là **2/12 = 16,7%**. Precision tối thiểu là **2/140 = 1,4%**.

| Mã lỗi | Cờ | Audit đối chiếu được | Khớp | Recall theo audit | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 2 | 0 | 0 | `null` | 0/2 |
| E2 | 27 | 2 | 1 | 1/2 (50,0%) | 1/27 (3,7%) |
| E3 | 24 | 7 | 1 | 1/7 (14,3%) | 1/24 (4,2%) |
| E4 | 0 | 1 | 0 | 0/1 | `null` |
| E6 | 2 | 0 | 0 | `null` | 0/2 |
| E7 | 85 | 0 | 0 | `null` | 0/85 |
| E8 | 0 | 2 | 0 | 0/2 | `null` |

Hai cờ khớp là E2 và E3 của `s03f20 #237` trên snapshot T của L3. Ba dòng E5 trong audit đi qua lượt quét frame vì không có ID hộp ở bản trước khi sửa. Hai dòng của `s01f08` ghi cùng một ca ở hai lượt kiểm. `null` biểu thị mẫu số bằng 0. Mẫu số recall là số lỗi audit đối chiếu được, còn mẫu số precision là số cờ của checker.

Cổng L3 K2 giữ **22 cờ trên 56 hộp**. Ví dụ, `s03f20 #397` bị R_DAY gắn E2 khi dùng vùng lấy mẫu rộng. Nền sát chân đo ở khoảng −1,50 m và đáy hộp ở −1,22 m, chênh khoảng 0,28 m, dưới ngưỡng 0,30 m. [Biên bản rà L3 K2](L3_K2_r2.md).

### Chạy lại

Chạy từ thư mục gốc của repo, thay đường dẫn Data-VF:

```sh
mkdir -p local/script_eval
for round in 1 2; do
  schedule=ket-qua/schedule.csv
  if [ "$round" = 2 ]; then
    schedule=ket-qua/schedule_r2.csv
  fi
  python scripts/script_eval.py ket-qua/checks.py "ket-qua/audit_log_r${round}.csv" \
    --snapshots ket-qua/snapshots --schedule "$schedule" \
    --data-vf "DUONG_DAN_DATA_VF" --round "$round" \
    --flags-out "local/script_eval/flags_r${round}.csv" --out "local/script_eval/r${round}.json"
done
```
