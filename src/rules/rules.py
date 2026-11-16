
def luat(hinh_dang, mau_vet_benh, vi_tri_tren_la,thoi_tiet, giai_doan_sinh_truong):
    #1
    if ( hinh_dang == "Hình thoi" and mau_vet_benh == "Nâu nhạt"
        and vi_tri_tren_la == "Phiến lá" and thoi_tiet == "Độ ẩm cao"
        and giai_doan_sinh_truong == "Đẻ nhánh đến trổ"):
        benh_nghi_ngo = "Bệnh Đạo ôn"
        khuyen_nghi_xu_ly = "Vệ sinh đồng ruộng,bón phân NPK cân đối, dùng giống kháng"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 50-54"
    #2
    if (hinh_dang == "Vằn da hổ" and mau_vet_benh == "Lục tối, xám nhạt"
        and vi_tri_tren_la == "Phiến lá" and thoi_tiet == "Nhiệt độ cao, độ ẩm cao"
        and giai_doan_sinh_truong == "Đòng trỗ đến chín sáp"):
        benh_nghi_ngo = "Bệnh Khô vằn"
        khuyen_nghi_xu_ly= "Vệ sinh đồng ruộng, điều tiết nước, bón phân cân đối"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 54-56"
    #3
    if (hinh_dang == "Hình tròn, sọc ngắn" and mau_vet_benh == "Nâu"
        and vi_tri_tren_la == "Phiến lá" and thoi_tiet == "Nhiệt độ 20-27 độ C"
        and giai_doan_sinh_truong == "Mạ đến lúa chín"):
        benh_nghi_ngo = "Bệnh Đốm nâu"
        khuyen_nghi_xu_ly = "Dùng giống sạch bệnh, bón phân cân đối, điều tiết nước"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 59-60"
    #4
    if (hinh_dang == "Đường gợn sóng" and mau_vet_benh == "Vàng, nâu bạc"
        and vi_tri_tren_la == "Mép lá, mút lá" and thoi_tiet == "Nhiệt độ 26-30 độ C, ẩm độ từ 90%"
        and giai_doan_sinh_truong == "Làm đòng đến chín sữa"):
        benh_nghi_ngo = "Bệnh Bạc lá lúa"
        khuyen_nghi_xu_ly = "Dùng giống kháng, bón phân cân đối, điều tiết nước"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 63-68"
    #5
    if (hinh_dang == "Sọc nhỏ, chạy dọc gân lá" and mau_vet_benh == "Nâu, quầng vàng"
        and vi_tri_tren_la == "Giữa các gân lá" and thoi_tiet == "Nhiệt độ khoảng 30 độ C,ẩm độ 80%"
        and giai_doan_sinh_truong == "Làm đòng đến trỗ"):
        benh_nghi_ngo = "Bệnh Đốm sọc vi khuẩn lá lúa"
        khuyen_nghi_xu_ly = "Dùng giống kháng, xử lý hạt giống, vệ sinh đồng ruộng"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 68-69"
    #6



    return benh_nghi_ngo, khuyen_nghi_xu_ly, nguon




