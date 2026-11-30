import argparse
import json
import os

import tensorflow as tf
from tensorflow import keras
from ket_qua_benh import lay_thong_tin

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_DATA_DIR = os.path.join(PROJECT_ROOT, "data", "sample","train")
MODEL_DIR = os.path.join(PROJECT_ROOT, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "mobilenetv2.keras")
CLASSES_JSON_PATH = os.path.join(PROJECT_ROOT, "src", "model","classes.json")

IMG_SIZE = 224
VAL_SPLIT = 0.2
SEED = 42


def doc_tham_so():
    """Đọc tham số dòng lệnh."""
    p = argparse.ArgumentParser()
    p.add_argument("--image", type=str, default=None)
    p.add_argument(
        "--data_dir",
        type=str,
        default=DEFAULT_DATA_DIR,
    )
    p.add_argument("--img_size", type=int, default=IMG_SIZE)
    p.add_argument("--batch_size", type=int, default=32)
    p.add_argument(
        "--epochs",
        type=int,
        default=10,
    )
    p.add_argument(
        "--fine_tune_epochs",
        type=int,
        default=10,
    )
    p.add_argument(
        "--fine_tune_at",
        type=int,
        default=100,
    )
    p.add_argument(
        "--lr",
        type=float,
        default=1e-3,
    )
    p.add_argument(
        "--fine_tune_lr",
        type=float,
        default=1e-5,
    )
    return p.parse_args()


def nap_du_lieu(data_dir, img_size, batch_size):
    if not os.path.isdir(data_dir):
        raise FileNotFoundError(
            f"Không tìm thấy thư mục dữ liệu huấn luyện: {data_dir}\n"
        )

    chung = dict(
        directory=data_dir,
        validation_split=VAL_SPLIT,
        seed=SEED,
        image_size=(img_size, img_size),
        batch_size=batch_size,
        label_mode="categorical",
    )
    train_ds = keras.utils.image_dataset_from_directory(
        subset="training", **chung
    )
    val_ds = keras.utils.image_dataset_from_directory(
        subset="validation", **chung
    )

    ten_lop = train_ds.class_names
    train_ds = train_ds.prefetch(tf.data.AUTOTUNE)
    val_ds = val_ds.prefetch(tf.data.AUTOTUNE)
    return train_ds, val_ds, ten_lop


def xay_model(so_lop, img_size):
    """Tạo model: augmentation -> preprocess -> MobileNetV2 -> phân loại."""
    base = keras.applications.MobileNetV2(
        input_shape=(img_size, img_size, 3),
        include_top=False,
        weights="imagenet",
    )
    base.trainable = False

    aug = keras.Sequential(
        [
            keras.layers.RandomFlip("horizontal_and_vertical"),
            keras.layers.RandomRotation(0.1),
            keras.layers.RandomZoom(0.1),
            keras.layers.RandomBrightness(factor=0.2),
        ],
        name="augmentation",
    )

    inputs = keras.Input(shape=(img_size, img_size, 3))
    x = aug(inputs)
    x = keras.applications.mobilenet_v2.preprocess_input(x)
    x = base(x, training=False)
    x = keras.layers.GlobalAveragePooling2D()(x)
    x = keras.layers.Dropout(0.3)(x)
    outputs = keras.layers.Dense(so_lop, activation="softmax")(x)
    return keras.Model(inputs, outputs), base


def tao_callbacks():
    """Lưu model tốt nhất theo val_accuracy, dừng sớm và giảm lr khi chững."""
    return [
        keras.callbacks.ModelCheckpoint(
            MODEL_PATH, monitor="val_accuracy", save_best_only=True
        ),
        keras.callbacks.EarlyStopping(
            monitor="val_loss", patience=5, restore_best_weights=True
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss", factor=0.3, patience=2
        ),
    ]

def du_doan(image_path):
    """Dự đoán một ảnh, trả về lớp, độ tin cậy và 3 trường từ rules.py."""
    if not os.path.isfile(MODEL_PATH):
        raise FileNotFoundError(f"Chưa có mô hình tại {MODEL_PATH}. Hãy huấn luyện trước.")
    model = keras.models.load_model(MODEL_PATH)
    with open(CLASSES_JSON_PATH, encoding="utf-8") as f:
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

def main():
    args = doc_tham_so()
    if args.image:
        print(json.dumps(du_doan(args.image), ensure_ascii=False, indent=2))
        return
    print("TensorFlow:", tf.__version__)
    print("Đọc dữ liệu từ:", args.data_dir)
    os.makedirs(MODEL_DIR, exist_ok=True)

    train_ds, val_ds, ten_lop = nap_du_lieu(
        args.data_dir, args.img_size, args.batch_size
    )
    print("Các lớp:", ten_lop)

    with open(CLASSES_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(ten_lop, f, ensure_ascii=False, indent=2)

    model, base = xay_model(len(ten_lop), args.img_size)
    callbacks = tao_callbacks()

    # Giai đoạn 1: huấn luyện phần đầu phân loại
    model.compile(
        optimizer=keras.optimizers.Adam(args.lr),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=args.epochs,
        callbacks=callbacks,
    )

    # Giai đoạn 2: fine-tune các layer cuối của backbone
    if args.fine_tune_epochs > 0:
        base.trainable = True
        for layer in base.layers[: args.fine_tune_at]:
            layer.trainable = False

        model.compile(
            optimizer=keras.optimizers.Adam(args.fine_tune_lr),
            loss="categorical_crossentropy",
            metrics=["accuracy"],
        )
        model.fit(
            train_ds,
            validation_data=val_ds,
            epochs=args.epochs + args.fine_tune_epochs,
            initial_epoch=args.epochs,
            callbacks=callbacks,
        )

    loss, acc = model.evaluate(val_ds)
    print(f"Validation loss={loss:.4f}, accuracy={acc:.4f}")
    print("XONG. Model tại:", MODEL_PATH)


if __name__ == "__main__":
    main()
