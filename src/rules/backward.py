from rules import tap_luat
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
with open(ROOT/"data"/"sample"/"la.json", encoding="utf-8") as f:
    mau = json.load(f)

cac_thuoc_tinh = [
    "hinh_dang",
    "mau_vet_benh",
    "vi_tri_tren_la",
    "thoi_tiet",
    "giai_doan_sinh_truong",
    "khuyen_nghi_xu_ly",
    "nguon"
]

def backward_chaining(muc_tieu, su_kien, tap_luat, cache=None, dang_xet=None):
    if cache is None:
        cache = {}
    if dang_xet is None:
        dang_xet = set()

    if muc_tieu in cache:
        return cache[muc_tieu]

    if muc_tieu in dang_xet:
        return False

    dang_xet.add(muc_tieu)
    dem=0
    ket_qua = False
    for luat in tap_luat:
        if luat["benh_nghi_ngo"].lower() != muc_tieu:
            continue

        for thuoc_tinh in cac_thuoc_tinh:
            if thuoc_tinh == "khuyen_nghi_xu_ly":
                continue
            gia_tri_luat = luat[thuoc_tinh]

            hoi = mau.get(thuoc_tinh, "").lower()
            print(f"Nhập {thuoc_tinh} của cây lúa: {hoi}")

            if hoi.lower() in ["không xác định",""]:
                continue

            if isinstance(gia_tri_luat, list):
                if hoi in gia_tri_luat:
                    dem += 1
            elif hoi == gia_tri_luat:
                dem += 1

    if(dem>2):
        ket_qua = True

    dang_xet.discard(muc_tieu)
    cache[muc_tieu] = ket_qua

    return ket_qua, dem


print("\n","SUY DIỄN LÙI")
su_kien = set()
muc_tieu = mau["benh"].lower()
print(f"Bệnh cần hỏi: {muc_tieu}")
ket_qua,dem = backward_chaining(muc_tieu, su_kien, tap_luat)

if(ket_qua):
    print (f"Cây có nguy cơ mắc {muc_tieu}, có {dem}/5 khả năng")
else:
    print (f"Cây có khả năng mắc {muc_tieu} thấp, có {dem}/5 khả năng")

for benh in tap_luat:
    if benh["benh_nghi_ngo"].lower()==muc_tieu:
        for thuoc_tinh in cac_thuoc_tinh:
            if thuoc_tinh=="khuyen_nghi_xu_ly":
                print(f"Khuyến nghị xử lý {muc_tieu}: {benh[thuoc_tinh]}")
            else:
                print(f"{muc_tieu} có {benh[thuoc_tinh]}")
        break

