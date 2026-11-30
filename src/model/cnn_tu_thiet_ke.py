import argparse
import json
import os
import sys

import tensorflow as tf
from tensorflow import keras

SRC_MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
if SRC_MODEL_DIR not in sys.path:
    sys.path.insert(0, SRC_MODEL_DIR)
from ket_qua_benh import lay_thong_tin

ROOT_DIR = os.path.abspath(os.path.join(SRC_MODEL_DIR, "..", ".."))
DATA_DIR = os.path.join(ROOT_DIR, "data", "sample", "train")
MODEL_DIR = os.path.join(ROOT_DIR, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "cnn_tu_thiet_ke.keras")
CLASSES_PATH = os.path.join(ROOT_DIR, "src", "model" ,"classes.json")

CLASSES = [
    "Bacterial Leaf Blight",
    "Brown Spot",
    "Healthy Rice Leaf",
    "Leaf Blast",
    "Sheath Blight",
]

IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 30
LEARNING_RATE = 1e-3
SEED = 42
VAL_SPLIT = 0.2


def ten_thu_muc(ten_lop):
    return ten_lop.replace(" ", "_")


def tai_du_lieu():
    thieu = [c for c in CLASSES
             if not os.path.isdir(os.path.join(DATA_DIR, ten_thu_muc(c)))]
    if thieu:
        raise FileNotFoundError(f"Thiếu thư mục lớp {thieu} trong {DATA_DIR}")

    chung = dict(
        directory=DATA_DIR,
        class_names=[ten_thu_muc(c) for c in CLASSES],
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        label_mode="int",
        seed=SEED,
        validation_split=VAL_SPLIT,
    )
    train_ds = keras.utils.image_dataset_from_directory(subset="training", **chung)
    rest = keras.utils.image_dataset_from_directory(subset="validation", **chung)

    n_test = int(rest.cardinality()) // 2
    test_ds = rest.take(n_test)
    val_ds = rest.skip(n_test)

    ao = tf.data.AUTOTUNE
    return train_ds.prefetch(ao), val_ds.prefetch(ao), test_ds.prefetch(ao)


def xay_dung_mo_hinh(so_lop):
    return keras.Sequential([
        keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3)),
        keras.layers.Rescaling(1.0 / 255),
        keras.layers.RandomFlip("horizontal_and_vertical"),
        keras.layers.RandomRotation(0.1),
        keras.layers.RandomZoom(0.1),
        keras.layers.RandomBrightness(factor=0.2, value_range=(0,1)),

        keras.layers.Conv2D(32, 3, activation="relu"),
        keras.layers.MaxPooling2D(),
        keras.layers.Conv2D(64, 3, activation="relu"),
        keras.layers.MaxPooling2D(),
        keras.layers.Conv2D(128, 3, activation="relu"),
        keras.layers.MaxPooling2D(),

        keras.layers.GlobalAveragePooling2D(),
        keras.layers.Dense(128, activation="relu"),
        keras.layers.Dropout(0.5),
        keras.layers.Dense(so_lop, activation="softmax"),
    ])


def huan_luyen():
    print("TensorFlow:", tf.__version__)

    train_ds, val_ds, test_ds = tai_du_lieu()

    model = xay_dung_mo_hinh(len(CLASSES))
    model.summary()

    model.compile(
        optimizer=keras.optimizers.Adam(LEARNING_RATE),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    dung_som = keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=5, restore_best_weights=True)
    model.fit(train_ds, validation_data=val_ds,
              epochs=EPOCHS, callbacks=[dung_som])

    loss, acc = model.evaluate(test_ds)
    print(f"Test loss: {loss:.4f} | Test accuracy: {acc:.4f}")

    os.makedirs(MODEL_DIR, exist_ok=True)
    model.save(MODEL_PATH)
    with open(CLASSES_PATH, "w", encoding="utf-8") as f:
        json.dump(CLASSES, f, ensure_ascii=False, indent=2)
    print("Đã lưu mô hình tại:", MODEL_PATH)


def du_doan(image_path):
    """Dự đoán một ảnh, trả về lớp, độ tin cậy và 3 trường từ rules.py."""
    if not os.path.isfile(MODEL_PATH):
        raise FileNotFoundError(f"Chưa có mô hình tại {MODEL_PATH}. Hãy huấn luyện trước.")
    model = keras.models.load_model(MODEL_PATH)
    with open(CLASSES_PATH, encoding="utf-8") as f:
        classes = json.load(f)

    img = keras.utils.load_img(image_path, target_size=(IMG_SIZE, IMG_SIZE))
    arr = keras.utils.img_to_array(img)[None, ...]
    probs = model.predict(arr, verbose=0)[0]
    idx = int(probs.argmax())
    lop = classes[idx]

    return {
        "lop_du_doan": lop,
        "do_tin_cay": float(probs[idx]),
        **lay_thong_tin(lop),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", help="Đường dẫn ảnh cần dự đoán. Nếu không có, sẽ huấn luyện.")
    args = parser.parse_args()
    if args.image:
        print(json.dumps(du_doan(args.image), ensure_ascii=False, indent=2))
    else:
        huan_luyen()
