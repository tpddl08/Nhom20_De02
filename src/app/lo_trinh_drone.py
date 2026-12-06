import time
import streamlit as sl
from drone import DRONE
from hill_climbing import hill_climbing_search
import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

import danh_dau_o_benh
from danh_dau_o_benh import MAU_O


def dinh_dang_buoc_order(order, step_idx, total_steps, ket_qua):
    diem_hien_tai = order[step_idx] if order else None
    da_di = order[: step_idx + 1] if order else []
    return {
        "buoc": f"{step_idx + 1}/{total_steps}",
        "diem_hien_tai": diem_hien_tai,
        "da_di": da_di,
        "tong_quang_duong": ket_qua.get("distance"),
        "pin_cuoi": ket_qua.get("battery"),
        "thuoc_cuoi": ket_qua.get("medicine"),
        "thong_bao": ket_qua.get("message"),
    }

def ve_buoc(grid, da_di, tong_buoc):
    anh = np.array([
        [to_rgb(MAU_O.get(int(v), "#ffffff")) for v in hang]
        for hang in grid
    ])
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.imshow(anh)
    if da_di:
        hang = [p[0] for p in da_di]
        cot = [p[1] for p in da_di]
        ax.plot(cot, hang, color="#1d4ed8", linewidth=2)
        ax.scatter([cot[-1]], [hang[-1]], s=160, color="red", marker="X", zorder=3)
    ax.set_title(f"Bước {len(da_di)}/{tong_buoc}")
    ax.axis("off")
    return fig

def main():
    sl.caption("Mỗi lần thay đổi bản đồ phải bấm 'Áp dụng' -> 'Lập lộ trình' -> 'Chạy hoạt ảnh' để lấy dữ liệu mới nhất!")
    grid = danh_dau_o_benh.main()
    sl.subheader("Lập và hiển thị lộ trình drone")
    if grid is None:
        return
    sl.divider()
    if "drone_grid" not in sl.session_state:
        sl.session_state.drone_grid = None
    if "drone_result" not in sl.session_state:
        sl.session_state.drone_result = None
    if "drone_map" not in sl.session_state:
        sl.session_state.drone_map = None

    max_r = int(grid.shape[0]) - 1
    max_c = int(grid.shape[1]) - 1

    col1, col2, col3 = sl.columns(3)
    with col1:
        start_r = sl.number_input("Hàng xuất phát (r)", min_value=0, max_value=max_r, value=0, step=1)
        start_c = sl.number_input("Cột xuất phát (c)", min_value=0, max_value=max_c, value=0, step=1)
    with col2:
        max_med = sl.number_input("Thuốc tối đa (k)", min_value=1, value=10, step=1)
        init_med = sl.number_input(
            "Thuốc ban đầu", min_value=0, max_value=int(max_med), value=int(max_med), step=1
        )
    with col3:
        max_bat = sl.number_input("Pin tối đa (p)", min_value=1, value=30, step=1)
        init_bat = sl.number_input(
            "Pin ban đầu", min_value=0, max_value=int(max_bat), value=int(max_bat), step=1
        )

    quay_ve = sl.checkbox("Quay về điểm xuất phát", value=True)
    random_restarts = sl.number_input("Số lần khởi tạo lại (random_restarts)", min_value=1, value=20, step=1)
    seed = sl.number_input("Seed", min_value=0, value=42, step=1)

    if sl.button("Lập lộ trình"):
        drone_obj = DRONE(
            start=(int(start_r), int(start_c)),
            medicine=int(init_med),
            battery=int(init_bat),
            mapgird=grid,
            k=int(max_med),
            p=int(max_bat),
        )
        ket_qua = hill_climbing_search(
            drone_obj,
            quay_ve=quay_ve,
            random_restarts=int(random_restarts),
            seed=int(seed),
        )
        sl.session_state.drone_map = grid.copy()
        sl.session_state.drone_result = ket_qua

    ket_qua = sl.session_state.drone_result
    if ket_qua is None:
        sl.info("Chọn tham số và bấm 'Lập lộ trình' để chạy tìm kiếm.")
        return

    if not ket_qua.get("success"):
        sl.warning(ket_qua.get("message", "Không tìm được lộ trình phù hợp."))
        return

    order = ket_qua.get("order", [])
    if not order:
        sl.info("Lộ trình trống.")
        return

    order_len = len(order)
    buoc = sl.number_input("Bước hiện tại", min_value=1, max_value=order_len, value=1, step=1)
    delay = sl.number_input("Độ trễ mỗi bước (giây)", min_value=0.1, max_value=5.0, value=0.5, step=0.1)

    khung_anh = sl.empty()
    khung_chi_so = sl.empty()
    grid_lo_trinh = sl.session_state.drone_map

    if sl.button("Chạy hoạt ảnh"):
        for idx in range(order_len):
            fig = ve_buoc(grid_lo_trinh, order[: idx + 1], order_len)
            khung_anh.pyplot(fig)
            plt.close(fig)
            # khung_chi_so.json(dinh_dang_buoc_order(order, idx, order_len, ket_qua))
            time.sleep(delay)
    else:
        idx = int(buoc) - 1
        fig = ve_buoc(grid_lo_trinh, order[: idx + 1], order_len)
        khung_anh.pyplot(fig)
        plt.close(fig)
        #khung_chi_so.json(dinh_dang_buoc_order(order, idx, order_len, ket_qua))
