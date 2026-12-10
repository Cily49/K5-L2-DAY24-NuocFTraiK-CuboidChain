# Guideline v0 · Nước F Trái K · Day 24

Gán **Shape** cuboid trong phạm vi 50 m theo khoảng cách ngang LiDAR. Năm lớp gồm Car, Truck, Bus, Pedestrian và Cyclist. Dùng mét cho tọa độ và kích thước, radian cho yaw trong CSV. Đối chiếu camera với ba góc Top, Side và Front trước khi lưu.

| Rule ID | Cách gán và kiểm | Mã lỗi |
| --- | --- | --- |
| R-NFTK-01 | Nếu ước lượng phần thân bị che đạt khoảng 15–20% trở lên, bật `occluded` và ghi dấu hiệu camera. Ca sát ngưỡng chưa rõ thì chuyển phân xử. | E8 nhẹ |
| R-NFTK-02 | Với hộp có dưới 5 điểm trong lòng, mở camera để xác nhận vật. Giữ hộp nếu camera thấy rõ vật đủ điều kiện. Chỉ xóa khi có bằng chứng hộp không có vật thật. Vật đủ điều kiện chưa có hộp là E5, mức nặng ở ≤30 m và chính ở trên 30–50 m. | E5 nặng hoặc chính, E6 chính |
| R-NFTK-03 | Đặt mũi tên theo hướng đầu xe hoặc mặt người trên camera. Sai hướng trên 30° đến 90° tính chính, trên 90° tính nặng. Trục cụm điểm hỗ trợ kiểm độ lệch, camera dùng để xác nhận đầu và đuôi. | E1 |
| R-NFTK-04 | Căn đáy `z − h/2` theo mặt đường cạnh vật trong Side. Nếu chênh trên 0,30 m, dịch cả hộp theo z rồi kiểm lại chiều cao. | E2 chính |
| R-NFTK-05 | Xe con và van chở người dùng Car. Bán tải, van chở hàng và xe tải dùng Truck theo guideline Day 13. Dùng kết cấu thùng và khoang chở để phân biệt van. Ca không rõ chuyển phân xử. Xe chở nhiều khách dạng buýt dùng Bus. Người đi bộ hoặc dắt xe dùng Pedestrian, người đang cưỡi xe dùng Cyclist. | E4 chính, nhầm Pedestrian/Cyclist là nặng |
| R-NFTK-06 | Căn tâm theo cụm điểm ở Top/Front. Rà E3 nếu bất kỳ chiều nào lệch quá 15% so với vật hoặc ngoài Bảng 4.3. Rà E7 nếu tâm lệch rõ (dấu hiệu thường gặp trên 0,30 m). Khi chấm Gold, E7 dùng BEV-IoU từ 0,50 đến dưới 0,70 ở cặp đã ghép. | E3, E7 chính |

Ghi mã frame, ID hộp nếu có, dấu hiệu quan sát và hành động. Nếu thiếu vật ở lượt quét, ghi vùng/vị trí vật nghi thiếu thay cho ID hộp. [Quy định mã lỗi của đề](../docs/lab-day24.html#khuon-ma-loi)
