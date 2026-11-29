# Lấy 3 trường hinh_dang, mau_vet_benh, vi_tri_tren_la từ src/rules/rules.py.
# Dùng chung cho cả mô hình CNN và MobileNetV2.
import importlib.util
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RULES_PATH = os.path.join(ROOT_DIR, "src", "rules", "rules.py")

_spec = importlib.util.spec_from_file_location("rules_tap_luat", RULES_PATH)
_rules = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_rules)
TAP_LUAT = _rules.tap_luat

# Tên lớp trong dữ liệu -> tên bệnh trong rules.py
BENH_THEO_LOP = {
    "Bacterial Leaf Blight": "Bệnh Bạc lá lúa",
    "Brown Spot": "Bệnh Đốm nâu",
    "Healthy Rice Leaf": None,      # không có luật cho lá khỏe
    "Leaf Blast": "Bệnh Đạo ôn",
    "Sheath Blight": "Bệnh Khô vằn",
}

TRUONG_BAT_BUOC = ("hinh_dang", "mau_vet_benh", "vi_tri_tren_la")


def lay_thong_tin(ten_lop):
    """Trả về 3 trường bắt buộc của lớp, lấy từ rules.py.

    Chấp nhận cả tên có khoảng trắng (Brown Spot) và có gạch dưới (Brown_Spot).
    Lớp không có luật (Healthy Rice Leaf) trả về chuỗi rỗng.
    """
    ten_chuan = ten_lop.replace("_", " ")
    ten_benh = BENH_THEO_LOP.get(ten_chuan)
    luat = None
    if ten_benh is not None:
        luat = next((r for r in TAP_LUAT if r["benh_nghi_ngo"] == ten_benh), None)
    if luat is None:
        return {t: "" for t in TRUONG_BAT_BUOC}
    return {t: luat[t] for t in TRUONG_BAT_BUOC}
