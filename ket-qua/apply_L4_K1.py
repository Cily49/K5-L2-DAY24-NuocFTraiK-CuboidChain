"""K1 vòng 1 của L4 (người kiểm Bình): sửa trên task CVAT của Ngọc (task 5), giữ nguyên ID hộp cũ.

1. s03f08 #302: Car -> Truck (E4, van chở hàng).
2. s01f43: thêm 2 Pedestrian bị thiếu (E5) cạnh bãi xe đạp, cách khoảng 14 m.

Chạy trên máy Ngọc từ gốc repo Day 24 (cần cvat-sdk khớp CVAT):
    python ket-qua/apply_L4_K1.py --task 5 --user TEN_CVAT_NGOC --dry-run
    python ket-qua/apply_L4_K1.py --task 5 --user TEN_CVAT_NGOC
Sau đó mở CVAT kiểm hai hộp mới bằng camera rồi Save và xuất r1_L4_K1.csv.
"""
import argparse
import getpass
import os
from pathlib import Path

GROUND = -1.30  # mặt đất quanh bãi xe đạp s01f43 (phân vị 5 của vùng)
NEW = [  # x, y, chiều cao; l = w = 0,6 m; yaw 0
    ("s01f43", "Pedestrian", -9.76, -10.23, 1.70),   # người áo đen
    ("s01f43", "Pedestrian", -10.61, -9.44, 1.70),   # người áo đỏ (lớp chờ phân xử)
]
RELABEL = {("s03f08", 302): "Truck"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", type=int, required=True)
    ap.add_argument("--host", default="http://localhost:8080")
    ap.add_argument("--user", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    from cvat_sdk import make_client, models

    secret = os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT: ")
    with make_client(args.host, credentials=(args.user, secret)) as client:
        task = client.tasks.retrieve(args.task)
        names = [Path(f.name).stem.removesuffix("_pcd") for f in task.get_meta().frames]
        labels = {l.name: l.id for l in task.get_labels()}
        index = {n: i for i, n in enumerate(names)}
        shapes = task.get_annotations().shapes

        updates = []
        for (frame, sid), cls in RELABEL.items():
            hit = [s for s in shapes if s.id == sid]
            if not hit or names[hit[0].frame] != frame:
                raise SystemExit(f"Không thấy hộp #{sid} ở {frame}. Dừng, không sửa gì.")
            s = hit[0]
            print(f"{frame} #{sid}: đổi lớp -> {cls}")
            updates.append(models.LabeledShapeRequest(
                id=s.id, type=s.type.value, frame=s.frame, label_id=labels[cls], points=list(s.points),
                occluded=s.occluded, outside=s.outside, z_order=s.z_order, rotation=s.rotation,
                group=s.group, source=s.source, attributes=[]))

        created = []
        for frame, cls, x, y, h in NEW:
            if frame not in index:
                raise SystemExit(f"Task không có frame {frame}. Dừng.")
            print(f"{frame}: thêm {cls} tại x={x} y={y}, cao {h} m")
            points = [x, y, GROUND + h / 2, 0.0, 0.0, 0.0, 0.6, 0.6, h] + [0.0] * 7
            created.append(models.LabeledShapeRequest(type="cuboid", frame=index[frame],
                                                      label_id=labels[cls], points=points))
        if args.dry_run:
            print("--dry-run: chưa gửi gì.")
            return
        task.update_annotations(models.PatchedLabeledDataRequest(shapes=updates))
        from cvat_sdk.core.proxies.annotations import AnnotationUpdateAction
        task.update_annotations(models.PatchedLabeledDataRequest(shapes=created),
                                action=AnnotationUpdateAction.CREATE)
        print(f"Xong: đổi lớp {len(updates)} hộp, thêm {len(created)} hộp.")


if __name__ == "__main__":
    main()
