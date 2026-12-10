# Bàn giao lượt T · L4 · Ngọc

L4 có sáu frame. Snapshot xuất trực tiếp từ CVAT task 5 sau khi lưu. [Snapshot r1 L4 T](snapshots/r1_L4_T.csv) · [Lịch vòng 1](schedule.csv)

## Kết quả lượt T

Xuất phát từ 73 hộp r0. Sau đối chiếu camera và LiDAR, đã chỉnh 21 hộp, bỏ 14 hộp và thêm 5 hộp, còn 64 hộp. Checker báo 46 cờ ở r0 và 25 cờ ở lượt T. Các cờ còn lại cần được đối chiếu khi kiểm chéo.

| Frame | Bằng chứng và thay đổi để K1 đối chiếu |
| --- | --- |
| s01f43 | Camera cam07 thấy hai người đang lái xe, thêm Cyclist #350 và #351. Cam03 thấy đuôi van ở #285, quay yaw 180°. |
| s02f47 | Bỏ #294–#296 tại các thân cây và #297 tại lan can. Dùng cam01/cam03/cam05/cam07 và các cụm điểm đứng/dải điểm mỏng để đối chiếu. |
| s03f08 | Bỏ #311–#315 phủ hàng rào và bồn cây. Thêm Cyclist #352 tại người đang ngồi trên xe ở cam07. Đổi #307 thành Truck theo thùng chở hàng và cập nhật tâm theo lần lưu trên CVAT (y ≈ −18,60 m), quay #300 theo đầu xe ở cam09 và chỉnh đáy #302. |
| s04f30 | Đổi #327 từ Car thành Cyclist, căn lại hộp quanh xe tay ga. Thêm Bus #353, xác nhận thân xe sau lan can ở cam05 và cụm điểm kéo dài theo y. Căn đáy #320 và #328. |
| s04f45 | Bỏ #336 vì hộp cắt qua dải lan can, hình học LiDAR không có thân xe. |
| s05f06 | Bỏ #341, #343 và #348 ở dải bụi hoa. #349 đã được bỏ ở lần lưu cuối trên CVAT. Thêm Truck #354 đối diện cam09, căn mặt đầu xe theo cụm LiDAR gần y=10,76 m. Căn đáy minivan #345. |

## Ca ưu tiên dành cho K1

- s03f08 #305, #309 và #310 bị xe gần hơn che phần lớn. Xác nhận lại danh tính các vật và mức che trước khi đổi hình học.
- s01f43 #285 có thân van cao và phần dưới bị che. Rà ranh giới Car/Truck/Bus bằng góc camera còn lại.
- s05f06 #349 đã được bỏ. Có thể đối chiếu bản r0 với cam08 nếu nghi điểm LiDAR ở xa thuộc một vật riêng. #354 có cờ trục E1 do cụm LiDAR dày ở mặt đầu, dùng cam09 xác định hướng.
- s04f30 #326 ở sát 50 m. Kiểm xem cụm điểm nền dùng để báo E2 có cùng mặt đường với bánh xe không.

K1 vòng 1 là Bình. Đối chiếu trên đúng bản lượt T này và dùng ID ở snapshot khi ghi audit lượt 2.
