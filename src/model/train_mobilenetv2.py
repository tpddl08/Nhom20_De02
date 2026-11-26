# Huấn luyện MobileNetV2 (transfer learning) phân loại bệnh lá lúa
#
# Đầu vào : Thư mục ảnh ngoài dự án (mặc định: C:\Users\Admin\RiceLeafDataset\Train\<Ten_lop>\*.jpg)
# Đầu ra  : models/mobilenetv2.keras          (model tốt nhất theo val_accuracy)
#           models/labels.txt                 (thứ tự lớp dạng text)
#           models/mobilenetv2_classes.json   (thứ tự lớp dạng JSON)
#
# Chạy từ thư mục gốc của dự án:
#     python src/model/train_mobilenetv2.py --epochs 10 --fine_tune_epochs 10
# Hoặc chỉ định thư mục ảnh khác:
#     python src/model/train_mobilenetv2.py --data_dir "C:\Users\Admin\RiceLeafDataset\Train"

import argparse
import json
import os

import tensorflow as tf
from tensorflow import keras

# Thư mục gốc dự án (Nhom20_De02) và thư mục lưu model đầu ra
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_DATA_DIR = r"C:\Users\Admin\RiceLeafDataset\Train"
MODEL_DIR = os.path.join(PROJECT_ROOT, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "mobilenetv2.keras")
LABELS_PATH = os.path.join(MODEL_DIR, "labels.txt")
CLASSES_JSON_PATH = os.path.join(MODEL_DIR, "mobilenetv2_classes.json")

IMG_SIZE = 224
VAL_SPLIT = 0.2
SEED = 42


def doc_tham_so():
    """Đọc tham số dòng lệnh."""
    p = argparse.ArgumentParser()
    p.add_argument(
        "--data_dir",
        type=str,
        default=DEFAULT_DATA_DIR,
        help="Đường dẫn thư mục chứa các thư mục lớp ảnh huấn luyện (nằm ngoài dự án)",
    )
    p.add_argument("--img_size", type=int, default=IMG_SIZE)
    p.add_argument("--batch_size", type=int, default=32)
    p.add_argument(
        "--epochs",
        type=int,
        default=10,
        help="Số epoch giai đoạn 1 (đóng băng backbone)",
    )
    p.add_argument(
        "--fine_tune_epochs",
        type=int,
        default=10,
        help="Số epoch giai đoạn 2 (mở các layer cuối)",
    )
    p.add_argument(
        "--fine_tune_at",
        type=int,
        default=100,
        help="Đóng băng các layer của backbone trước vị trí này",
    )
    p.add_argument(
        "--lr",
        type=float,
        default=1e-3,
        help="Learning rate giai đoạn 1",
    )
    p.add_argument(
        "--fine_tune_lr",
        type=float,
        default=1e-5,
        help="Learning rate giai đoạn 2 (fine-tune)",
    )
    return p.parse_args()


def nap_du_lieu(data_dir, img_size, batch_size):
    """Đọc ảnh từ thư mục bên ngoài dự án và chia train/val."""
    if not os.path.isdir(data_dir):
        raise FileNotFoundError(
            f"Không tìm thấy thư mục dữ liệu huấn luyện: {data_dir}\n"
            "Hãy kiểm tra lại đường dẫn thư mục ảnh nằm ngoài dự án."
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


def main():
    args = doc_tham_so()
    print("TensorFlow:", tf.__version__)
    print("Đọc dữ liệu từ:", args.data_dir)
    os.makedirs(MODEL_DIR, exist_ok=True)

    train_ds, val_ds, ten_lop = nap_du_lieu(
        args.data_dir, args.img_size, args.batch_size
    )
    print("Các lớp:", ten_lop)

    with open(LABELS_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(ten_lop))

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