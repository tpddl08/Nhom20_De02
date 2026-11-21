#AI-assisted: Claude
#Mục đích dùng: Chuyển từ cấu trúc if else cũ của tập luật sang json

tap_luat=[
    #1
    {
        "hinh_dang": "hình thoi",
        "mau_vet_benh": "nâu nhạt",
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "độ ẩm cao",
        "giai_doan_sinh_truong": "đẻ nhánh đến trổ",
        "benh_nghi_ngo": "Bệnh Đạo ôn",
        "khuyen_nghi_xu_ly": "Vệ sinh đồng ruộng,bón phân NPK cân đối, dùng giống kháng",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 50-54"
    },
    #2
    {
        "hinh_dang": "vằn da hổ",
        "mau_vet_benh": ["lục tối", "xám nhạt"],
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": ["nhiệt độ cao", "độ ẩm cao"],
        "giai_doan_sinh_truong": "đòng trỗ đến chín sáp",
        "benh_nghi_ngo": "Bệnh Khô vằn",
        "khuyen_nghi_xu_ly": "Vệ sinh đồng ruộng, điều tiết nước, bón phân cân đối",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 54-56"
    },
    #3
    {
        "hinh_dang": ["hình tròn", "sọc ngắn"],
        "mau_vet_benh": "nâu",
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "nhiệt độ 20-27 độ c",
        "giai_doan_sinh_truong": "mạ đến lúa chín",
        "benh_nghi_ngo": "Bệnh Đốm nâu",
        "khuyen_nghi_xu_ly": "Dùng giống sạch bệnh, bón phân cân đối, điều tiết nước",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 59-60"
    },
    #4
    {
        "hinh_dang": "đường gợn sóng",
        "mau_vet_benh": ["vàng", "nâu bạc"],
        "vi_tri_tren_la": ["mép lá", "mút lá"],
        "thoi_tiet": ["nhiệt độ 26-30 độ c", "ẩm độ từ 90%"],
        "giai_doan_sinh_truong": "làm đòng đến chín sữa",
        "benh_nghi_ngo": "Bệnh Bạc lá lúa",
        "khuyen_nghi_xu_ly": "Dùng giống kháng, bón phân cân đối, điều tiết nước",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 63-68"
    },
    #5
    {
        "hinh_dang": ["sọc nhỏ", "chạy dọc gân lá"],
        "mau_vet_benh": ["nâu", "vàng"],
        "vi_tri_tren_la": "giữa các gân lá",
        "thoi_tiet": ["nhiệt độ khoảng 30 độ c", "ẩm độ 80%"],
        "giai_doan_sinh_truong": "làm đòng đến trỗ",
        "benh_nghi_ngo": "Bệnh Đốm sọc vi khuẩn lá lúa",
        "khuyen_nghi_xu_ly": "Dùng giống kháng, xử lý hạt giống, vệ sinh đồng ruộng",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 68-69"
    },
    #6
    {
        "hinh_dang": ["lá ngắn", "hẹp", "bụi lúa lùn", "thẳng"],
        "mau_vet_benh": ["xanh vàng", "vàng cam", "đốm nâu gỉ sắt", "vàng đỏ"],
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "nhiệt độ 25-30 độ c",
        "giai_doan_sinh_truong": "mạ",
        "benh_nghi_ngo": "Bệnh Lùn lúa cỏ",
        "khuyen_nghi_xu_ly": "Gieo sạ tập trung, né rầy, cách ly giữa 2 vụ 20-30 ngày, sạ 80-100 kg/ha, không bón thừa đạm. Nhổ tiêu hủy dảnh bệnh, phun thuốc trừ rầy rồi cày vùi cả ruộng",
        "nguon": "SỔ TAY HƯỚNG DẪN PHÒNG TRỪ RẦY NÂU, BỆNH VÀNG LÙN, LÙN XOẮN LÁ HẠI LÚA(2017), trang 8-26. TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 73-74"
    },
    #7
    {
        "hinh_dang": ["xoăn", "rách hình chữ v", "gợn sóng", "bướu"],
        "mau_vet_benh": "xanh đậm",
        "vi_tri_tren_la": ["chóp lá", "rìa lá", "gân lá"],
        "thoi_tiet": "nhiệt độ 25-30 độ c",
        "giai_doan_sinh_truong": "mạ",
        "benh_nghi_ngo": "Bệnh Lùn xoắn lá",
        "khuyen_nghi_xu_ly": "Gieo sạ đồng loạt né rầy, gieo mạ trong mùng che rầy, dùng giống chống chịu, nhổ tiêu hủy dảnh bệnh, phun thuốc theo nguyên tắc 4 đúng",
        "nguon": "SỔ TAY HƯỚNG DẪN PHÒNG TRỪ RẦY NÂU, BỆNH VÀNG LÙN, LÙN XOẮN LÁ HẠI LÚA (2017), trang 8-26. BẢN TIN KHUYẾN NÔNG VIỆT NAM, Số Xuân Kỷ Hợi 2019, trang 29. TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 73-74"
    },
    #8
    {
        "hinh_dang": ["cây thấp lùn", "lá cứng", "mép lá nhăn ngang", "xoăn", "rách hình chữ v", "gân lá mặt sau bị sưng"],
        "mau_vet_benh": ["xanh đậm", "trắng"],
        "vi_tri_tren_la": ["mép lá", "đầu lá", "gân lá mặt sau"],
        "thoi_tiet": ["nóng ẩm", "mưa nhiều xen kẽ nắng ấm"],
        "giai_doan_sinh_truong": ["mọi giai đoạn", "chủ yếu lúa non"],
        "benh_nghi_ngo": "Bệnh Lùn sọc đen phương Nam",
        "khuyen_nghi_xu_ly": "Cày vùi gốc rạ, diệt lúa chét, dọn cỏ bờ, gieo mạ che nilon, né rầy,nhổ vùi cây bệnh, phun thuốc nội hấp trừ rầy lưng trắng ở ruộng bệnh và ruộng xung quanh",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 74-76. BẢN TIN KHUYẾN NÔNG VIỆT NAM, Số Xuân Kỷ Hợi 2019, trang 30"
    },
    #9
    {
        "hinh_dang": ["lá bệnh cứng giòn", "cây cao vọt", "cong queo"],
        "mau_vet_benh": ["xanh nhạt", "gạch cua"],
        "vi_tri_tren_la": "toàn bộ phiến lá",
        "thoi_tiet": ["nhiệt độ 24-32 độ c", "độ ẩm cao", "ánh sáng yếu", "thời tiết ấm"],
        "giai_doan_sinh_truong": "mọi giai đoạn",
        "benh_nghi_ngo": "Bệnh Lúa von",
        "khuyen_nghi_xu_ly": "Xử lý hạt giống bằng nước nóng 54 độ C, chọn lô giống sạch, tránh đứt chồi, giập nát mạ, nhổ cây bệnh khi làm cỏ sục bùn, bón phân hợp lý",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 57-59"
    },
    #10
    {
        "hinh_dang": ["đầu lá xoắn", "khô"],
        "mau_vet_benh": "trắng xám",
        "vi_tri_tren_la": ["mút đầu lá", "chóp lá", "lá đòng"],
        "thoi_tiet": ["nhiệt độ thích hợp 28 độ c", "độ ẩm 70-90%", "mưa ẩm"],
        "giai_doan_sinh_truong": "đứng cái đến đòng trỗ",
        "benh_nghi_ngo": "Bệnh Tuyến trùng khô đầu lá lúa",
        "khuyen_nghi_xu_ly": "Không dùng giống từ ruộng nhiễm, xử lý hạt bằng nước nóng 52-57 độ C trong 15 phút. Phơi nắng hoặc sấy 30-35 độ C, đốt tàn dư cây bệnh, dùng giống chống chịu",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 79-81"
    },
    #11
    {
        "hinh_dang": ["đốm to", "không định hình", "dài 0,5-1,5 cm", "bao quanh"],
        "mau_vet_benh": ["nâu", "xám"],
        "vi_tri_tren_la": "bẹ lá đòng",
        "thoi_tiet": ["mưa nhiều", "độ ẩm cao", "nhiệt độ 25-30 độ c"],
        "giai_doan_sinh_truong": ["đẻ nhánh đến đòng trỗ", "nặng cuối sinh trưởng"],
        "benh_nghi_ngo": "Bệnh Thối bẹ",
        "khuyen_nghi_xu_ly": "Vệ sinh đồng ruộng,bón phân và tưới nước hợp lý, cải tạo ruộng trũng, phòng sâu đục thân",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 60-61"
    },
    #12
    {
        "hinh_dang": ["khối bào tử hơi tròn", "lớn dần tới khoảng 1 cm", "bao phủ cả hạt lúa"],
        "mau_vet_benh": ["vàng", "sau chuyển da cam", "lớp ngoài xanh đậm"],
        "vi_tri_tren_la": "hạt lúa (giữa 2 vỏ trấu)",
        "thoi_tiet": ["ẩm độ không khí cao", "ruộng bón nhiều phân"],
        "giai_doan_sinh_truong": "đòng già đến trỗ",
        "benh_nghi_ngo": "Bệnh Hoa cúc",
        "khuyen_nghi_xu_ly": "Tài liệu không nêu biện pháp riêng; ruộng bón nhiều phân, ẩm độ cao dễ nhiễm nên cần bón phân hợp lý, tránh bón thừa",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 61-62"
    },
    #13
    {
        "hinh_dang": ["bột bào tử đen trào ra dọc mép 2 vỏ trấu", "vỏ trấu hở", "nhô khối bào tử hình cựa gà"],
        "mau_vet_benh": "đen",
        "vi_tri_tren_la": "hạt lúa",
        "thoi_tiet": ["bón nhiều đạm", "mưa phùn", "ẩm độ cao", "nhiệt độ 25-30 độ c"],
        "giai_doan_sinh_truong": "trỗ bông (dễ thấy khi lúa chín)",
        "benh_nghi_ngo": "Bệnh Than đen",
        "khuyen_nghi_xu_ly": "Tài liệu không nêu biện pháp riêng; bệnh nặng khi bón nhiều đạm, ẩm độ cao lúc trỗ nên cần bón phân cân đối, không bón thừa đạm",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 62-63"
    },
    #14
    {
        "hinh_dang": ["hạt lép lửng", "thối", "có đường nâu cắt ngang vỏ hạt", "bông đứng thẳng"],
        "mau_vet_benh": ["vàng nhạt đến nâu", "nâu đỏ nhạt"],
        "vi_tri_tren_la": ["vỏ trấu", "hạt lúa"],
        "thoi_tiet": ["nhiệt độ 25-32 độ c", "ẩm độ cao", "nóng ẩm nhiều"],
        "giai_doan_sinh_truong": ["sau trỗ khoảng 5 ngày", "rõ ở chín sữa"],
        "benh_nghi_ngo": "Bệnh Thối đen lép hạt",
        "khuyen_nghi_xu_ly": "Sấy hạt giống 65 độ C trong 6 ngày, chọn hạt từ ruộng không bệnh, dùng giống chống chịu, điều chỉnh thời vụ tránh trỗ lúc nóng ẩm, bón NPK cân đối, không bón đạm muộn trước và sau trỗ 5-10 ngày",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 69-72"
    },
    #15
    {
        "hinh_dang": ["lá biến vàng", "cây yếu ớt", "tàn lụi"],
        "mau_vet_benh": "vàng đến vàng da cam (vàng đỏ, lá đỏ)",
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "có rầy xanh đuôi đen truyền bệnh",
        "giai_doan_sinh_truong": "không nêu trong tài liệu",
        "benh_nghi_ngo": "Bệnh Vàng lá Tungro",
        "khuyen_nghi_xu_ly": "Chọn giống chống bệnh, dự báo và diệt rầy xanh đuôi đen, gieo xạ đồng loạt né rầy, diệt cỏ dại và nơi rầy trú ngụ; cây đã bệnh thì làm cỏ sục bùn, bón thêm kali, ít đạm",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 72-73 và 75-76"
    },
    #16
    {
        "hinh_dang": ["biến vàng ở lá già và lá trưởng thành", "ít thể hiện triệu chứng toàn cây"],
        "mau_vet_benh": ["vàng", "vàng da cam"],
        "vi_tri_tren_la": ["lá già", "lá trưởng thành"],
        "thoi_tiet": "không nêu trong tài liệu",
        "giai_doan_sinh_truong": "không nêu trong tài liệu",
        "benh_nghi_ngo": "Bệnh Vàng lá di động",
        "khuyen_nghi_xu_ly": "Chọn giống chống bệnh, dự báo và diệt côn trùng môi giới, diệt cỏ dại sớm trước mùa bệnh; cây đã bệnh thì làm cỏ sục bùn, bón thêm kali, ít đạm",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 74 và 75-76"
    },
    #17
    {
        "hinh_dang": ["vết úng nước ở gốc thân", "sau thối mềm", "cây yếu", "dễ đổ ngã", "ít dảnh"],
        "mau_vet_benh": "vết úng nước",
        "vi_tri_tren_la": ["gốc thân", "rễ"],
        "thoi_tiet": ["ruộng ngập", "thoát nước kém", "nhiệt độ cao", "đất yếm khí"],
        "giai_doan_sinh_truong": "cây có thể chết trước khi vào chắc",
        "benh_nghi_ngo": "Bệnh Thối gốc",
        "khuyen_nghi_xu_ly": "Tránh ruộng ngập, thoát nước kém; thực khuẩn thể (phage) nồng độ 10^7-10^8 pfu/ml cho hiệu quả giảm bệnh trong nhà lưới (chưa kiểm chứng ngoài đồng)",
        "nguon": "Jefferson et al. (2026), Cogent Food & Agriculture, 12:1, 2610015, trang 3. Trần Hưng Minh và ctv (2016), Tạp chí Khoa học Trường Đại học Cần Thơ, Số chuyên đề Nông nghiệp (3), trang 185-192"
    },
    #18
    {
        "hinh_dang": ["rễ thối đen", "cây cằn cọc", "đẻ ít", "lụi chết từng chòm"],
        "mau_vet_benh": ["chót lá vàng dần", "nâu đỏ", "khô đỏ", "rễ đen"],
        "vi_tri_tren_la": ["rễ", "chót lá", "lá già", "lá gốc"],
        "thoi_tiet": ["đất chua", "trũng", "ngập úng", "đất thiếu oxy", "mùa hè oi nóng"],
        "giai_doan_sinh_truong": "2-3 tuần sau cấy",
        "benh_nghi_ngo": "Bệnh Nghẹt rễ",
        "khuyen_nghi_xu_ly": "Tháo cạn nước, phơi ruộng, làm cỏ sục bùn nhiều lần, bón vôi cải tạo đất chua, chỉ bón phân chuồng hoai mục, bón urê kết hợp lân và kali",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 81-82"
    },
    #19
    {
        "hinh_dang": ["rễ thối", "đẻ nhánh ít", "giảm chồi gốc", "trổ chậm tới 14 ngày"],
        "mau_vet_benh": ["rễ vàng nâu", "cây vàng"],
        "vi_tri_tren_la": "rễ",
        "thoi_tiet": ["đất ẩm", "lan qua nước tưới", "không tồn tại lâu trong đất ngập úng"],
        "giai_doan_sinh_truong": ["sớm", "mật độ cao nhất từ giữa đẻ nhánh đến trỗ"],
        "benh_nghi_ngo": "Bệnh Tuyến trùng hại rễ lúa",
        "khuyen_nghi_xu_ly": "Luân canh cây không phải ký chủ (đậu tương, khoai lang, hành tỏi...), dùng giống chống tuyến trùng, tránh ứ đọng nước, giữ ruộng thoáng; thuốc hóa học chỉ dùng ở ruộng mạ, trước cấy hoặc thấm hạt trước gieo",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 76-79"
    },
    #20
    {
        "hinh_dang": ["vết nâu kéo dài dọc bẹ lá", "bông trỗ không thoát một phần", "hạt lép", "nhẹ"],
        "mau_vet_benh": "nâu",
        "vi_tri_tren_la": ["bẹ lá", "bông đang phát triển"],
        "thoi_tiet": ["mát", "mưa ẩm", "vùng mưa nhiều và vùng cao"],
        "giai_doan_sinh_truong": "làm đòng đến trỗ",
        "benh_nghi_ngo": "Bệnh Thối nâu bẹ",
        "khuyen_nghi_xu_ly": "Tài liệu không nêu biện pháp cụ thể; chỉ nhấn mạnh theo dõi và quản lý tổng hợp, mầm bệnh có trên hạt giống nên cần kiểm tra hạt giống",
        "nguon": "Jefferson et al. (2026), Cogent Food & Agriculture, 12:1, 2610015, trang 4. TẠP CHÍ KHOA HỌC TRƯỜNG ĐẠI HỌC CẦN THƠ, Tập 54, Số 1B (2018), trang 61-68"
    },
    #21
    {
        "hinh_dang": "sọc hẹp trên lá và bẹ lá",
        "mau_vet_benh": "nâu nhạt",
        "vi_tri_tren_la": ["lá", "bẹ lá"],
        "thoi_tiet": ["ấm", "ẩm ở vườn mạ"],
        "giai_doan_sinh_truong": ["mạ", "đầu vụ"],
        "benh_nghi_ngo": "Bệnh Sọc nâu vi khuẩn",
        "khuyen_nghi_xu_ly": "Tài liệu không nêu biện pháp cụ thể; nguồn lây ban đầu là hạt giống và luống mạ nhiễm bệnh nên cần dùng hạt giống, luống mạ sạch",
        "nguon": "Jefferson et al. (2026), Cogent Food & Agriculture, 12:1, 2610015, trang 3. TẠP CHÍ KHOA HỌC TRƯỜNG ĐẠI HỌC CẦN THƠ, Tập 54, Số 1B (2018), trang 61-68"
    }
]