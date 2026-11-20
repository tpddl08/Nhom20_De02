def forward_chaining(su_kien, tap_luat):
    # Sao chép để không thay đổi dữ liệu đầu vào
    cac_su_kien = set(su_kien)

    ket_luan_moi = set()
    luat_da_dung = []

    co_thay_doi = True

    while co_thay_doi:
        co_thay_doi = False

        for luat in tap_luat:
            # Kiểm tra đã có đủ điều kiện của luật chưa
            du_dieu_kien = all(
                dieu_kien in cac_su_kien
                for dieu_kien in luat["dieu_kien"]
            )

            ket_luan = luat["ket_luan"]

            # Chỉ bổ sung khi kết luận chưa có
            if du_dieu_kien and ket_luan not in cac_su_kien:
                cac_su_kien.add(ket_luan)
                ket_luan_moi.add(ket_luan)
                luat_da_dung.append(luat["ten"])

                co_thay_doi = True

    return {
        "su_kien": cac_su_kien,
        "ket_luan_moi": ket_luan_moi,
        "luat_da_dung": luat_da_dung
    }