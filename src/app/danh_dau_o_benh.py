from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as sl

ROOT = Path(__file__).resolve().parents[2]
FILE_MAP = ROOT / "data" / "sample" / "maps.csv"
SIZE = 21

TEN_O = {
    0: "Lúa khỏe / ô trống", 1: "Trạm nạp", 2: "Vật cản",
    -1: "Bệnh mức 1", -2: "Bệnh mức 2", -3: "Bệnh mức 3"
}
MAU_O = {
    0: "#dcfce7", 1: "#93c5fd", 2: "#475569",
    -1: "#fef08a", -2: "#fdba74", -3: "#fca5a5"
}
THAO_TAC = {
    "Đánh dấu bệnh mức 1": -1,
    "Đánh dấu bệnh mức 2": -2,
    "Đánh dấu bệnh mức 3": -3,
    "Bỏ đánh dấu bệnh": 0
}


def tao_ban_do(du_lieu, map_id):
    grid = np.zeros((SIZE, SIZE), dtype=int)
    for _, diem in du_lieu[du_lieu["mapid"] == map_id].iterrows():
        r, c, val = int(diem["row"]), int(diem["col"]), int(diem["val"])
        if not (0 <= r < SIZE and 0 <= c < SIZE):
            raise ValueError(f"Tọa độ ({r}, {c}) nằm ngoài bản đồ.")
        if val not in TEN_O:
            raise ValueError(f"Giá trị ô không hợp lệ: {val}")
        grid[r, c] = val
    return grid


def to_mau(val):
    chu = "white" if val == 2 else "#172033"
    return f"background-color: {MAU_O[val]}; color: {chu}"


def luu_thay_doi(map_id, grid, thong_bao):
    sl.session_state.dd_cac_ban_do[map_id] = grid.copy()
    sl.session_state.dd_phien_ban += 1
    sl.session_state.dd_thong_bao = thong_bao
    sl.rerun()


def main():
    sl.subheader("Đánh dấu ô bệnh trên ruộng")

    try:
        du_lieu = pd.read_csv(FILE_MAP)
        if not {"mapid", "row", "col", "val"}.issubset(du_lieu.columns):
            raise ValueError("File bản đồ thiếu cột mapid, row, col hoặc val.")

        ds_map = sorted(du_lieu["mapid"].dropna().unique().tolist())
        if not ds_map:
            raise ValueError("Chưa có bản đồ trong dữ liệu.")

        map_id = sl.selectbox("Chọn bản đồ", ds_map, key="dd_map_chon")
        grid_goc = tao_ban_do(du_lieu, map_id)
    except (OSError, ValueError, pd.errors.ParserError) as loi:
        sl.error(f"Không đọc được bản đồ: {loi}")
        return None

    # Lưu riêng từng bản đồ trong phiên đang mở.
    if "dd_cac_ban_do" not in sl.session_state:
        sl.session_state.dd_cac_ban_do = {}
    if "dd_phien_ban" not in sl.session_state:
        sl.session_state.dd_phien_ban = 0
    if map_id not in sl.session_state.dd_cac_ban_do:
        sl.session_state.dd_cac_ban_do[map_id] = grid_goc.copy()

    grid = sl.session_state.dd_cac_ban_do[map_id]
    thong_bao = sl.session_state.pop("dd_thong_bao", None)
    if thong_bao:
        sl.success(thong_bao)

    sl.write("Chọn ô trên lưới, chọn thao tác rồi bấm **Áp dụng**.")
    sl.caption("Hàng/cột: 0–20. Kéo thanh cuộn ngang để xem các cột còn lại.")
    sl.markdown(
        "🟩 0: Khỏe/trống · 🟦 1: Trạm nạp · ⬛ 2: Vật cản · "
        "🟨 -1: Mức 1 · 🟧 -2: Mức 2 · 🟥 -3: Mức 3"
    )

    bang = pd.DataFrame(grid, columns=[str(c) for c in range(SIZE)])
    bang.index.name = "Hàng"
    su_kien = sl.dataframe(
        bang.style.map(to_mau),
        key=f"dd_luoi_{map_id}_{sl.session_state.dd_phien_ban}",
        on_select="rerun", selection_mode="single-cell",
        hide_index=False, height=700, row_height=30, width="stretch"
    )

    thao_tac = sl.selectbox("Thao tác", list(THAO_TAC), key="dd_thao_tac")
    cac_o = su_kien.selection.cells

    if cac_o:
        r, c = int(cac_o[0][0]), int(cac_o[0][1])
        sl.info(f"Ô ({r}, {c}): {TEN_O[int(grid[r, c])]}")
    else:
        sl.info("Bạn chưa chọn ô nào.")

    if sl.button("Áp dụng", disabled=not cac_o, key="dd_ap_dung"):
        if grid[r, c] in (1, 2):
            sl.warning("Không được sửa vật cản hoặc trạm nạp.")
        elif grid[r, c] == THAO_TAC[thao_tac]:
            sl.info("Ô đã có đúng giá trị được chọn.")
        else:
            grid_moi = grid.copy()
            grid_moi[r, c] = THAO_TAC[thao_tac]
            luu_thay_doi(map_id, grid_moi, f"Đã cập nhật ô ({r}, {c}).")

    trai, phai = sl.columns(2)
    with trai:
        if sl.button("Xóa toàn bộ ô bệnh", key="dd_xoa_het"):
            grid_moi = grid.copy()
            grid_moi[np.isin(grid_moi, [-1, -2, -3])] = 0
            luu_thay_doi(map_id, grid_moi, "Đã xóa toàn bộ đánh dấu bệnh.")
    with phai:
        if sl.button("Khôi phục bản đồ gốc", key="dd_khoi_phuc"):
            luu_thay_doi(map_id, grid_goc, "Đã khôi phục bản đồ gốc.")

    sl.markdown("### Thống kê ô bệnh")
    for muc, cot in zip([1, 2, 3], sl.columns(3)):
        cot.metric(f"Bệnh mức {muc}", int(np.count_nonzero(grid == -muc)))

    danh_sach = [
        {"Hàng": int(r), "Cột": int(c), "Mức bệnh": -int(grid[r, c])}
        for r, c in np.argwhere(np.isin(grid, [-1, -2, -3]))
    ]
    with sl.expander("Danh sách ô bệnh"):
        sl.dataframe(
            pd.DataFrame(danh_sach, columns=["Hàng", "Cột", "Mức bệnh"]),
            hide_index=True, width="stretch"
        )

    sl.caption("Chỉ lưu trong phiên; tải lại trang có thể mất thay đổi.")
    return grid.copy()


if __name__ == "__main__":
    sl.set_page_config(page_title="Đánh dấu ô bệnh", layout="wide")
    sl.title("BÁC SĨ LÚA — ĐÁNH DẤU Ô BỆNH")
    main()