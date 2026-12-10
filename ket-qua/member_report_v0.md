# Báo cáo điểm yếu v0 · Nhóm Nước F Trái K

Nguồn: [audit_log_r1.csv](audit_log_r1.csv), 104 dòng lỗi đã xác nhận ở lượt 2 và lượt 3 của vòng 1 (gom từ 8 tệp audit theo lượt). Mỗi dòng là một mã lỗi trên một hộp; một hộp có hai mã thì tính hai dòng. Lịch chuyền: [schedule.csv](schedule.csv).

## Bảng 1 · Mã lỗi × tác giả

Đếm mọi lỗi K1/K2 tìm thấy trong phần việc của tác giả. Cột "Do T" là số dòng ghi `nguon_loi = T`; phần còn lại có từ pre-label và tác giả chưa sửa (`PL`), hoặc do K1 làm hỏng.

| Tác giả | Phần | Hộp bản T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Do T | Lỗi / 10 hộp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bình | L1 | 77 | 3 | 1 | 2 | 2 | 4 | 21 | 2 | 13 | 48 | 0 | 6,23 |
| Huyền | L2 | 53 | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 5 | 9 | 3 | 1,70 |
| Nam | L3 | 86 | 0 | 8 | 3 | 1 | 0 | 1 | 1 | 21 | 35 | 7 | 4,07 |
| Ngọc | L4 | 64 | 0 | 0 | 0 | 2 | 5 | 0 | 0 | 5 | 12 | 0 | 1,88 |
| **Nhóm** | | 280 | 3 | 10 | 7 | 5 | 10 | 22 | 3 | 44 | 104 | 10 | 3,71 |

Mức độ: 9 nặng, 51 chính, 44 nhẹ.

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

"Gây thêm" là dòng K2 ghi `nguon_loi = K1`, tức lỗi do lượt K1 sửa sai tạo ra.

| Người kiểm K1 | Phần | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Huyền | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nam | L2 | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 5 | 9 | 0 |
| Ngọc | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 3 |
| Bình | L4 | 0 | 0 | 0 | 1 | 3 | 0 | 0 | 4 | 8 | 1 |

Lưu ý: L1 K2 (Nam) và L2 K1 (Nam) ghi audit rỗng. K2 của L3 do Nam ghi trong khi Nam là tác giả L3, nên số "bỏ lọt" của Ngọc ở L3 có thể thấp hơn thực tế. Lượt kiểm độc lập vòng 2 của Bình trên L3 tìm thêm 2 hộp có nóc bị cắt sau khi K1 vòng 1 hạ đáy (#209, #256).

## Mỗi người một điểm yếu, một hành động

Chỉ số chung cho cả bốn người: **lỗi xác nhận trên 10 hộp trong phần việc mình làm tác giả** (dòng audit lượt 2 và 3 chia cho số hộp ở bản T của vòng, nhân 10). Đo hai vòng theo cùng cách đếm.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | ---: | ---: |
| Bình | L1 giữ lại hộp ma và thiếu cờ che khuất: E6 21/48, E8 13/48, đều có từ pre-label | Mở camera cho mọi hộp dưới 5 điểm trước khi lưu; bật `occluded` khi camera thấy bị che ≥ 15–20% | 6,23 | 3,12 |
| Huyền | E8 chiếm 5/9 lỗi của L2 | Duyệt cờ `occluded` từng hộp trên hai camera trước khi xuất | 1,70 | 0,85 |
| Nam | L3 có E8 21/35 và E2 8/35 | Kiểm `occluded` trên camera và đáy hộp ở view Side cho mọi hộp | 4,07 | 2,04 |
| Ngọc | 5/12 lỗi là E5 (thiếu vật), 3 lỗi nặng | Quét từng frame trong 30 m tìm cụm LiDAR chưa có hộp trước khi chuyền | 1,88 | 0,94 |

Mục tiêu đặt ở mức giảm một nửa so với vòng 1. Repo chưa có bản ghi mục tiêu chốt trước vòng 2, nên bảng này cần cả nhóm xác nhận lại trước khi nộp.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất |
| --- | ---: | --- | --- |
| E8 | 44 | R-NFTK-01 chưa nêu bằng chứng tối thiểu để bật/tắt `occluded` | ĐX-02 (chờ duyệt) |
| E6 | 22 | R-NFTK-02 chưa nêu khi nào được xóa hộp thưa điểm | ĐX-03 (chờ duyệt) |
| E3, E5 | 17 | Phạm vi 50 m và khoảng kích thước rộng khiến hộp xa thưa điểm khó kiểm | ĐX-01 · Đơn A (đã duyệt): phạm vi 30 m, dung sai ±5% / ±10% |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
