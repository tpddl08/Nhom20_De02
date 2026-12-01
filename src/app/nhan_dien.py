import streamlit as sl
import json
import numpy
from pathlib import Path
from keras.models import load_model
from keras.utils import load_img, img_to_array

ROOT = Path(__file__).resolve().parents[2]
with open(ROOT/"src"/"model"/"classes.json", encoding="utf-8") as f:
    classes=json.load(f)

model=load_model(ROOT/"models"/"cnn_tu_thiet_ke.keras")


def main():
    sl.text("Vui lòng tải ảnh lên để nhận diện bệnh!")
    file = sl.file_uploader("Tải ảnh lên", type=["png","jpg","jpeg"])

    if file is not None:
        sl.image(file)

        if sl.button("Nhận diện"):
            img=load_img(file, target_size=(224,224))
            arr=img_to_array(img)
            arr=numpy.expand_dims(arr,axis=0)

            kq=model.predict(arr)[0]
            lop_du_doan =classes[numpy.argmax(kq)]
            do_tin_cay=numpy.max(kq)

            sl.write(lop_du_doan)
            sl.write(do_tin_cay)






