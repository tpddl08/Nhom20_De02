"""Tích hợp giao diện 2 tab cho app Bác sĩ lúa.

Tab 1: Nhận diện bệnh        -> nhan_dien.main()
Tab 2: Kế hoạch phun thuốc   -> lo_trinh_drone.main()
"""
import os
import sys
from pathlib import Path

import streamlit as sl

ROOT = Path(__file__).resolve().parents[2]
THU_MUC_TIM_KIEM = str(ROOT / "src" / "search")


def _chuan_bi_moi_truong():
    """Đặt thư mục gốc làm cwd và thêm src/search vào sys.path."""
    os.chdir(ROOT)
    if THU_MUC_TIM_KIEM not in sys.path:
        sys.path.insert(0, THU_MUC_TIM_KIEM)


def main():
    """Vẽ tiêu đề và hai tab của app."""
    _chuan_bi_moi_truong()

    sl.title("BÁC SĨ LÚA")
    tab_nhan_dien, tab_lo_trinh = sl.tabs(["Nhận diện bệnh", "Kế hoạch phun thuốc"])

    with tab_nhan_dien:
        # Import tại đây để tab lộ trình không phải nạp TensorFlow/Keras khi khởi động.
        import nhan_dien
        nhan_dien.main()

    with tab_lo_trinh:
        import lo_trinh_drone  # phần lập lộ trình của Tài
        lo_trinh_drone.main()