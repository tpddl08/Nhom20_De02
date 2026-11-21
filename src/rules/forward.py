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

if __name__ == "__main__":
    su_kien = {
        ("hinh_dang", "hình tròn"),
        ("mau_vet_benh", "nâu"),
        ("vi_tri_tren_la", "phiến lá"),
        ("thoi_tiet", "độ ẩm cao"),
        ("giai_doan_sinh_truong", None)
    }

    kq = forward_chaining(su_kien, tap_luat)

    print("Kết luận:", kq)

