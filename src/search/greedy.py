from astar import distance_matrix


def greedy_search(drone, quay_ve=True):
    xuat_phat = tuple(drone.rootstate["position"])
    vi_tri = xuat_phat
    pin = drone.rootstate["battery"]
    thuoc = drone.rootstate["medicine"]

    da_xu_ly = set(drone.rootstate["completed"])

    cac_o_benh = sorted(drone.targets - da_xu_ly)
    cac_diem = [xuat_phat] + cac_o_benh
    ma_tran = distance_matrix(drone.map, cac_diem)

    hien_tai = 0
    chua_tham = list(range(1, len(cac_diem)))
    thu_tu = [xuat_phat]
    tong_quang_duong = 0

    # Đóng gói kết quả tại thời điểm kết thúc
    def tra_ket_qua(thanh_cong, thong_bao):
        return {
            "success": thanh_cong,
            "message": thong_bao,
            "order": thu_tu,
            "distance": tong_quang_duong,
            "position": vi_tri,
            "battery": pin,
            "medicine": thuoc,
            "completed": da_xu_ly.copy()
        }

    while chua_tham:
        # Chọn ô bệnh gần nhất chưa xử lý
        gan_nhat = min(
            chua_tham,
            key=lambda i: ma_tran[hien_tai][i]
        )

        khoang_cach = ma_tran[hien_tai][gan_nhat]

        if khoang_cach == float("inf"):
            return tra_ket_qua(False, "Có ô bệnh không thể đi đến.")

        if thuoc <= 0:
            return tra_ket_qua(False, "Không đủ thuốc xử lý ô tiếp theo.")

        if pin < khoang_cach:
            return tra_ket_qua(False, "Không đủ pin đến ô bệnh tiếp theo.")

        # Di chuyển đến ô đã chọn
        pin -= khoang_cach
        tong_quang_duong += khoang_cach
        hien_tai = gan_nhat
        vi_tri = cac_diem[gan_nhat]
        thu_tu.append(vi_tri)

        # Xử lý ô bệnh
        thuoc -= 1
        da_xu_ly.add(vi_tri)
        chua_tham.remove(gan_nhat)

    # Quay về điểm xuất phát
    if quay_ve and vi_tri != xuat_phat:
        khoang_cach_ve = ma_tran[hien_tai][0]

        if khoang_cach_ve == float("inf"):
            return tra_ket_qua(False, "Không có đường quay về.")

        if pin < khoang_cach_ve:
            return tra_ket_qua(False, "Không đủ pin quay về.")

        pin -= khoang_cach_ve
        tong_quang_duong += khoang_cach_ve
        vi_tri = xuat_phat
        thu_tu.append(vi_tri)

    return tra_ket_qua(True, "Hoàn thành.")