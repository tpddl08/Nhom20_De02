from rules import tap_luat
def forward_chaining(su_kien, tap_luat):
    # Sao chép để không thay đổi dữ liệu đầu vào
    cac_su_kien = set(su_kien)
    diemlist={}

    co_thay_doi = True

    while co_thay_doi:
        co_thay_doi = False

        for luat in tap_luat:
            diem=0
            for thuoc_tinh, gia_tri in cac_su_kien:
                if thuoc_tinh not in luat:
                    continue

                if isinstance(luat[thuoc_tinh], list):
                    if gia_tri in luat[thuoc_tinh]:
                        diem+=1
                else:
                    if gia_tri == luat[thuoc_tinh]:
                        diem+=1

            if diem > diemlist.get(luat["benh_nghi_ngo"], 0):
                diemlist[luat["benh_nghi_ngo"]] = diem

    top3=sorted(
        diemlist.items(),
        key=lambda item:item[1],
        reverse=True
    )[:3]
    return top3

cac_thuoc_tinh = [
    "hinh_dang",
    "mau_vet_benh",
    "vi_tri_tren_la",
    "thoi_tiet",
    "giai_doan_sinh_truong"
]

print("SUY DIỄN TIẾN")
su_kien = set()
for thuoc_tinh in cac_thuoc_tinh:
    gia_tri = input(f"Nhập {thuoc_tinh}: ").lower()
    su_kien.add((thuoc_tinh, gia_tri if gia_tri else None))

kq = forward_chaining(su_kien, tap_luat)

print("Ba bệnh có khả năng mắc cao nhất: ", kq)

