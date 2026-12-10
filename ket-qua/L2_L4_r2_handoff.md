# Bàn giao K1 vòng 2 · L2 và L4

Áp dụng [guideline v1](guideline_v1.md) theo Đơn A. Phạm vi tính theo tâm cuboid trong mặt phẳng LiDAR, tối đa 30 m. So số cờ trước và sau trên cùng phạm vi 30 m. Giữ đúng ID CVAT của bản cuối vòng 1 trên máy này.

| Phần | Tác giả | K1 | K2 tiếp theo | Ngoài 30 m | Cuboid giữ | Cờ trước T → sau T → sau K1 |
| --- | --- | --- | --- | ---: | ---: | --- |
| L2 | Huyền | Ngọc | Nam | 18 | 36 | 7 → 7 → 6 |
| L4 | Ngọc | Huyền | Bình | 17 | 52 | 20 → 20 → 20 |

## L2

- Lượt T căn chiều ngang Bus #355 từ 2,98 m xuống 2,66 m và đặt tâm x = 3,36 m. Cụm LiDAR thân xe trải từ khoảng x = 2,06 đến 4,68 m, đối chiếu mặt bên ở cam05/cam06.
- Lượt K1 bật che khuất cho #143 vì lan can che phần dưới thân và bánh xe trong cam09. Cờ E7 trên cùng hộp hết sau khi cập nhật thuộc tính che khuất.
- #357 vẫn có cờ E6 do cụm điểm thưa. Cam01, cam03 và cam07 xác nhận người đi bộ, nên giữ hộp.
- Cờ E7 ở #126, #127, #166 và #177 nghi do điểm tập trung ở một phần mặt xe. Camera giữ được biên thân nên chưa dời tâm. Ở #355, mặt bên và đuôi xe chiếm phần lớn điểm trên LiDAR. Giữ tâm theo hai biên đã đối chiếu.

[Snapshot T](snapshots/r2_L2_T.csv) · [Snapshot K1](snapshots/r2_L2_K1.csv) · [Audit K1](audit_log_r2_L2_K1.csv)

## L4

- Lượt T loại 17 hộp ngoài 30 m. Lượt K1 bật che khuất cho #279 vì xe trắng làn gần che sườn xe đen trong cam01/cam03.
- E2 ở #290 và #352. Điểm sát vật cho mặt đường hoặc vỉa gần đáy hộp hơn nền ở vùng checker lấy mẫu. Giữ đáy theo Side.
- #287 còn E2/E3 vì chân và biên thân bị xe đạp che. #305 còn E2 vì xe trước che phần dưới. Giữ tạm hình học, chuyển phân xử khi có thêm góc nhìn.
- #298 còn E3 do hộp ngắn hơn khoảng chuẩn của lớp. Camera và điểm LiDAR cho thấy xe hatchback ngắn; giữ chiều dài theo vật. #410 còn E3. Camera thấy van mui cao nhưng khoang chở khuất, giữ kích thước theo nóc và chuyển phân xử lớp nếu có thêm góc nhìn.
- E7 ở #298, #301, #304, #317, #319, #320, #329, #339, #340, #342, #345 và #346. Camera còn thấy đủ biên để giữ hộp; phân bố điểm nghiêng về mặt hướng về LiDAR. E1 ở #354 do điểm dày ở mặt đầu xe; cam09 xác nhận đúng hướng mũi tên.

[Snapshot T](snapshots/r2_L4_T.csv) · [Snapshot K1](snapshots/r2_L4_K1.csv) · [Audit K1](audit_log_r2_L4_K1.csv)
