from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination
from pgmpy.models import DiscreteBayesianNetwork as BayesNet

# 1. BẢNG XÁC SUẤT CÓ ĐIỀU KIỆN

def tao_cpd():
    # Các nút gốc
    cpd_doam = TabularCPD("DoAm", 2, [[0.4], [0.6]],
                          state_names={"DoAm": ["Thap", "Cao"]})
    cpd_nhietdo = TabularCPD("NhietDo", 2, [[0.5], [0.5]],
                             state_names={"NhietDo": ["KhongThichHop", "ThichHop"]})
    cpd_giaidoan = TabularCPD("GiaiDoanSinhTruong", 2, [[0.4], [0.6]],
                              state_names={"GiaiDoanSinhTruong": ["Khac", "DeNhanh_Tro"]})

    # P(BenhDaoOn | DoAm, NhietDo, GiaiDoanSinhTruong): 8 cột = 2*2*2 tổ hợp
    # Thứ tự cột: (Thap,KTH,Khac) (Thap,KTH,DeNhanh_Tro) (Thap,TH,Khac) (Thap,TH,DeNhanh_Tro)
    #             (Cao,KTH,Khac)  (Cao,KTH,DeNhanh_Tro)  (Cao,TH,Khac)  (Cao,TH,DeNhanh_Tro)
    p_co = [0.02, 0.05, 0.05, 0.12, 0.10, 0.20, 0.35, 0.65]
    p_khong = [round(1 - p, 2) for p in p_co]
    cpd_benh = TabularCPD(
        "BenhDaoOn", 2, [p_khong, p_co],
        evidence=["DoAm", "NhietDo", "GiaiDoanSinhTruong"], evidence_card=[2, 2, 2],
        state_names={"BenhDaoOn": ["Khong", "Co"],
                     "DoAm": ["Thap", "Cao"],
                     "NhietDo": ["KhongThichHop", "ThichHop"],
                     "GiaiDoanSinhTruong": ["Khac", "DeNhanh_Tro"]})

    # P(TrieuChung | BenhDaoOn): cột 0 = không bệnh, cột 1 = có bệnh
    cpd_trieuchung = TabularCPD(
        "TrieuChungHinhThoi", 2, [[0.95, 0.15], [0.05, 0.85]],
        evidence=["BenhDaoOn"], evidence_card=[2],
        state_names={"TrieuChungHinhThoi": ["Khong", "Co"],
                     "BenhDaoOn": ["Khong", "Co"]})

    return [cpd_doam, cpd_nhietdo, cpd_giaidoan, cpd_benh, cpd_trieuchung]

# 2. TRUY VẤN XÁC SUẤT HẬU NGHIỆM
def truy_van(suy_dien, bang_chung, mo_ta):
    kq = suy_dien.query(["BenhDaoOn"], evidence=bang_chung, show_progress=False)
    p = kq.get_value(BenhDaoOn="Co")
    print(f"\n{mo_ta}")
    print(f"  Bằng chứng: {bang_chung}")
    print(f"  P(BenhDaoOn = Co | bằng chứng) = {p:.4f} ({p * 100:.2f}%)")


def main():
    mang = BayesNet([("DoAm", "BenhDaoOn"), ("NhietDo", "BenhDaoOn"),
                     ("GiaiDoanSinhTruong", "BenhDaoOn"), ("BenhDaoOn", "TrieuChungHinhThoi")])
    mang.add_cpds(*tao_cpd())
    assert mang.check_model()

    print("===== BẢNG XÁC SUẤT CÓ ĐIỀU KIỆN =====")
    for cpd in mang.get_cpds():
        print(cpd, "\n")

    suy_dien = VariableElimination(mang)
    print("===== VÍ DỤ TRUY VẤN HẬU NGHIỆM =====")
    truy_van(suy_dien, {"TrieuChungHinhThoi": "Co"},
             "Ví dụ 1: Thấy vết hình thoi trên lá")
    truy_van(suy_dien, {"DoAm": "Cao", "NhietDo": "ThichHop", "TrieuChungHinhThoi": "Co"},
             "Ví dụ 2: Ẩm cao, nhiệt độ thích hợp, có vết hình thoi")
    truy_van(suy_dien, {"DoAm": "Thap", "TrieuChungHinhThoi": "Khong"},
             "Ví dụ 3: Độ ẩm thấp, không có vết hình thoi")

main()
