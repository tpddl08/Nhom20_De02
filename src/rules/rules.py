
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
    if (hinh_dang == "Lá ngắn, hẹp, bụi lúa lùn, nhiều dảnh mọc thẳng như bụi cỏ"
        and mau_vet_benh == "Xanh vàng đến vàng cam, lá non có đốm nâu gỉ sắt hoặc vàng đỏ"
        and vi_tri_tren_la == "Phiến lá"
        and thoi_tiet == "Nhiệt độ 25-30 độ C"
        and giai_doan_sinh_truong == "Mạ"):
        benh_nghi_ngo = "Bệnh Lùn lúa cỏ"
        khuyen_nghi_xu_ly = "Gieo sạ tập trung, né rầy, cách ly giữa 2 vụ 20-30 ngày, sạ 80-100 kg/ha, không bón thừa đạm. Nhổ tiêu hủy dảnh bệnh, phun thuốc trừ rầy rồi cày vùi cả ruộng"
        nguon = "SỔ TAY HƯỚNG DẪN PHÒNG TRỪ RẦY NÂU, BỆNH VÀNG LÙN, LÙN XOẮN LÁ HẠI LÚA(2017), trang 8-26. TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 73-74"
    #7
    if (hinh_dang == "Chóp lá xoăn tít, rìa lá rách hình chữ V hoặc gợn sóng,dọc gân lá có bướu"
        and mau_vet_benh == "Xanh đậm"
        and vi_tri_tren_la == "Chóp lá, rìa lá, gân lá"
        and thoi_tiet == "Nhiệt độ 25-30 độ C"
        and giai_doan_sinh_truong == "Mạ"):
        benh_nghi_ngo = "Bệnh Lùn xoắn lá"
        khuyen_nghi_xu_ly = "Gieo sạ đồng loạt né rầy, gieo mạ trong mùng che rầy, dùng giống chống chịu, nhổ tiêu hủy dảnh bệnh, phun thuốc theo nguyên tắc 4 đúng"
        nguon = "SỔ TAY HƯỚNG DẪN PHÒNG TRỪ RẦY NÂU, BỆNH VÀNG LÙN, LÙN XOẮN LÁ HẠI LÚA (2017), trang 8-26. BẢN TIN KHUYẾN NÔNG VIỆT NAM, Số Xuân Kỷ Hợi 2019, trang 29. TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 73-74"
    #8
    if (hinh_dang == "Cây thấp lùn, lá cứng, mép lá nhăn ngang, xoăn, rách hình chữ V, gân lá mặt sau bị sưng"
        and mau_vet_benh == "Xanh đậm hơn bình thường, mép lá trắng"
        and vi_tri_tren_la == "Mép lá, đầu lá, gân lá mặt sau"
        and thoi_tiet == "Nóng ẩm, mưa nhiều xen kẽ nắng ấm"
        and giai_doan_sinh_truong == "Mọi giai đoạn, chủ yếu lúa non"):
        benh_nghi_ngo = "Bệnh Lùn sọc đen phương Nam"
        khuyen_nghi_xu_ly = "Cày vùi gốc rạ, diệt lúa chét, dọn cỏ bờ, gieo mạ che nilon, né rầy,nhổ vùi cây bệnh, phun thuốc nội hấp trừ rầy lưng trắng ở ruộng bệnh và ruộng xung quanh"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 74-76. BẢN TIN KHUYẾN NÔNG VIỆT NAM, Số Xuân Kỷ Hợi 2019, trang 30"
    #9
    if (hinh_dang == "Lá bệnh cứng giòn, cây cao vọt, cong queo"
        and mau_vet_benh == "Xanh nhạt,sau chuyển vàng gạch cua"
        and vi_tri_tren_la == "Toàn bộ phiến lá"
        and thoi_tiet =="Nhiệt độ 24-32 độ C, độ ẩm cao, ánh sáng yếu, thời tiết ấm"
        and giai_doan_sinh_truong == "Mọi giai đoạn"):
        benh_nghi_ngo = "Bệnh Lúa von"
        khuyen_nghi_xu_ly = "Xử lý hạt giống bằng nước nóng 54 độ C, chọn lô giống sạch, tránh đứt chồi, giập nát mạ, nhổ cây bệnh khi làm cỏ sục bùn, bón phân hợp lý"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 57-59"
    #10
    if (hinh_dang == "Đầu lá xoắn, khô"
        and mau_vet_benh == "Chóp lá trắng xám"
        and vi_tri_tren_la == "Mút đầu lá, chóp lá, lá đòng"
        and thoi_tiet == "Nhiệt độ thích hợp 28 độ C, độ ẩm 70-90%, mưa ẩm"
        and giai_doan_sinh_truong == "Đứng cái đến đòng trỗ"):
        benh_nghi_ngo = "Bệnh Tuyến trùng khô đầu lá lúa"
        khuyen_nghi_xu_ly = "Không dùng giống từ ruộng nhiễm, xử lý hạt bằng nước nóng 52-57 độ C trong 15 phút. Phơi nắng hoặc sấy 30-35 độ C, đốt tàn dư cây bệnh, dùng giống chống chịu"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 79-81"
    #11
    if (hinh_dang == "Đốm to, không định hình, dài 0,5-1,5 cm, có thể liên kết bao quanh bẹ"
        and mau_vet_benh == "Viền ngoài nâu, bên trong nâu xám"
        and vi_tri_tren_la == "Bẹ lá đòng"
        and thoi_tiet == "Mưa nhiều, độ ẩm cao, nhiệt độ 25-30 độ C"
        and giai_doan_sinh_truong == "Đẻ nhánh đến đòng trỗ, nặng cuối sinh trưởng"):
        benh_nghi_ngo = "Bệnh Thối bẹ"
        khuyen_nghi_xu_ly = "Vệ sinh đồng ruộng,bón phân và tưới nước hợp lý, cải tạo ruộng trũng, phòng sâu đục thân"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 60-61"
    #12



    return benh_nghi_ngo, khuyen_nghi_xu_ly, nguon
