import importlib
import time
import streamlit as sl
from drone import DRONE
from hill_climbing import hill_climbing_search


def lay_ban_do(map_id="map02"):
    map_mod = importlib.import_module("map")
    df = map_mod.rf
    filtered = df[df["mapid"] == map_id]
    grid = map_mod.numpy.zeros((map_mod.mapsize, map_mod.mapsize), dtype=int)
    for _, point in filtered.iterrows():
        grid[int(point["row"]), int(point["col"])] = int(point["val"])
    return grid, sorted(df["mapid"].dropna().unique().tolist())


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


def main():
    sl.subheader("Lập và hiển thị lộ trình drone")

    if "drone_result" not in sl.session_state:
        sl.session_state.drone_result = None
    if "drone_map" not in sl.session_state:
        sl.session_state.drone_map = None

    grid_mac_dinh, ds_map = lay_ban_do("map02")
    map_chon = sl.selectbox("Chọn bản đồ", ds_map if ds_map else ["map02"])
    grid, _ = lay_ban_do(map_chon)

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
        sl.session_state.drone_map = grid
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

    step_num = sl.slider("Bước hiện tại", min_value=1, max_value=len(order), value=1)
    auto_play = sl.checkbox("Tự động chạy từng bước")
    delay = sl.number_input("Độ trễ mỗi bước (giây)", min_value=0.1, max_value=5.0, value=0.5, step=0.1)

    khung_hien_thi = sl.empty()
    khung_chi_so = sl.empty()

    if auto_play:
        for idx in range(len(order)):
            khung_hien_thi.write(f"Đang chạy bước {idx + 1}/{len(order)} — Điểm: {order[idx]}")
            khung_chi_so.json(dinh_dang_buoc_order(order, idx, len(order), ket_qua))
            time.sleep(delay)
    else:
        idx = step_num - 1
        khung_hien_thi.write(f"Hiển thị bước {step_num}/{len(order)} — Điểm: {order[idx]}")
        khung_chi_so.json(dinh_dang_buoc_order(order, idx, len(order), ket_qua))