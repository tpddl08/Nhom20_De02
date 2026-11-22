#AI-assisted: Claude
#Mục đích dùng: Chuyển từ cấu trúc câu điều kiện cũ của tập luật sang json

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
        "hinh_dang": ["đốm to", "dài 0,5-1,5 cm", "bao quanh"],
        "mau_vet_benh": ["nâu", "xám"],
        "vi_tri_tren_la": "bẹ lá",
        "thoi_tiet": ["mưa nhiều", "độ ẩm cao", "nhiệt độ 25-30 độ c"],
        "giai_doan_sinh_truong": ["đẻ nhánh đến đòng trỗ", "nặng cuối sinh trưởng"],
        "benh_nghi_ngo": "Bệnh Thối bẹ",
        "khuyen_nghi_xu_ly": "Vệ sinh đồng ruộng,bón phân và tưới nước hợp lý, cải tạo ruộng trũng, phòng sâu đục thân",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 60-61"
    },
    #12
    {
        "hinh_dang": "tàn lụi",
        "mau_vet_benh": "vàng da cam",
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "không xác định",
        "benh_nghi_ngo": "Bệnh Vàng lá Tungro",
        "khuyen_nghi_xu_ly": "Chọn giống chống bệnh, dự báo và diệt rầy xanh đuôi đen, gieo xạ đồng loạt né rầy, diệt cỏ dại và nơi rầy trú ngụ; cây đã bệnh thì làm cỏ sục bùn, bón thêm kali, ít đạm",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 72-76"
    },
    #13
    {
        "hinh_dang": "vô định hình",
        "mau_vet_benh": ["vàng", "vàng da cam"],
        "vi_tri_tren_la": "toàn lá",
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "không xác định",
        "benh_nghi_ngo": "Bệnh Vàng lá di động",
        "khuyen_nghi_xu_ly": "Chọn giống chống bệnh, dự báo và diệt côn trùng môi giới, diệt cỏ dại sớm trước mùa bệnh; cây đã bệnh thì làm cỏ sục bùn, bón thêm kali, ít đạm",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 74-76"
    },
    #14
    {
        "hinh_dang": ["lá ngắn", "lá vàng", "cây lùn"],
        "mau_vet_benh": ["vàng nhạt", "vàng cam"],
        "vi_tri_tren_la": ["chóp lá", "phiến lá"],
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "mọi giai đoạn",
        "benh_nghi_ngo": "Bệnh Vàng lùn",
        "khuyen_nghi_xu_ly": "Gieo sạ đồng loạt né rầy, vệ sinh đồng ruộng, quản lý rầy nâu, nhổ tiêu hủy cây bệnh và sử dụng giống khỏe",
        "nguon": "SỔ TAY HƯỚNG DẪN PHÒNG TRỪ RẦY NÂU, BỆNH VÀNG LÙN, LÙN XOẮN LÁ HẠI LÚA, trang 24-26"
    },
    #15
    {
        "hinh_dang": "loang lổ",
        "mau_vet_benh": "xám xanh",
        "vi_tri_tren_la": "toàn lá",
        "thoi_tiet": ["nóng ẩm", "nhiều sương", "mưa dầm"],
        "giai_doan_sinh_truong": "không xác định",
        "benh_nghi_ngo": "Bệnh Đốm vằn",
        "khuyen_nghi_xu_ly": "Có thể phòng trị bằng cách sử dụng 1 trong các loại thuốc như: Validamicin, Anvil, Opus, Monceren, Tilt super,...",
        "nguon": "TÀI LIỆU HƯỚNG DẪN KỸ THUẬT NUÔI TÔM SÚ - LÚA (2013), trang 68-69"
    },
    #16
    {
        "hinh_dang": ["đường sọc", "lá cuốn"],
        "mau_vet_benh": ["bạc", "xám", "vàng đỏ"],
        "vi_tri_tren_la": ["phiến lá", "ngọn lá"],
        "thoi_tiet": ["khô hạn", "nhiệt độ cao"],
        "giai_doan_sinh_truong": "5-15 ngày sau khi sạ",
        "benh_nghi_ngo": "Bù lạch",
        "khuyen_nghi_xu_ly": "Giữ nước trên ruộng ở độ sâu hợp lý. Khi mật số tăng cao có thể sử dụng 1 trong các loại thuốc sau: Silsau, Confi dor, Actara,...",
        "nguon": "TÀI LIỆU HƯỚNG DẪN KỸ THUẬT NUÔI TÔM SÚ - LÚA (2013),trang 66-67"
    },
    #17
    {
        "hinh_dang": ["úa", "khô"],
        "mau_vet_benh": ["vàng", "khô"],
        "vi_tri_tren_la": ["phiến lá", "toàn cây"],
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "mọi giai đoạn",
        "benh_nghi_ngo": "Rầy nâu",
        "khuyen_nghi_xu_ly": "Khi mật số rầy tăng cao có thể sử dụng một trong các loại thuốc đặc trị như: Bassa, Actara, Penalty Gold, Map-Judo, Chess, Nomida,...",
        "nguon": "TÀI LIỆU HƯỚNG DẪN KỸ THUẬT NUÔI TÔM SÚ - LÚA (2013), trang 67"
    },
    #18
    {
        "hinh_dang": ["cuốn chiều dọc", "cuốn thành ống"],
        "mau_vet_benh": ["trắng bạc"],
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "giai đoạn làm đòng",
        "benh_nghi_ngo": "Sâu cuốn lá",
        "khuyen_nghi_xu_ly": "Khi mật số sâu tăng cao có thể sử dụng một trong các loại thuốc đặc trị như: Kinalux, Karate, Cyperan, Regent (xanh),...",
        "nguon": "TÀI LIỆU HƯỚNG DẪN KỸ THUẬT NUÔI TÔM SÚ - LÚA (2013), trang 67"
    },
    #19
    {
        "hinh_dang": ["vết cắn", "cuốn thành phao"],
        "mau_vet_benh": "mất màu",
        "vi_tri_tren_la": "phiến lá",
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "lúa non",
        "benh_nghi_ngo": "Sâu phao",
        "khuyen_nghi_xu_ly": "Thả vịt, cá nuôi vào ruộng để ăn sâu. Cho nước vào ngập đọt lúa, các phao có sâu sẽ được gió lùa xuống dưới gió, vớt bỏ. Sau đó tháo nước ra. Khi mật số cao, có thể trị bằng cách phun một trong các loại thuốc như: Kinalux, Karate, Cyperan, Angun, Silsau,...",
        "nguon": "TÀI LIỆU HƯỚNG DẪN KỸ THUẬT NUÔI TÔM SÚ - LÚA (2013), trang 68"
    },
    #20
    {
        "hinh_dang": ["đốm nhỏ hình", "bán nguyệt"],
        "mau_vet_benh": "vàng cam",
        "vi_tri_tren_la": ["phiến lá","bẹ lá"],
        "thoi_tiet": "không xác định",
        "giai_doan_sinh_truong": "Từ 7-10 ngày trước trổ đến thu hoạch",
        "benh_nghi_ngo": "Bệnh Vàng lá chín sớm",
        "khuyen_nghi_xu_ly": "Sử dụng giống cứng cây, tán lá thẳng, vệ sinh rơm rạ sau thu hoạch, bón NPK cân đối, tránh thừa đạm. Phun chế phẩm EMINA-P định kỳ 15-20 ngày/lần phòng trừ bệnh",
        "nguon": "QUY TRÌNH KỸ THUẬT TRỒNG LÚA, trang 18-19"
    },
    #21
    {
        "hinh_dang": ["khô","cằn cọc"],
        "mau_vet_benh": ["vàng", "nâu đỏ"],
        "vi_tri_tren_la": ["chóp lá", "toàn lá"],
        "thoi_tiet": "Không xác định",
        "giai_doan_sinh_truong": "sau cấy khoảng 2-3 tuần",
        "benh_nghi_ngo": "Bệnh Nghẹt rễ lúa",
        "khuyen_nghi_xu_ly": "Tháo cạn nước khi chớm bệnh, làm cỏ sục bùn, cải tạo đất, bón vôi và chỉ sử dụng phân hữu cơ đã hoai mục",
        "nguon": "TÀI LIỆU BỒI DƯỠNG CHUYÊN MÔN THUỐC BẢO VỆ THỰC VẬT(2016), Phụ lục 5, trang 81-82"
    },
    #22
    {
        "hinh_dang": "cháy khô",
        "mau_vet_benh": ["vàng nhạt", "vàng"],
        "vi_tri_tren_la": ["phiến lá", "chóp lá"],
        "thoi_tiet": "khô hạn",
        "giai_doan_sinh_truong": ["mạ", "đẻ nhánh"],
        "benh_nghi_ngo": "Bệnh Bướu rễ lúa do tuyến trùng",
        "khuyen_nghi_xu_ly": "Giữ nước trong ruộng, tránh khô hạn kéo dài, vệ sinh đồng ruộng và cải thiện điều kiện đất. Bón vôi với lượng từ 20-25kg/sào để giảm độ chua cho ruộng",
        "nguon": "Thông tin Khuyến nông Việt Nam, số 05/2017, trang 22-23"
    },

]

