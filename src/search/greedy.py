from astar import distance_matrix, stationlist, simu


def greedy_search(drone, quay_ve=True):
    xuat_phat = tuple(drone.rootstate["position"])
    pin = drone.rootstate["battery"]
    thuoc = drone.rootstate["medicine"]

    da_xu_ly = set(drone.rootstate["completed"])

    cac_o_benh = sorted(drone.targets - da_xu_ly)
    cac_diem = [xuat_phat] + cac_o_benh + stationlist(drone.map)
    ma_tran = distance_matrix(drone.map, cac_diem)

    hien_tai = 0
    chua_tham = list(range(1, len(cac_o_benh) + 1))
    thu_tu_idx = []
    while chua_tham:
        gan_nhat = min(chua_tham, key=lambda i: ma_tran[hien_tai][i])
        thu_tu_idx.append(gan_nhat)
        chua_tham.remove(gan_nhat)
        hien_tai = gan_nhat

    tram = list(range(len(cac_o_benh) + 1, len(cac_diem)))
    return simu(thu_tu_idx, cac_diem, ma_tran, tram, drone.maxbattery, drone.maxmedicine, pin, thuoc, quay_ve)
