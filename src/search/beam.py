from astar import distance_matrix


def beam_search(drone, beam_width=5, quay_ve=True):
    xuat_phat = tuple(drone.rootstate["position"])
    pin_ban_dau = drone.rootstate["battery"]
    thuoc_ban_dau = drone.rootstate["medicine"]
    da_xu_ly_ban_dau = set(drone.rootstate["completed"])

    # Các ô bệnh cần xử lý
    cac_o_benh = sorted(drone.targets - da_xu_ly_ban_dau)
    cac_diem = [xuat_phat] + cac_o_benh
    ma_tran = distance_matrix(drone.map, cac_diem)

    # Mỗi phần tử trong beam là một đường đi đang xét
    beam = [{
        "vi_tri": 0,                       # chỉ số điểm đang đứng (0 = xuất phát)
        "pin": pin_ban_dau,
        "thuoc": thuoc_ban_dau,
        "da_xu_ly": set(da_xu_ly_ban_dau),
        "thu_tu": [xuat_phat],
        "tong_duong": 0
    }]

    def tra_ket_qua(thanh_cong, thong_bao, duong):
        return {
            "success": thanh_cong,
            "message": thong_bao,
            "order": duong["thu_tu"],
            "distance": duong["tong_duong"],
            "position": duong["thu_tu"][-1],
            "battery": duong["pin"],
            "medicine": duong["thuoc"],
            "completed": duong["da_xu_ly"]
        }

    # Mỗi vòng lặp xử lý thêm đúng 1 ô bệnh
    for _ in range(len(cac_o_benh)):
        danh_sach_moi = []

        for duong in beam:
            if duong["thuoc"] <= 0:
                continue

            for i in range(1, len(cac_diem)):
                if cac_diem[i] in duong["da_xu_ly"]:
                    continue

                khoang_cach = ma_tran[duong["vi_tri"]][i]

                # Không đi được hoặc không đủ pin thì bỏ qua
                if khoang_cach == float("inf") or duong["pin"] < khoang_cach:
                    continue

                danh_sach_moi.append({
                    "vi_tri": i,
                    "pin": duong["pin"] - khoang_cach,
                    "thuoc": duong["thuoc"] - 1,
                    "da_xu_ly": duong["da_xu_ly"] | {cac_diem[i]},
                    "thu_tu": duong["thu_tu"] + [cac_diem[i]],
                    "tong_duong": duong["tong_duong"] + khoang_cach
                })

        # Hết đường đi tiếp: trả đường tốt nhất đang có
        if len(danh_sach_moi) == 0:
            tot_nhat = min(beam, key=lambda x: x["tong_duong"])
            return tra_ket_qua(False, "Không đủ pin hoặc thuốc để xử lý hết ô bệnh.", tot_nhat)

        # Giữ lại beam_width đường ngắn nhất
        danh_sach_moi.sort(key=lambda x: x["tong_duong"])
        beam = danh_sach_moi[:beam_width]

    # Đã xử lý hết ô bệnh: quay về xuất phát (nếu cần)
    ket_qua_tot_nhat = None
    for duong in beam:
        if quay_ve and duong["vi_tri"] != 0:
            khoang_cach_ve = ma_tran[duong["vi_tri"]][0]

            if khoang_cach_ve == float("inf") or duong["pin"] < khoang_cach_ve:
                continue

            duong["pin"] -= khoang_cach_ve
            duong["tong_duong"] += khoang_cach_ve
            duong["thu_tu"] = duong["thu_tu"] + [xuat_phat]

        if ket_qua_tot_nhat is None or duong["tong_duong"] < ket_qua_tot_nhat["tong_duong"]:
            ket_qua_tot_nhat = duong

    if ket_qua_tot_nhat is None:
        tot_nhat = min(beam, key=lambda x: x["tong_duong"])
        return tra_ket_qua(False, "Không đủ pin quay về.", tot_nhat)

    return tra_ket_qua(True, "Hoàn thành.", ket_qua_tot_nhat)