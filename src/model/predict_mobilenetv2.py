# Suy luận phân loại bệnh lá lúa bằng mô hình MobileNetV2 đã lưu
#
# Chạy thử từ thư mục gốc dự án:
#     python src/model/predict_mobilenetv2.py --image data/sample/test.jpg

import argparse
import json
import os

import numpy as np
import tensorflow as tf
from tensorflow import keras

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_MODEL_PATH = os.path.join(ROOT_DIR, "models", "mobilenetv2.keras")
DEFAULT_CLASSES_PATH = os.path.join(ROOT_DIR, "models", "mobilenetv2_classes.json")
IMG_SIZE = 224


def nap_danh_sach_lop(classes_path=DEFAULT_CLASSES_PATH):
    """Đọc danh sách nhãn từ file JSON (hỗ trợ cả list và dict)."""
    with open(classes_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return [str(x) for x in data]

    if isinstance(data, dict):
        # Trường hợp {"0": "Tên lớp", "1": "..."} hoặc {"Tên lớp": 0, ...}
        keys = list(data.keys())
        vals = list(data.values())
        if all(str(k).isdigit() for k in keys):
            return [str(data[k]) for k in sorted(keys, key=lambda x: int(x))]
        if all(isinstance(v, int) for v in vals):
            return [k for k, _ in sorted(data.items(), key=lambda item: item[1])]
        return [str(v) for v in vals]

    raise ValueError("Định dạng file classes JSON không được hỗ trợ.")


def nap_mo_hinh(model_path=DEFAULT_MODEL_PATH, classes_path=DEFAULT_CLASSES_PATH):
    """Nạp mô hình .keras và danh sách lớp."""
    if not os.path.isfile(model_path):
        raise FileNotFoundError(f"Không tìm thấy mô hình tại: {model_path}")
    if not os.path.isfile(classes_path):
        raise FileNotFoundError(f"Không tìm thấy file lớp tại: {classes_path}")

    model = keras.models.load_model(model_path)
    classes = nap_danh_sach_lop(classes_path)
    return model, classes


def du_doan_anh(image_path, model=None, classes=None, top_k=3):
    """Dự đoán lớp bệnh cho một ảnh đầu vào."""
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Không tìm thấy ảnh tại: {image_path}")

    if model is None or classes is None:
        model, classes = nap_mo_hinh()

    img = keras.utils.load_img(image_path, target_size=(IMG_SIZE, IMG_SIZE))
    arr = keras.utils.img_to_array(img)
    arr = np.expand_dims(arr, axis=0)

    probs = model.predict(arr, verbose=0)[0]
    top_indices = np.argsort(probs)[::-1][:top_k]

    ket_qua = []
    for idx in top_indices:
        ten_lop = classes[idx] if idx < len(classes) else f"Class_{idx}"
        ket_qua.append({
            "class_name": ten_lop,
            "confidence": float(probs[idx]),
        })

    return {
        "predicted_class": ket_qua[0]["class_name"],
        "confidence": ket_qua[0]["confidence"],
        "top_k": ket_qua,
    }


def main():
    parser = argparse.ArgumentParser(description="Dự đoán bệnh lá lúa với MobileNetV2")
    parser.add_argument("--image", required=True, help="Đường dẫn tới file ảnh cần dự đoán")
    parser.add_argument("--top_k", type=int, default=3, help="Số lớp xác suất cao nhất hiển thị")
    args = parser.parse_args()

    res = du_doan_anh(args.image, top_k=args.top_k)
    print(f"Kết quả dự đoán: {res['predicted_class']} ({res['confidence'] * 100:.2f}%)")
    print("Top dự đoán:")
    for item in res["top_k"]:
        print(f"  - {item['class_name']}: {item['confidence'] * 100:.2f}%")


if __name__ == "__main__":
    main()