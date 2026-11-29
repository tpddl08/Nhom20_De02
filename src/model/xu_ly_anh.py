# Xử lý, lọc ảnh lá lúa 
# Nguồn: kaggle.com/datasets/anshulm257/rice-disease-dataset
import os
import shutil
import zipfile
import tensorflow as tf


def read(path):
    return tf.io.decode_image(tf.io.read_file(path), channels=3,
                              expand_animations=False)


def sharp(img):
    # Độ nét đo ở 60% vùng giữa để tránh viền nhiễu
    g = tf.reduce_mean(tf.cast(img, tf.float32), axis=2)
    h, w = int(g.shape[0]), int(g.shape[1])
    g = g[int(h * .2):int(h * .8), int(w * .2):int(w * .8)]
    g = tf.image.resize(g[..., None], (128, 128), method="area")[..., 0]
    lap = (-4 * g[1:-1, 1:-1] + g[:-2, 1:-1] + g[2:, 1:-1]
           + g[1:-1, :-2] + g[1:-1, 2:])
    return float(tf.math.reduce_variance(lap))


def main():
    print("TensorFlow:", tf.__version__)
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    zip_path = os.path.join(base, "rice.zip")
    raw = os.path.join(base, "rice_raw")
    out_dir = os.path.join(base, "rice_processed")

    if not os.path.isfile(zip_path):
        raise FileNotFoundError("Hãy đặt rice.zip vào: " + zip_path)

    # 1. Giải nén ảnh gốc 
    shutil.rmtree(raw, ignore_errors=True)
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(raw)
    root = None
    for r, dirs, _ in os.walk(raw):
        if "Brown Spot" in dirs:
            root = r
            break
    if root is None:
        raise RuntimeError("Không tìm thấy thư mục các lớp trong file zip")

    # 2. Lọc + resize 224x224 + lưu, mỗi lớp 600 ảnh
    shutil.rmtree(out_dir, ignore_errors=True)
    for c in ["Bacterial Leaf Blight", "Brown Spot", "Healthy Rice Leaf",
              "Leaf Blast", "Sheath Blight"]:
        folder = os.path.join(root, c)
        out = os.path.join(out_dir, c.replace(" ", "_"))
        os.makedirs(out, exist_ok=True)

        # Bỏ file lỗi, chấm độ nét. Ưu tiên ảnh lớn (>=500px),
        # bù bằng ảnh 224px nét nhất cho đủ 600
        big, small, loi = [], [], 0
        for f in os.listdir(folder):
            try:
                img = read(os.path.join(folder, f))
            except Exception:
                loi += 1
                continue
            item = (sharp(img), f)
            if min(int(img.shape[0]), int(img.shape[1])) >= 500:
                big.append(item)
            else:
                small.append(item)
        big.sort(reverse=True)
        small.sort(reverse=True)
        keep = (big + small)[:600]

        for _, f in keep:
            img = read(os.path.join(folder, f))
            x = tf.image.resize(img, (224, 224), method="area")
            x = tf.cast(tf.round(x), tf.uint8)
            tf.io.write_file(os.path.join(out, os.path.splitext(f)[0] + ".jpg"),
                             tf.io.encode_jpeg(x, quality=95))
        print(c, "| ảnh lớn:", len(big), "| bù 224px:", len(keep) - len(big),
              "| file lỗi:", loi, "| tổng:", len(keep))

    print("XONG. Dữ liệu tại:", out_dir)


if __name__ == "__main__":
    main()
