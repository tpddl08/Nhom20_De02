import streamlit as sl
import json
import numpy
from pathlib import Path
from keras.models import load_model
from keras.utils import load_img, img_to_array
import hoi_dap_trieu_chung

ROOT = Path(__file__).resolve().parents[2]
with open(ROOT/"src"/"model"/"classes.json", encoding="utf-8") as f:
    classes=json.load(f)

model=load_model(ROOT/"models"/"cnn_tu_thiet_ke.keras")


CNN_SANG_LUAT = {
    "Leaf_Blast": "Bệnh Đạo ôn",
    "Sheath_Blight": "Bệnh Khô vằn",
    "Brown_Spot": "Bệnh Đốm nâu",
    "Bacterial_Leaf_Blight": "Bệnh Bạc lá lúa",
}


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

            sl.write(CNN_SANG_LUAT.get(lop_du_doan))
            sl.write(do_tin_cay)
            # Cảnh báo khi kết quả chưa rõ ràng
            if do_tin_cay < 0.5:
                sl.warning("Mô hình không chắc đây là bệnh nào nên kết quả có thể sai sót. Bạn thử chụp lại lá rõ hơn, hoặc hỏi thêm cán bộ khuyến nông.")

            # Top 3 bệnh có xác suất cao nhất
            top3_idx = numpy.argsort(kq)[::-1][:3]
            sl.session_state["top3_cnn"] = [classes[i] for i in top3_idx]
            sl.subheader("Top 3 bệnh có khả năng cao nhất")
            for i, idx in enumerate(top3_idx, start=1):
                ten_benh = classes[idx]
                xac_suat = float(kq[idx])
                sl.write(f"**{i}. {CNN_SANG_LUAT.get(ten_benh)}** — {xac_suat * 100:.2f}%")
                sl.progress(xac_suat)

            sl.caption("Kết quả chỉ để tham khảo.")

    sl.divider()
    hoi_dap_trieu_chung.main(sl.session_state.get("top3_cnn", []))
