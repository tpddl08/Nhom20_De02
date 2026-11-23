# Mã nguồn đồ án cuối kì của nhóm 20

## Danh sách các thành viên
| STT | Họ và tên | Mã số sinh viên |
| :-- | :-------- | :-------------- |
| 1 | Trần Phước Đạt | 50.01.104.028 |
| 2 | Mai Giang Đông Gun | 50.01.104.039 |
| 3 | Lê Hoàng Huy | 50.01.104.058 |
| 4 | Vũ Đức Huy | 50.01.104.066 |
| 5 | Trương Tú Tài | 50.01.104.141 |
| 6 | Lê Thanh Tú | 50.01.104.172 |

## Nguồn dữ liệu sử dụng
- data/sample/maps.csv : dữ liệu mẫu bản đồ mô phỏng do AI cung cấp
- Dữ liệu dùng để huấn luyện mô hình: https://www.kaggle.com/datasets/anshulm257/rice-disease-dataset/data . Dữ liệu này nhóm chỉ sử dụng 5 lớp để huấn luyện mô hình: Bacterial Leaf Blight, Brown Spot, Healthy Rice Leaf, Leaf Blast, Sheath Blight

## Hướng dẫn sử dụng code
Vui lòng sử dụng Python 3.13 để đảm bảo tương thích với các thư viện. Dưới đây là lệnh sử dụng trong CMD mở từ thư mục của dự án trên Windows 11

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

### Bước 4: Trong Visual Studio Code, tải gói Extention Python, sau đó chạy Python Debugger ở file demo.py ở thư mục gốc hoặc dùng tổ hợp phím Ctrl + F5 
