import json
import os

from tensorflow import keras

SRC_MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SRC_MODEL_DIR, "..", ".."))
MODEL_DIR = os.path.join(ROOT_DIR, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "cnn_tu_thiet_ke.keras")
CLASSES_PATH = os.path.join(MODEL_DIR, "cnn_classes.json")

CLASSES = [
    "Bacterial Leaf Blight",
    "Brown Spot",
    "Healthy Rice Leaf",
    "Leaf Blast",
    "Sheath Blight",
]
IMG_SIZE = 224
EPOCHS = 30
LEARNING_RATE = 1e-3


def xay_dung_mo_hinh(so_lop):
    """CNN tự thiết kế: 3 khối Conv-Pool, sau đó là lớp Dense. Không dùng mô hình pretrained."""
    return keras.Sequential([
        keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3)),
        keras.layers.Rescaling(1.0 / 255),
        keras.layers.RandomFlip("horizontal_and_vertical"),
        keras.layers.RandomRotation(0.1),

        keras.layers.Conv2D(32, 3, activation="relu"),
        keras.layers.MaxPooling2D(),
        keras.layers.Conv2D(64, 3, activation="relu"),
        keras.layers.MaxPooling2D(),
        keras.layers.Conv2D(128, 3, activation="relu"),
        keras.layers.MaxPooling2D(),

        keras.layers.Flatten(),
        keras.layers.Dense(128, activation="relu"),
        keras.layers.Dropout(0.5),
        keras.layers.Dense(so_lop, activation="softmax"),
    ])


def huan_luyen_cnn(train_ds, val_ds, test_ds):
    """Huấn luyện, đánh giá và lưu CNN tự thiết kế.

    train_ds, val_ds, test_ds: tf.data.Dataset với label_mode="int",
    ảnh 224x224x3, thứ tự nhãn khớp với CLASSES.
    """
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
    return model