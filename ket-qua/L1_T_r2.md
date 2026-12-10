# L1 · tác giả vòng 2 · Bình

Rà bản `snapshots/r1_L1_K2.csv` (60 hộp) theo [guideline v1](guideline_v1.md), đối chiếu sáu frame `s01f08`, `s01f16`, `s02f50`, `s03f51`, `s04f07`, `s05f39` bằng camera nhiều góc và LiDAR. Giữ ID chuẩn của bản K2 vòng 1 để nối audit.

- Đầu ra: [snapshot T vòng 2](snapshots/r2_L1_T.csv), 39 hộp trong phạm vi 30 m.
- Đã loại 21 hộp có tâm ngoài 30 m, trong đó có #58, #108 và #121 (các hộp từng nghi E3 hoặc E1 ở vòng 1).
- Không thêm hộp. Sửa 4 hộp, lớp giữ nguyên:

| Frame | ID | Bằng chứng | Thay đổi |
| --- | --- | --- | --- |
| s01f08 | 57 | Cam06 thấy van trắng chở người chạy dọc làn ngược chiều; hộp cũ xoay ngang khoảng 90° và chỉ ôm đầu xe. Mặt hông LiDAR ở x ≈ 14,05 m, trải y từ −5,0 đến −0,3 m, nóc 0,16 m | Dựng lại theo cụm điểm: tâm (15,04; −2,65), dài 4,80, rộng 1,98, cao 2,22 m, yaw 1,5708; đáy −2,06 m |
| s04f07 | 103 | MPV nâu sát xe ở cam01/cam07; điểm LiDAR từ mặt đường −1,80 đến nóc 0,03 m | Giữ đáy, cao 1,52 → 1,83 m |
| s04f07 | 105 | Mặt đường cạnh xe −1,68 m, đáy cũ −1,46 m; nóc 0,08 m | Hạ đáy về −1,68 m, cao 1,62 → 1,76 m |
| s04f07 | 114 | MPV bạc ở cam09 có nóc cao hơn hộp; điểm từ −1,90 đến −0,03 m | Hạ đáy về −1,90 m, cao 1,52 → 1,87 m |

## Checker trên phạm vi 30 m

Cờ trước T → sau T: **20 → 21** (5 E2, 4 E3, 12 E7).

- Cờ mới: E7 ở #114 sau khi đổi chiều cao. Tâm theo cụm điểm lệch dưới 0,3 m, giữ.
- #57 còn E3 vì van 4,80 × 1,98 × 2,22 m vượt khoảng kích thước Car. Camera thấy cửa sổ hông nên xe là van chở người, vẫn là Car theo R-NFTK-05.
- E2 ở #87, #99, #100, #119, #362: ba cách đo mặt đất không khớp nhau, hoặc camera thấy đáy hộp sát bánh xe. Riêng #362 (Bus, 27 m): checker đề xuất hạ 0,37 m, nhưng hạ thì nóc xe lòi ra khỏi hộp và cam01 thấy đáy hộp đã sát gầm xe, nên giữ.
- E3 ở #73, #93, #361: xe bị che một phần hoặc thuộc nhóm xe ngắn; giữ theo phần quan sát được. #361 là van xanh, camera chưa thấy rõ khoang chở. Đề xuất phân xử lớp nếu K1 thấy được thêm góc nhìn.
- 11 cờ E7 còn lại: lệch dưới 0,3 m khi căn theo mép gần LiDAR.

## Ca chuyển K1 xem

- **s01f08, nghi E5:** cam07 và cam08 thấy một người áo xanh đeo balo đỏ ngồi trên xe đạp hoặc xe máy, sau hàng cây bên phải, khoảng x ≈ −15 m, y ≈ −1 m. Hàng cây dày nên LiDAR không tách được cụm người, tác giả chưa đặt hộp. Nhờ K1 xem trên CVAT: nếu xác định được vị trí thì thêm hộp; lớp (Cyclist hay Pedestrian) đưa đi phân xử.

Bản này được dựng từ `r1_L1_K2.csv` bằng đo LiDAR và chiếu camera, chưa nạp vào CVAT trên máy Bình. K1 nạp `r2_L1_T.csv` vào CVAT local theo cách nhóm đang làm, rồi đối chiếu theo ID chuẩn.
