# Mã nguồn đồ án cuối kì của Nhóm 20

## Danh sách các thành viên
| STT | Họ và tên | Mã số sinh viên |
| :-- | :-------- | :-------------- |
| 1 | Trần Phước Đạt | 50.01.104.028 |
| 2 | Mai Giang Đông Gun | 50.01.104.039 |
| 3 | Lê Hoàng Huy | 50.01.104.058 |
| 4 | Vũ Đức Huy | 50.01.104.066 |
| 5 | Trương Tú Tài | 50.01.104.141 |
| 6 | Lê Thanh Tú | 50.01.104.172 |


## Hướng dẫn sử dụng code
Sử dụng Python 3.13 để đảm bảo tương thích với các thư viện. Dưới đây là lệnh sử dụng trong CMD mở từ thư mục gốc của dự án trên Windows 11

### Bước 1: Tạo môi trường ảo
```
py -3.13 -m venv venv
```

### Bước 2: Kích hoạt môi trường ảo
```
venv\Scripts\activate
```

### Bước 3: Cài thư viện từ file requirements.txt
```
pip install -r requirements.txt
```

### Bước 4: Sau khi đã kích hoạt môi trường ảo, các thư viện đã cài đầy đủ và đang ở gốc thư mục

Chạy lệnh xem demo nhanh trên dữ liệu mẫu:
```
python demo.py
```


Chạy lệnh để chạy trên giao diện:
```
streamlit run src/app/main.py
```


## Nguồn dữ liệu sử dụng
- data/sample/maps.csv : dữ liệu mẫu bản đồ mô phỏng do AI cung cấp
- src/rules/rules.py : dữ liệu từ các tài liệu có nguồn ghi trong từng bệnh
- Các xác suất dùng trong file src/rules/bayes_cpt.py là do nhóm mô phỏng không phải là dữ liệu có thật
- Dữ liệu dùng để huấn luyện mô hình(Kaggle): https://www.kaggle.com/datasets/anshulm257/rice-disease-dataset/data . Dữ liệu này nhóm chỉ sử dụng 5 lớp để huấn luyện mô hình: Bacterial Leaf Blight, Brown Spot, Healthy Rice Leaf, Leaf Blast, Sheath Blight
- Ảnh dùng để huấn luyện mô hình đặt trong data/sample/train/ (đã lọc từ nguồn Kaggle trên): https://drive.google.com/drive/folders/1K-3ZVU5VIowZPyn3kqhbOiKs6iWOlUxF?usp=sharing
- Ảnh để chạy thử (Đã có trong dự án tại data/sample/model/ , nguồn của các ảnh để thử này nhóm lấy từ các nguồn công khai trên web có tên nguồn là tên ảnh): https://drive.google.com/drive/folders/1NGun9C1kvEYNldUgKB8pxN7AnWHuh1Od?usp=sharing

