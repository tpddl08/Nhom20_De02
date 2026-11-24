# Xử lý và lọc ảnh lá lúa cho bài toán phân loại bệnh
# Nguồn dữ liệu: kaggle.com/datasets/anshulm257/rice-disease-dataset
#
# Đầu vào : data/rice.zip (tải từ Kaggle, đặt đúng tên và vị trí này)
# Đầu ra  : data/rice_processed/<Ten_lop>/*.jpg
#           ảnh 224x224, tối đa 600 ảnh mỗi lớp
#
# Chạy từ thư mục gốc của dự án:
#     python src/model/xu_ly_anh.py

import os
import shutil
import zipfile

import tensorflow as tf

# Đường dẫn tính từ thư mục gốc của dự án (không phụ thuộc nơi chạy lệnh)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_DIR = os.path.join(ROOT_DIR, "data")
ZIP_PATH = os.path.join(DATA_DIR, "rice.zip")
RAW_DIR = os.path.join(DATA_DIR, "rice_raw")
OUT_DIR = os.path.join(DATA_DIR, "rice_processed")

# 5 lớp dùng để huấn luyện (thứ tự cố định, có thể import ở bước huấn luyện)
CLASSES = [
    "Bacterial Leaf Blight",
    "Brown Spot",
    "Healthy Rice Leaf",
    "Leaf Blast",
    "Sheath Blight",
]
IMG_SIZE = 224        # kích thước ảnh đầu ra
MAX_PER_CLASS = 600   # số ảnh tối đa mỗi lớp
MIN_BIG_SIDE = 500    # ảnh có cạnh ngắn >= giá trị này được coi là ảnh lớn (ưu tiên)


def read(path):
    """Đọc ảnh thành tensor RGB 3 kênh."""
    return tf.io.decode_image(tf.io.read_file(path), channels=3,
                              expand_animations=False)


def sharp(img):
    """Chấm độ nét bằng phương sai của bộ lọc Laplace.

    Đo ở 60% vùng giữa ảnh để tránh viền nhiễu.
    Giá trị càng lớn thì ảnh càng nét.
    """
    g = tf.reduce_mean(tf.cast(img, tf.float32), axis=2)
    h, w = int(g.shape[0]), int(g.shape[1])
    g = g[int(h * .2):int(h * .8), int(w * .2):int(w * .8)]
    g = tf.image.resize(g[..., None], (128, 128), method="area")[..., 0]
    lap = (-4 * g[1:-1, 1:-1] + g[:-2, 1:-1] + g[2:, 1:-1]
           + g[1:-1, :-2] + g[1:-1, 2:])
    return float(tf.math.reduce_variance(lap))


def giai_nen(zip_path, raw_dir):
    """Giải nén file zip và trả về thư mục chứa các thư mục lớp."""
    if not os.path.isfile(zip_path):
        raise FileNotFoundError(f"Hãy đặt rice.zip vào: {zip_path}")

    shutil.rmtree(raw_dir, ignore_errors=True)
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(raw_dir)

    for r, dirs, _ in os.walk(raw_dir):
        if all(c in dirs for c in CLASSES):
            return r
    raise RuntimeError("Không tìm thấy thư mục các lớp trong file zip")


def chon_anh(folder):
    """Chọn tối đa MAX_PER_CLASS ảnh tốt nhất của một lớp.

    Bỏ file lỗi, ưu tiên ảnh lớn (cạnh ngắn >= MIN_BIG_SIDE),
    sau đó bù bằng ảnh nhỏ, trong mỗi nhóm ưu tiên ảnh nét hơn.
    Trả về (danh sách (độ_nét, tên_file), số ảnh lớn, số file lỗi).
    """
    big, small, loi = [], [], 0
    for f in os.listdir(folder):
        try:
            img = read(os.path.join(folder, f))
        except Exception:
            loi += 1
            continue

        item = (sharp(img), f)
        if min(int(img.shape[0]), int(img.shape[1])) >= MIN_BIG_SIDE:
            big.append(item)
        else:
            small.append(item)

    big.sort(reverse=True)
    small.sort(reverse=True)
    keep = (big + small)[:MAX_PER_CLASS]
    return keep, len(big), loi


def ten_thu_muc(ten_lop):
    """Tên thư mục đầu ra của một lớp (thay khoảng trắng bằng dấu gạch dưới)."""
    return ten_lop.replace(" ", "_")


def main():
    print("TensorFlow:", tf.__version__)

    # 1. Giải nén ảnh gốc
    root = giai_nen(ZIP_PATH, RAW_DIR)

    # 2. Lọc, resize và lưu ảnh cho từng lớp
    shutil.rmtree(OUT_DIR, ignore_errors=True)
    for c in CLASSES:
        folder = os.path.join(root, c)
        out = os.path.join(OUT_DIR, ten_thu_muc(c))
        os.makedirs(out, exist_ok=True)

        keep, so_lon, loi = chon_anh(folder)

        for _, f in keep:
            img = read(os.path.join(folder, f))
            x = tf.image.resize(img, (IMG_SIZE, IMG_SIZE), method="area")
            x = tf.cast(tf.round(x), tf.uint8)
            tf.io.write_file(os.path.join(out, os.path.splitext(f)[0] + ".jpg"),
                             tf.io.encode_jpeg(x, quality=95))

        so_lon_giu = min(so_lon, len(keep))
        print(c, "| ảnh lớn:", so_lon_giu,
              "| bù bằng ảnh nhỏ:", len(keep) - so_lon_giu,
              "| file lỗi:", loi, "| tổng:", len(keep))

    print("XONG. Dữ liệu tại:", OUT_DIR)


if __name__ == "__main__":
    main()