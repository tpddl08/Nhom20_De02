def backward_chaining(muc_tieu, su_kien, tap_luat, cache=None, dang_xet=None):
    if cache is None:
        cache = {}
    if dang_xet is None:
        dang_xet = set()

    if muc_tieu in cache:
        return cache[muc_tieu]

    if muc_tieu in su_kien:
        print("Đã có sự kiện:", muc_tieu)
        cache[muc_tieu] = True
        return True

    if muc_tieu in dang_xet:
        return False

    dang_xet.add(muc_tieu)
    print("Đang tìm mục tiêu:", muc_tieu)

    ket_qua = False
    for luat in tap_luat:
        if luat["ket_luan"] != muc_tieu:
            continue

        print("Áp dụng:", luat["ten"])
        if all(backward_chaining(dk, su_kien, tap_luat, cache, dang_xet)
               for dk in luat["dieu_kien"]):
            print("Kết luận:", muc_tieu)
            ket_qua = True
            break

    dang_xet.discard(muc_tieu)
    cache[muc_tieu] = ket_qua
    return ket_qua


if __name__ == "__main__":
    su_kien = {"la_co_diem_nau", "do_am_cao", "giai_doan_de_nhanh"}

    tap_luat = [
        {"ten": "Luật 1",
         "dieu_kien": ["la_co_diem_nau", "do_am_cao"],
         "ket_luan": "nghi_benh_dao_on"},
        {"ten": "Luật 2",
         "dieu_kien": ["nghi_benh_dao_on", "giai_doan_de_nhanh"],
         "ket_luan": "nguy_co_benh_dao_on"},
    ]

    muc_tieu = "nguy_co_benh_dao_on"
    print("===== SUY DIỄN LÙI =====")
    ket_qua = backward_chaining(muc_tieu, su_kien, tap_luat)
    print("\n===== KẾT QUẢ =====")
    print("Có cơ sở chứng minh mục tiêu." if ket_qua
          else "Không đủ cơ sở chứng minh mục tiêu.")