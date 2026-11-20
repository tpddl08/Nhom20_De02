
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
    if (hinh_dang == "Khối bào tử hơi tròn, lớn dần tới khoảng 1 cm, bao phủ cả hạt lúa"
        and mau_vet_benh == "Vàng, sau chuyển da cam, lớp ngoài xanh đậm"
        and vi_tri_tren_la == "Hạt lúa (giữa 2 vỏ trấu)"
        and thoi_tiet == "Ẩm độ không khí cao, ruộng bón nhiều phân"
        and giai_doan_sinh_truong == "Đòng già đến trỗ"):
        benh_nghi_ngo = "Bệnh Hoa cúc"
        khuyen_nghi_xu_ly = "Tài liệu không nêu biện pháp riêng; ruộng bón nhiều phân, ẩm độ cao dễ nhiễm nên cần bón phân hợp lý, tránh bón thừa"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 61-62"
    #13
    if (hinh_dang == "Bột bào tử đen trào ra dọc mép 2 vỏ trấu, vỏ trấu hở, nhô khối bào tử hình cựa gà"
        and mau_vet_benh == "Đen"
        and vi_tri_tren_la == "Hạt lúa"
        and thoi_tiet == "Bón nhiều đạm, mưa phùn, ẩm độ cao, nhiệt độ 25-30 độ C"
        and giai_doan_sinh_truong == "Trỗ bông (dễ thấy khi lúa chín)"):
        benh_nghi_ngo = "Bệnh Than đen"
        khuyen_nghi_xu_ly = "Tài liệu không nêu biện pháp riêng; bệnh nặng khi bón nhiều đạm, ẩm độ cao lúc trỗ nên cần bón phân cân đối, không bón thừa đạm"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 62-63"
    #14
    if (hinh_dang == "Hạt lép lửng, thối, có đường nâu cắt ngang vỏ hạt; bông đứng thẳng"
        and mau_vet_benh == "Vàng nhạt đến nâu, nâu đỏ nhạt"
        and vi_tri_tren_la == "Vỏ trấu, hạt lúa"
        and thoi_tiet == "Nhiệt độ 25-32 độ C, ẩm độ cao, nóng ẩm nhiều"
        and giai_doan_sinh_truong == "Sau trỗ khoảng 5 ngày, rõ ở chín sữa"):
        benh_nghi_ngo = "Bệnh Thối đen lép hạt"
        khuyen_nghi_xu_ly = "Sấy hạt giống 65 độ C trong 6 ngày, chọn hạt từ ruộng không bệnh, dùng giống chống chịu, điều chỉnh thời vụ tránh trỗ lúc nóng ẩm, bón NPK cân đối, không bón đạm muộn trước và sau trỗ 5-10 ngày"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 69-72"
    #15
    if (hinh_dang == "Lá biến vàng, cây yếu ớt, tàn lụi"
        and mau_vet_benh == "Vàng đến vàng da cam (vàng đỏ, lá đỏ)"
        and vi_tri_tren_la == "Phiến lá"
        and thoi_tiet == "Có rầy xanh đuôi đen truyền bệnh"
        and giai_doan_sinh_truong == "Không nêu trong tài liệu"):
        benh_nghi_ngo = "Bệnh Vàng lá Tungro"
        khuyen_nghi_xu_ly = "Chọn giống chống bệnh, dự báo và diệt rầy xanh đuôi đen, gieo xạ đồng loạt né rầy, diệt cỏ dại và nơi rầy trú ngụ; cây đã bệnh thì làm cỏ sục bùn, bón thêm kali, ít đạm"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 72-73 và 75-76"
    #16
    if (hinh_dang == "Biến vàng ở lá già và lá trưởng thành, ít thể hiện triệu chứng toàn cây"
        and mau_vet_benh == "Vàng, vàng da cam"
        and vi_tri_tren_la == "Lá già, lá trưởng thành"
        and thoi_tiet == "Không nêu trong tài liệu"
        and giai_doan_sinh_truong == "Không nêu trong tài liệu"):
        benh_nghi_ngo = "Bệnh Vàng lá di động"
        khuyen_nghi_xu_ly = "Chọn giống chống bệnh, dự báo và diệt côn trùng môi giới, diệt cỏ dại sớm trước mùa bệnh; cây đã bệnh thì làm cỏ sục bùn, bón thêm kali, ít đạm"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 74 và 75-76"
    #17
    if (hinh_dang == "Vết úng nước ở gốc thân, sau thối mềm, cây yếu, dễ đổ ngã, ít dảnh"
        and mau_vet_benh == "Vết úng nước"
        and vi_tri_tren_la == "Gốc thân, rễ"
        and thoi_tiet == "Ruộng ngập, thoát nước kém, nhiệt độ cao, đất yếm khí"
        and giai_doan_sinh_truong == "Cây có thể chết trước khi vào chắc"):
        benh_nghi_ngo = "Bệnh Thối gốc"
        khuyen_nghi_xu_ly = "Tránh ruộng ngập, thoát nước kém; thực khuẩn thể (phage) nồng độ 10^7-10^8 pfu/ml cho hiệu quả giảm bệnh trong nhà lưới (chưa kiểm chứng ngoài đồng)"
        nguon = "Jefferson et al. (2026), Cogent Food & Agriculture, 12:1, 2610015, trang 3. Trần Hưng Minh và ctv (2016), Tạp chí Khoa học Trường Đại học Cần Thơ, Số chuyên đề Nông nghiệp (3), trang 185-192"
    #18
    if (hinh_dang == "Rễ thối đen, cây cằn cọc, đẻ ít, lụi chết từng chòm"
        and mau_vet_benh == "Chót lá vàng dần, nâu đỏ, khô đỏ, rễ đen"
        and vi_tri_tren_la == "Rễ, chót lá, lá già, lá gốc"
        and thoi_tiet == "Đất chua, trũng, ngập úng, đất thiếu oxy, mùa hè oi nóng"
        and giai_doan_sinh_truong == "2-3 tuần sau cấy"):
        benh_nghi_ngo = "Bệnh Nghẹt rễ"
        khuyen_nghi_xu_ly = "Tháo cạn nước, phơi ruộng, làm cỏ sục bùn nhiều lần, bón vôi cải tạo đất chua, chỉ bón phân chuồng hoai mục, bón urê kết hợp lân và kali"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 81-82"
    #19
    if (hinh_dang == "Rễ thối, đẻ nhánh ít, giảm chồi gốc, trổ chậm tới 14 ngày"
        and mau_vet_benh == "Rễ vàng nâu, cây vàng"
        and vi_tri_tren_la == "Rễ"
        and thoi_tiet == "Đất ẩm, lan qua nước tưới, không tồn tại lâu trong đất ngập úng"
        and giai_doan_sinh_truong == "Sớm, mật độ cao nhất từ giữa đẻ nhánh đến trỗ"):
        benh_nghi_ngo = "Bệnh Tuyến trùng hại rễ lúa"
        khuyen_nghi_xu_ly = "Luân canh cây không phải ký chủ (đậu tương, khoai lang, hành tỏi...), dùng giống chống tuyến trùng, tránh ứ đọng nước, giữ ruộng thoáng; thuốc hóa học chỉ dùng ở ruộng mạ, trước cấy hoặc thấm hạt trước gieo"
        nguon = "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 76-79"
    #20
    if (hinh_dang == "Vết nâu kéo dài dọc bẹ lá, bông trỗ không thoát một phần, hạt lép, nhẹ"
        and mau_vet_benh == "Nâu"
        and vi_tri_tren_la == "Bẹ lá, bông đang phát triển"
        and thoi_tiet == "Mát, mưa ẩm, vùng mưa nhiều và vùng cao"
        and giai_doan_sinh_truong == "Làm đòng đến trỗ"):
        benh_nghi_ngo = "Bệnh Thối nâu bẹ"
        khuyen_nghi_xu_ly = "Tài liệu không nêu biện pháp cụ thể; chỉ nhấn mạnh theo dõi và quản lý tổng hợp, mầm bệnh có trên hạt giống nên cần kiểm tra hạt giống"
        nguon = "Jefferson et al. (2026), Cogent Food & Agriculture, 12:1, 2610015, trang 4. TẠP CHÍ KHOA HỌC TRƯỜNG ĐẠI HỌC CẦN THƠ, Tập 54, Số 1B (2018), trang 61-68"
    #21
    if (hinh_dang == "Sọc hẹp trên lá và bẹ lá"
        and mau_vet_benh == "Nâu nhạt"
        and vi_tri_tren_la == "Lá, bẹ lá"
        and thoi_tiet == "Ấm, ẩm ở vườn mạ"
        and giai_doan_sinh_truong == "Mạ, đầu vụ"):
        benh_nghi_ngo = "Bệnh Sọc nâu vi khuẩn"
        khuyen_nghi_xu_ly = "Tài liệu không nêu biện pháp cụ thể; nguồn lây ban đầu là hạt giống và luống mạ nhiễm bệnh nên cần dùng hạt giống, luống mạ sạch"
        nguon = "Jefferson et al. (2026), Cogent Food & Agriculture, 12:1, 2610015, trang 3. TẠP CHÍ KHOA HỌC TRƯỜNG ĐẠI HỌC CẦN THƠ, Tập 54, Số 1B (2018), trang 61-68"



    return benh_nghi_ngo, khuyen_nghi_xu_ly, nguon
