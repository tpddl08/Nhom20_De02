import sys
from pathlib import Path

import streamlit as sl

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src" / "rules"))

from rules import tap_luat


THUOC_TINH = [
    ("hinh_dang", "Hình dạng"),
    ("mau_vet_benh", "Màu vết bệnh"),
    ("vi_tri_tren_la", "Vị trí trên lá"),
    ("thoi_tiet", "Thời tiết"),
    ("giai_doan_sinh_truong", "Giai đoạn sinh trưởng"),
]


def gia_tri_luat(gia_tri):
    if isinstance(gia_tri, list):
        return gia_tri
    return [gia_tri]


def thu_thap_gia_tri():
    """Lấy tất cả giá trị đã khai báo trong tập luật."""
    gia_tri = {}

    for key, label in THUOC_TINH:
        tap_gia_tri = set()

        for luat in tap_luat:
            if key in luat:
                tap_gia_tri.update(gia_tri_luat(luat[key]))

        gia_tri[key] = sorted(
            tap_gia_tri,
            key=lambda item: str(item).lower(),
        )

    return gia_tri


def xac_dinh_benh(trieu_chung):
    """Suy diễn lùi theo mức khớp thuộc tính."""
    ket_qua = []

    for luat in tap_luat:
        diem = 0
        diem_ky_thuat = 0
        cac_thuoc_tinh_khop = []

        for key, _ in THUOC_TINH:
            gia_tri_nguoi_chon = trieuchung.get(key)
            if not gia_tri_nguoi_chon:
                continue

            gia_tri_ky_thuat = gia_tri_luat(luat.get(key, []))
            diem_ky_thuat += 1

            if gia_tri_nguoi_chon in gia_tri_ky_thuat:
                diem += 1
                cac_thuoc_tinh_khop.append(key)

        if diem_ky_thuat:
            ti_le_khop = diem / diem_ky_thuat
        else:
            ti_le_khop = 0

        ket_qua.append(
            {
                "benh": luat["benh_nghi_ngo"],
                "diem": diem,
                "tong_thuoc_tinh": diem_ky_thuat,
                "ti_le": ti_le_khop,
                "cac_thuoc_tinh_khop": cac_thuoc_tinh_khop,
                "khuyen_nghi": luat.get("khuyen_nghi_xu_ly", ""),
                "nguon": luat.get("nguon", ""),
            }
        )

    return sorted(
        ket_qua,
        key=lambda item: (item["ti_le"], item["diem"]),
        reverse=True,
    )


def main():
    sl.subheader("Hỏi–đáp triệu chứng theo suy diễn lùi")

    sl.caption(
        "Chọn những triệu chứng quan sát được trên ruộng lúa. "
        "Hệ thống chỉ đối chiếu với tập luật hiện có."
    )

    trieuchung = {}
    danh_sach_gia_tri = thu_thap_gia_tri()

    for key, label in THUOC_TINH:
        trieuchung[key] = sl.selectbox(
            label,
            options=["Không xác định"] + danh_sach_gia_tri[key],
            key=f"trieu_chung_{key}",
        )

        if trieuchung[key] == "Không xác định":
            trieuchung[key] = None

    if sl.button("Dự đoán bệnh", type="primary"):
        neu_co_trieu_chung = any(trieuchung.values())

        if not neu_co_trieu_chung:
            sl.warning("Vui lòng chọn ít nhất một triệu chứng.")
            return

        ket_qua = xac_dinh_benh(trieuchung)
        ket_qua_khop = [
            item for item in ket_qua
            if item["diem"] > 0
        ]

        if not ket_qua_khop:
            sl.warning(
                "Không tìm thấy bệnh phù hợp trong tập luật hiện có."
            )
            return

        sl.subheader("Kết quả suy diễn")
        so_thuoc_tinh = sum(
            value is not None for value in trieuchung.values()
        )

        for i, item in enumerate(ket_qua_khop[:3], start=1):
            sl.markdown(
                f"### {i}. {item['benh']} "
                f"— {item['diem']}/{so_thuoc_tinh} triệu chứng khớp"
            )
            sl.progress(
                min(max(item["ti_le"], 0.0), 1.0),
                text=f"Mức khớp: {item['ti_le'] * 100:.2f}%"
            )

            sl.write(
                "**Thuộc tính khớp:** "
                + ", ".join(item["cac_thuoc_tinh_khop"])
            )

            sl.write(
                "**Khuyến nghị từ tập luật:** "
                + item["khuyen_nghi"]
            )

            sl.caption(
                "**Nguồn trong tập luật:** "
                + item["nguon"]
            )

        sl.info(
            "Kết quả chỉ mang tính tham khảo. "
            "Cần kết hợp quan sát thực địa và tư vấn cán bộ khuyến nông."
        )


if __name__ == "__main__":
    main()