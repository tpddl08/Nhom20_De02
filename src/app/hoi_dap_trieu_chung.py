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

CNN_SANG_LUAT = {
    "Leaf_Blast": "Bệnh Đạo ôn",
    "Sheath_Blight": "Bệnh Khô vằn",
    "Brown_Spot": "Bệnh Đốm nâu",
    "Bacterial_Leaf_Blight": "Bệnh Bạc lá lúa",
}
LA_KHOE = "Healthy_Rice_Leaf"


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
    """Suy diễn theo mức khớp thuộc tính."""
    ket_qua = []

    for luat in tap_luat:
        diem = 0
        diem_ky_thuat = 0
        cac_thuoc_tinh_khop = []

        for key, _ in THUOC_TINH:
            gia_tri_nguoi_chon = trieu_chung.get(key)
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

NGUONG_KET_LUAN = 2


def tim_luat(benh):
    benh = CNN_SANG_LUAT.get(benh, benh).strip().lower()
    return next(
        (l for l in tap_luat if l["benh_nghi_ngo"].strip().lower() == benh),
        None,
    )


def kiem_tra_benh(luat, trieu_chung):
    dem, tong, khop = 0, 0, []
    for key, _ in THUOC_TINH:
        gia_tri = trieu_chung.get(key)
        if not gia_tri:
            continue
        tong += 1
        if gia_tri in gia_tri_luat(luat.get(key, [])):
            dem += 1
            khop.append(key)
    return dem, tong, khop

def main(danh_sach_benh=None):
    sl.subheader("Hỏi - đáp triệu chứng")

    if not danh_sach_benh:
        sl.info("Hãy tải ảnh và bấm Nhận diện trước.")
        return

    can_xet = []
    for benh in danh_sach_benh:
        if benh == LA_KHOE:
            continue
        luat = tim_luat(benh)
        if luat is None:
            sl.warning(f"Bệnh '{CNN_SANG_LUAT.get(benh,benh)}' do CNN nhận diện không có trong tập luật.")
        else:
            can_xet.append((CNN_SANG_LUAT.get(benh, benh), luat))

    if not can_xet:
        if LA_KHOE in danh_sach_benh:
            sl.success("CNN nhận diện đây là lá lúa khỏe, không có bệnh cần hỏi đáp.")
        return

    sl.caption("Chọn các triệu chứng quan sát được. Hệ thống sẽ kiểm tra từng bệnh trong top 3 của CNN.")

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

    if sl.button("Kiểm tra bệnh", type="primary"):
        if not any(trieuchung.values()):
            sl.warning("Vui lòng chọn ít nhất một triệu chứng.")
            return

        sl.subheader("Kết quả kiểm tra")
        for benh, luat in can_xet:
            dem, tong, khop = kiem_tra_benh(luat, trieuchung)

            with sl.expander(f"{benh} — khớp {dem}/{tong} triệu chứng", expanded=True):
                if dem > NGUONG_KET_LUAN:
                    sl.success("Xác nhận: đủ bằng chứng ủng hộ bệnh này.")
                else:
                    sl.warning("Chưa đủ bằng chứng cho bệnh này.")

                sl.write("**Thuộc tính khớp:** " + (", ".join(khop) or "không có"))

                for key, label in THUOC_TINH:
                    sl.write(f"**{label}:** " + ", ".join(map(str, gia_tri_luat(luat.get(key, [])))))
                sl.write("**Khuyến nghị xử lý:** " + luat.get("khuyen_nghi_xu_ly", ""))
                sl.caption("**Nguồn:** " + luat.get("nguon", ""))

        sl.info("Kết quả chỉ mang tính tham khảo. Cần kết hợp quan sát thực địa và tư vấn cán bộ khuyến nông.")
