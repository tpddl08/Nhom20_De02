from astar import distance_matrix, stationlist, simu


def beam_search(drone, beam_width=5, quay_ve=True):
    xuat_phat = tuple(drone.rootstate["position"])
    pin_ban_dau = drone.rootstate["battery"]
    thuoc_ban_dau = drone.rootstate["medicine"]
    da_xu_ly_ban_dau = set(drone.rootstate["completed"])

    # Các ô bệnh cần xử lý
    cac_o_benh = sorted(drone.targets - da_xu_ly_ban_dau)
    cac_diem = [xuat_phat] + cac_o_benh +stationlist(drone.map) 
    ma_tran = distance_matrix(drone.map, cac_diem)

    n = len(cac_o_benh)
    tram = list(range(n + 1, len(cac_diem)))

    def chay(chuoi, ve):
        return simu(chuoi, cac_diem, ma_tran, tram, drone.maxbattery,
                        drone.maxmedicine, pin_ban_dau, thuoc_ban_dau, ve)

    beam = [[]]   # mỗi nhánh là danh sách chỉ số ô bệnh theo thứ tự ghé
    for _ in range(n):
        ung_vien = []
        for chuoi in beam:
            for i in range(1, n + 1):
                if i in chuoi:
                    continue
                kq = chay(chuoi + [i], False)
                if kq["success"]:
                    ung_vien.append((kq["distance"], chuoi + [i]))

        if not ung_vien:
            return kq

        ung_vien.sort(key=lambda x: x[0])
        beam = [c for _, c in ung_vien[:beam_width]]

    tot_nhat = None
    for chuoi in beam:
        kq = chay(chuoi, quay_ve)
        if kq["success"] and (tot_nhat is None or kq["distance"] < tot_nhat["distance"]):
            tot_nhat = kq
    return tot_nhat if tot_nhat is not None else kq
