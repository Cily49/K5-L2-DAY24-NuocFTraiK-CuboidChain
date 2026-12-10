# Quyết định QC5 · Day24 · vòng 2

**Người kiểm và ký:** Nam  
**Ngày:** 2026-12-11 (Asia/Bangkok)  
**Quyết định:** **Rework** cho lô K2 vòng 2.

## Khóa lô và cách lấy mẫu

- Mốc mã nguồn: commit `594083c21eb86c4262bb11097a809733274d7e60`.
- Lịch frame: `ket-qua/schedule_r2.csv`, SHA-256 `1dc248c9601bfb3cd9ac9ba01301f7555da9994fd11fef061a7efa8fcd355292`.
- Guideline: `ket-qua/guideline_v1.md`, SHA-256 `ecdbbf3e3dfc281b8eeff7536942b13ef3992b1c6492093fbf9a1d15d793017f`.
- Snapshot K2: L1 39 hộp (`668e20b30e02a93b2f966fdea4c922050f48f86bf3749a7ecda3270a0c28142a`); L2 36 (`a52af76256d4d6fafd210edbcc4c46583ec4b54b6a00f8bb44b4482de550cf03`); L3 56 (`0846c491b01b7a2e254696d9a365e07bfa993c08283b413fce057e255114a94d`); L4 52 (`c8b5e0a037f2c1811f7fb7f9e21e8dd76f99b8354f18ae73aa828c7b97e10c13`). Các mã hash trong ngoặc là SHA-256 của CSV tương ứng trong `ket-qua/snapshots/`.
- Chọn mẫu tái lập bằng `random.Random(241211)`: lấy ngẫu nhiên tối thiểu 2 hộp mỗi frame, rồi bù ngẫu nhiên để đủ 15 hộp mỗi phần. Danh sách 60 hộp nằm ở [qc5.csv](qc5.csv). Mọi hộp trong lô và mẫu đều ≤30 m theo guideline v1; không có dải >30–50 m trong snapshot để lấy.
- Mẫu gồm 15 hộp ở từng L1–L4, phủ đủ 24 frame; lớp gồm Bus 1, Car 49, Cyclist 7, Pedestrian 2, Truck 1. Có cả Bus và Truck.
- Coach **không chỉ định frame khó** (Nam xác nhận). Bảy frame do QA tự chọn để kiểm sâu: L1 `s01f08`, `s04f07`; L2 `s02f17`; L3 `s03f20`, `s04f12`; L4 `s01f43`, `s05f06`. Có 22/60 hộp mẫu ở các frame này. Đây là phương án thay thế do QA chọn; không ghi là đã đạt yêu cầu 'coach chỉ định'.

## Kết quả và căn cứ quyết định

- Nhật ký mẫu: 60/60 hộp đã xem qua ảnh chiếu camera và mặt cắt LiDAR; 56 hộp chưa thấy lỗi rõ, **4 hộp chờ phân xử** (`L1 s01f08 #59`, `L3 s05f21 #268`, `L4 s01f43 #288` và `#407`). Chưa gán mã/mức lỗi xác minh cho các hộp chờ; số lỗi nặng/chính xác minh trong mẫu hiện là **0/60**, chưa được dùng để kết luận đạt lô. Xem ghi chú từng hộp trong `qc5.csv`.
- Nhật ký quét: **24/24 frame** đã xem, mỗi phần 6 frame. Có **1/24 frame E5 nặng đã xác minh**: L1 `s01f08`, người áo xanh đeo ba lô đỏ cưỡi xe sau hàng cây ở cam07/cam08, chưa có cuboid trong snapshot K2. K1 Nam và K2 Huyền ghi cùng một ca; tính **một** E5. Cự ly khoảng 15 m trong phạm vi 30 m dựa trên vùng tác giả chỉ ra, tọa độ cần đo lại khi sửa. Xem [qc5-frames.csv](qc5-frames.csv) và audit K1/K2 L1.
- L3 `s02f32` có một người đi xe máy nghi thiếu hộp ở cam03, nhưng chưa xác minh cự ly/cụm LiDAR; ghi **chờ xác minh**, không cộng vào số E5. Bốn hộp mẫu chờ phân xử không được tính là lỗi đã xác minh.
- Áp dụng mục 8.5 của `docs/lab-day24.html`: **E5 nặng đã xác minh trong lượt quét ⇒ Rework**, ưu tiên trước các điều kiện Hold. Vì vậy không Release lô dù 56 hộp mẫu chưa thấy lỗi rõ. Vấn đề frame khó chưa được coach chỉ định và các ca chờ vẫn được ghi minh bạch.

## Việc sau quyết định

1. Bình (tác giả L1) và Huyền (K2 L1) đo lại vùng `s01f08` trên LiDAR/camera; dựng cuboid Cyclist nếu đủ căn cứ hoặc ghi phân xử có chứng cứ nếu vật không đủ điều kiện gán. Giữ nguyên snapshot đã khóa; xuất snapshot sửa thành phiên bản mới.
2. Người phụ trách từng phần phân xử ba hộp bị che và ca lớp `L4 s01f43 #407`; kiểm thêm nghi vấn `L3 s02f32`. Ghi kết quả vào audit mới, không sửa âm thầm nhật ký QC5.
3. Sau rework, QA khóa lại hash/commit, rút mẫu và quét frame cho phiên bản mới trước khi ký Release/Hold/Rework tiếp theo.
