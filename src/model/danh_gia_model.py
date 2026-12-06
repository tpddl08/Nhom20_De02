import argparse
import json
import os
import re
import sys

import numpy as np
import tensorflow as tf
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from tensorflow import keras

SRC_MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
if SRC_MODEL_DIR not in sys.path:
    sys.path.insert(0, SRC_MODEL_DIR)

from ket_qua_benh import lay_thong_tin

PROJECT_ROOT = os.path.abspath(
    os.path.join(SRC_MODEL_DIR, "..", "..")
)

MODEL_CONFIG = {
    "cnn": {
        "model": os.path.join(
            PROJECT_ROOT, "models", "cnn_tu_thiet_ke.keras"
        ),
        "classes": os.path.join(
            PROJECT_ROOT, "src", "model" ,"classes.json"
        ),
    },
    "mobilenetv2": {
        "model": os.path.join(
            PROJECT_ROOT, "models", "mobilenetv2.keras"
        ),
        "classes": os.path.join(
            PROJECT_ROOT, "src", "model", "classes.json"
        ),
    },
}

IMG_SIZE = 224
BATCH_SIZE = 32
DEFAULT_TEST_DIR = os.path.join(PROJECT_ROOT, "data", "sample", "model")

def chuan_hoa_ten(value):
    value = str(value).strip().replace("-", "_")
    value = re.sub(r"[_\s]+", " ", value)
    return value.casefold()


def doc_danh_sach_lop(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Không tìm thấy file lớp: {path}")

    with open(path, "r", encoding="utf-8") as file:
        classes = json.load(file)

    if isinstance(classes, dict):
        if all(str(key).isdigit() for key in classes):
            classes = [
                classes[key]
                for key in sorted(classes, key=lambda item: int(item))
            ]
        else:
            classes = list(classes.keys())

    if not isinstance(classes, list) or not classes:
        raise ValueError(f"Định dạng file lớp không hợp lệ: {path}")

    return [str(name) for name in classes]


def tim_thu_muc_lop(test_dir, class_name):
    normalized_name = chuan_hoa_ten(class_name)

    for folder_name in os.listdir(test_dir):
        folder_path = os.path.join(test_dir, folder_name)

        if (
            os.path.isdir(folder_path)
            and chuan_hoa_ten(folder_name) == normalized_name
        ):
            return folder_name

    return None


def tao_dataset_test(test_dir, classes, img_size, batch_size):
    if not os.path.isdir(test_dir):
        raise FileNotFoundError(
            f"Không tìm thấy thư mục test: {test_dir}"
        )

    folder_names = []
    missing_folders = []

    for class_name in classes:
        folder_name = tim_thu_muc_lop(test_dir, class_name)

        if folder_name is None:
            missing_folders.append(class_name)
        else:
            folder_names.append(folder_name)

    if missing_folders:
        raise ValueError(
            "Thiếu thư mục test cho các lớp: "
            f"{missing_folders}"
        )

    dataset = keras.utils.image_dataset_from_directory(
        test_dir,
        class_names=folder_names,
        label_mode="int",
        image_size=(img_size, img_size),
        batch_size=batch_size,
        shuffle=False,
    )

    ten_anh = [os.path.basename(path) for path in dataset.file_paths]
    return dataset.prefetch(tf.data.AUTOTUNE), ten_anh


def danh_gia_mot_model(model_name, test_dir,img_size=IMG_SIZE,batch_size=BATCH_SIZE):
    if model_name not in MODEL_CONFIG:
        raise ValueError(f"Mô hình không hỗ trợ: {model_name}")

    config = MODEL_CONFIG[model_name]
    model_path = config["model"]

    if not os.path.isfile(model_path):
        raise FileNotFoundError(
            f"Chưa có mô hình tại: {model_path}"
        )

    classes = doc_danh_sach_lop(config["classes"])
    test_dataset, ten_anh = tao_dataset_test(
        test_dir,
        classes,
        img_size,
        batch_size,
    )

    model = keras.models.load_model(model_path)
    model.summary()
    y_true = np.concatenate(
        [labels.numpy() for _, labels in test_dataset],
        axis=0,
    )

    probabilities = model.predict(test_dataset, verbose=0)

    if probabilities.ndim != 2:
        raise ValueError("Mô hình không trả về xác suất 2 chiều")

    if probabilities.shape[1] != len(classes):
        raise ValueError(
            f"Model có {probabilities.shape[1]} đầu ra "
            f"nhưng file lớp có {len(classes)} lớp"
        )

    y_pred = np.argmax(probabilities, axis=1)
    label_indexes = list(range(len(classes)))

    chi_tiet_anh = []
    for i, (ten, that, doan) in enumerate(zip(ten_anh, y_true, y_pred)):
        chi_tiet_anh.append({
            "file": ten,
            "lop_that": classes[int(that)],
            "lop_du_doan": classes[int(doan)],
            "dung": bool(that == doan),
            "do_tin_cay": float(probabilities[i][doan]),
    })
    
    report = classification_report(
        y_true,
        y_pred,
        labels=label_indexes,
        target_names=classes,
        output_dict=True,
        zero_division=0,
    )

    per_class = {}

    for class_name in classes:
        scores = report[class_name]
        rule_info = lay_thong_tin(class_name)

        per_class[class_name] = {
            "precision": float(scores["precision"]),
            "recall": float(scores["recall"]),
            "f1_score": float(scores["f1-score"]),
            "support": int(scores["support"]),
            "hinh_dang": rule_info.get("hinh_dang", ""),
            "mau_vet_benh": rule_info.get("mau_vet_benh", ""),
            "vi_tri_tren_la": rule_info.get(
                "vi_tri_tren_la",
                "",
            ),
        }

    cm = confusion_matrix(
        y_true,
        y_pred,
        labels=label_indexes,
    )

    return {
        "model": model_name,
        "model_path": os.path.relpath(model_path, PROJECT_ROOT),
        "number_of_test_images": int(len(y_true)),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "macro_avg": {
            "precision": float(report["macro avg"]["precision"]),
            "recall": float(report["macro avg"]["recall"]),
            "f1_score": float(report["macro avg"]["f1-score"]),
        },
        "weighted_avg": {
            "precision": float(report["weighted avg"]["precision"]),
            "recall": float(report["weighted avg"]["recall"]),
            "f1_score": float(report["weighted avg"]["f1-score"]),
        },
        "classes": classes,
        "per_class": per_class,
        "confusion_matrix": cm.tolist(),
        "predictions": chi_tiet_anh
    }

parser = argparse.ArgumentParser(
    description="Đánh giá mô hình phân loại bệnh lá lúa"
)
parser.add_argument(
    "--test_dir",
    default=DEFAULT_TEST_DIR,
    help="Thư mục ảnh test nằm trong data/sample/model",
)
parser.add_argument(
    "--model",
    choices=["all", "cnn", "mobilenetv2"],
    default="all",
)
parser.add_argument("--img_size", type=int, default=IMG_SIZE)
parser.add_argument("--batch_size", type=int, default=BATCH_SIZE)
parser.add_argument(
    "--output",
    default=os.path.join(
        PROJECT_ROOT,
        "models",
        "model_evaluation.json",
    ),
)

args = parser.parse_args()

model_names = (
    ["cnn", "mobilenetv2"]
    if args.model == "all"
    else [args.model]
)

results = {}

for model_name in model_names:
    print(f"\nĐang đánh giá: {model_name}")

    result = danh_gia_mot_model(
        model_name,
        args.test_dir,
        args.img_size,
        args.batch_size,
    )
    results[model_name] = result

    print(f"Accuracy: {result['accuracy']:.4f}")
    print(
        f"Macro F1: "
        f"{result['macro_avg']['f1_score']:.4f}"
    )
    print(
        f"Weighted F1: "
        f"{result['weighted_avg']['f1_score']:.4f}"
    )

    print("\nLớp | Precision | Recall | F1 | Support")

    for class_name, scores in result["per_class"].items():
        print(
            f"{class_name} | "
            f"{scores['precision']:.4f} | "
            f"{scores['recall']:.4f} | "
            f"{scores['f1_score']:.4f} | "
            f"{scores['support']}"
        )

    print("\nChi tiết từng ảnh:")
    for item in result["predictions"]:
        kq = "Đúng" if item["dung"] else "Sai"
        print(
            f"{kq} | {item['file']} | "
            f"{item['lop_that']} | "
            f"{item['lop_du_doan']} "
            f"({item['do_tin_cay']:.2%})"
        )
    
    print("\nConfusion matrix:")
    print(np.asarray(result["confusion_matrix"]))
