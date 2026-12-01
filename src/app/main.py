import streamlit as sl
import nhan_dien

sl.title("BÁC SĨ LÚA")
tab1,tab2 = sl.tabs(["Nhận diện bệnh","Kế hoạch phun thuốc"])

with tab1:
    nhan_dien.main()



