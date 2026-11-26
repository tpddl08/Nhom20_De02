# Suy luận phân loại bệnh lá lúa bằng mô hình MobileNetV2 đã lưu
#
# Chạy thử từ thư mục gốc dự án:
#     python src/model/predict_mobilenetv2.py --image data/sample/test.jpg

import argparse
import importlib.util
import json
import os

import numpy as np
from tensorflow import keras

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_MODEL_PATH = os.path.join(ROOT_DIR, "models", "mobilenetv2.keras")
DEFAULT_CLASSES_PATH = os.path.join(ROOT_DIR, "models", "mobilenetv2_classes.json")
RULES_PATH = os.path.join(ROOT_DIR, "src", "rules", "rules.py")
IMG_SIZE = 224

CLASS_TO_BENH_NGHI_NGO = {
    "Bacterial_Leaf_Blight": "Bệnh Bạc lá lúa",
    "Brown_Spot": "Bệnh Đốm nâu",
    "Healthy_Rice_Leaf": None,
    "Leaf_Blast": "Bệnh Đạo ôn",
    "Sheath_Blight": "Bệnh Khô vằn",
}


def _chuan_hoa_truong(gia_tri):
    if isinstance(gia_tri, list):
        return ", ".join(str(x).strip() for x in gia_tri if str(x).strip())
    if gia_tri is None:
        return ""
    return str(gia_tri).strip()


def lay_thong_tin_tu_rules(ten_lop: str) -> dict:
    """Lấy hinh_dang, mau_vet_benh, vi_tri_tren_la trực tiếp từ src/rules/rules.py."""
    ket_qua = {
        "hinh_dang": "",
        "mau_vet_benh": "",
        "vi_tri_tren_la": "",
    }
    ten_benh = CLASS_TO_BENH_NGHI_NGO.get(ten_lop, ten_lop)
    if not ten_benh or not os.path.isfile(RULES_PATH):
        return ket_qua

    spec = importlib.util.spec_from_file_location("rules_module", RULES_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    tap_luat = getattr(mod, "tap_luat", [])

    for rule in tap_luat:
        if str(rule.get("benh_nghi_ngo", "")).strip().lower() == ten_benh.strip().lower():
            ket_qua["hinh_dang"] = _chuan_hoa_truong(rule.get("hinh_dang", ""))
            ket_qua["mau_vet_benh"] = _chuan_hoa_truong(rule.get("mau_vet_benh", ""))
            ket_qua["vi_tri_tren_la"] = _chuan_hoa_truong(rule.get("vi_tri_tren_la", ""))
            break

    return ket_qua


def nap_danh_sach_lop(classes_path=DEFAULT_CLASSES_PATH):
    """Đọc danh sách nhãn từ file JSON (hỗ trợ cả list và dict)."""
    with open(classes_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return [str(x) for x in data]

    if isinstance(data, dict):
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
    """Dự đoán lớp bệnh cho một ảnh đầu vào kèm thông tin vết bệnh từ rules.py."""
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

    lop_du_doan = ket_qua[0]["class_name"]
    thong_tin_benh = lay_thong_tin_tu_rules(lop_du_doan)

    return {
        "predicted_class": lop_du_doan,
        "confidence": ket_qua[0]["confidence"],
        "top_k": ket_qua,
        "hinh_dang": thong_tin_benh["hinh_dang"],
        "mau_vet_benh": thong_tin_benh["mau_vet_benh"],
        "vi_tri_tren_la": thong_tin_benh["vi_tri_tren_la"],
    }


def main():
    parser = argparse.ArgumentParser(description="Dự đoán bệnh lá lúa với MobileNetV2")
    parser.add_argument("--image", required=True, help="Đường dẫn tới file ảnh cần dự đoán")
    parser.add_argument("--top_k", type=int, default=3, help="Số lớp xác suất cao nhất hiển thị")
    args = parser.parse_args()

    res = du_doan_anh(args.image, top_k=args.top_k)
    print(f"Kết quả dự đoán: {res['predicted_class']} ({res['confidence'] * 100:.2f}%)")
    print(f"  - Hình dạng      : {res['hinh_dang']}")
    print(f"  - Màu vết bệnh   : {res['mau_vet_benh']}")
    print(f"  - Vị trí trên lá : {res['vi_tri_tren_la']}")
    print("Top dự đoán:")
    for item in res["top_k"]:
        print(f"  - {item['class_name']}: {item['confidence'] * 100:.2f}%")


if __name__ == "__main__":
    main()