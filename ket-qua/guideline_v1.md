# Guideline v1 · Nước F Trái K · Day 24

## Phạm vi và quy ước

Gán cuboid **Shape** cho vật trong phạm vi ngang **30 m** theo tâm vật. Năm lớp: Car, Truck, Bus, Pedestrian và Cyclist. Dùng mét cho tọa độ/kích thước và radian cho yaw trong CSV. Đối chiếu camera với Top, Side và Front trước khi lưu.

## Quy tắc gán và kiểm

| Rule ID | Cách gán và kiểm | Mã lỗi |
| --- | --- | --- |
| R-NFTK-01 | Nếu phần thân bị che khoảng 15–20% trở lên, bật `occluded` và ghi dấu hiệu camera. Nếu không đủ góc nhìn để xác định mức che, chuyển phân xử. | E8 nhẹ |
| R-NFTK-02 | Với hộp dưới 5 điểm, mở camera xác nhận vật. Giữ nếu camera thấy vật đủ điều kiện; chỉ xóa khi có bằng chứng hộp không ôm vật thật. Vật đủ điều kiện nhưng chưa có hộp trong phạm vi 30 m là E5 nặng. | E5 nặng; E6 chính |
| R-NFTK-03 | Đặt mũi tên theo đầu xe hoặc mặt người trên camera. Sai hướng trên 30° đến 90° là chính; trên 90° là nặng. Dùng trục cụm điểm để rà độ lệch, camera để xác nhận đầu/đuôi. | E1 |
| R-NFTK-04 | Căn đáy `z − h/2` theo mặt đường cạnh vật ở Side. Nếu chênh trên 0,30 m, dịch cả hộp theo z rồi kiểm lại chiều cao. | E2 chính |
| R-NFTK-05 | Car: xe con và van chở người. Truck: bán tải, van chở hàng và xe tải theo kết cấu thùng/khoang. Bus: xe chở nhiều khách dạng buýt. Người đi bộ hoặc dắt xe là Pedestrian; người đang cưỡi xe là Cyclist. Ca không rõ thì phân xử. | E4; nhầm Pedestrian/Cyclist là nặng |
| R-NFTK-06 | Căn tâm theo cụm điểm ở Top/Front. Căn kích thước theo vật quan sát được: sai số mỗi chiều tối đa **±5%** với Car/Truck/Bus và **±10%** với Pedestrian/Cyclist. Nếu phần bị che khiến không ước lượng được chiều cần kiểm, ghi chờ phân xử. Rà E7 khi tâm lệch rõ (thường trên 0,30 m); khi chấm Gold, E7 là BEV-IoU từ 0,50 đến dưới 0,70 ở cặp đã ghép. | E3, E7 chính |

Ghi frame, ID hộp nếu có, bằng chứng và hành động. Ca thiếu vật không có ID hộp phải ghi frame/vùng/vị trí nghi thiếu. Không gán vật ngoài phạm vi 30 m.

## Changelog

- **ĐX-01 · Đơn A · đã duyệt theo xác nhận của Nam:** thu phạm vi từ 50 m xuống 30 m; dung sai kích thước là ±5% cho Car/Truck/Bus và ±10% cho Pedestrian/Cyclist.
- Không áp dụng Đơn B; Cyclist vẫn là một hộp bao người đang cưỡi xe.
- ĐX-02 (làm rõ bằng chứng E8) và ĐX-03 (làm rõ bằng chứng xóa hộp thưa điểm) đang chờ duyệt; không thay đổi quy tắc vòng 2.
