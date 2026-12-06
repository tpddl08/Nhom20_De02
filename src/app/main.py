import streamlit as sl
import nhan_dien
from pathlib import Path
import sys
import os

ROOT = Path(__file__).resolve().parents[2]
THU_MUC_TIM_KIEM = str(ROOT / "src" / "search")
os.chdir(ROOT)
sys.path.insert(0, THU_MUC_TIM_KIEM)
import lo_trinh_drone

sl.title("BÁC SĨ LÚA")
sl.caption("Sản phẩm của Nhóm 20")
tab1,tab2 = sl.tabs(["Nhận diện bệnh","Kế hoạch phun thuốc"])
with tab1:
    nhan_dien.main()

with tab2:
    lo_trinh_drone.main()

