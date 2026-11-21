from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

try:
    from pgmpy.models import DiscreteBayesianNetwork as BayesNet
except ImportError:
    from pgmpy.models import BayesianNetwork as BayesNet

# 1. BẢNG XÁC SUẤT CÓ ĐIỀU KIỆN

def tao_cpd():
    # Các nút gốc
    cpd_doam = TabularCPD("DoAm", 2, [[0.6], [0.4]],
                          state_names={"DoAm": ["Thap", "Cao"]})
    cpd_nhietdo = TabularCPD("NhietDo", 2, [[0.5], [0.5]],
                             state_names={"NhietDo": ["KhongThichHop", "ThichHop"]})
    cpd_giaidoan = TabularCPD("GiaiDoanSinhTruong", 2, [[0.6], [0.4]],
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
        "TrieuChung", 2, [[0.95, 0.15], [0.05, 0.85]],
        evidence=["BenhDaoOn"], evidence_card=[2],
        state_names={"TrieuChung": ["Khong", "Co"],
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
    # Mạng chỉ dựng đủ để truy vấn (nếu dùng mạng của Tài thì thay ở đây)
    mang = BayesNet([("DoAm", "BenhDaoOn"), ("NhietDo", "BenhDaoOn"),
                     ("GiaiDoanSinhTruong", "BenhDaoOn"), ("BenhDaoOn", "TrieuChung")])
    mang.add_cpds(*tao_cpd())
    assert mang.check_model()

    print("===== BẢNG XÁC SUẤT CÓ ĐIỀU KIỆN =====")
    for cpd in mang.get_cpds():
        print(cpd, "\n")

    suy_dien = VariableElimination(mang)
    print("===== VÍ DỤ TRUY VẤN HẬU NGHIỆM =====")
    truy_van(suy_dien, {"TrieuChung": "Co"},
             "Ví dụ 1: Thấy vết hình thoi trên lá")
    truy_van(suy_dien, {"DoAm": "Cao", "NhietDo": "ThichHop", "TrieuChung": "Co"},
             "Ví dụ 2: Ẩm cao, nhiệt độ thích hợp, có vết hình thoi")
    truy_van(suy_dien, {"DoAm": "Thap", "TrieuChung": "Khong"},
             "Ví dụ 3: Độ ẩm thấp, không có vết hình thoi")


if __name__ == "__main__":
    main()

"""Mạng Bayes chẩn đoán bệnh đạo ôn trên lúa bằng pgmpy.

5 nút:
- humidity (độ ẩm): low, high
- temperature (nhiệt độ): cool_warm (20-28°C), other
- growth_stage (giai đoạn sinh trưởng): tillering_booting (đẻ nhánh - làm đòng), other
- blast_disease (bệnh đạo ôn): no, yes
- diamond_lesion (triệu chứng vết hình thoi): no, yes
"""

from pgmpy.inference import VariableElimination
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD


def build_blast_bayesian_network() -> DiscreteBayesianNetwork:
    """Khởi tạo cấu trúc đồ thị và các bảng xác suất có điều kiện (CPT)."""
    model = DiscreteBayesianNetwork(
        [
            ("humidity", "blast_disease"),
            ("temperature", "blast_disease"),
            ("growth_stage", "blast_disease"),
            ("blast_disease", "diamond_lesion"),
        ]
    )

    # 1. Độ ẩm (P(humidity))
    cpd_humidity = TabularCPD(
        variable="humidity",
        variable_card=2,
        values=[[0.4], [0.6]],
        state_names={"humidity": ["low", "high"]},
    )

    # 2. Nhiệt độ thuận lợi cho đạo ôn (P(temperature))
    cpd_temperature = TabularCPD(
        variable="temperature",
        variable_card=2,
        values=[[0.45], [0.55]],
        state_names={"temperature": ["other", "favorable_20_28C"]},
    )

    # 3. Giai đoạn sinh trưởng nhạy cảm (P(growth_stage))
    cpd_growth_stage = TabularCPD(
        variable="growth_stage",
        variable_card=2,
        values=[[0.5], [0.5]],
        state_names={"growth_stage": ["other", "tillering_booting"]},
    )

    # 4. Bệnh đạo ôn phụ thuộc vào độ ẩm, nhiệt độ, giai đoạn sinh trưởng
    # Thứ tự cột trong pgmpy: biến đầu tiên trong evidence đổi chậm nhất,
    # biến cuối cùng đổi nhanh nhất:
    # (humidity, temperature, growth_stage):
    # (low, other, other), (low, other, tillering_booting),
    # (low, favorable, other), (low, favorable, tillering_booting),
    # (high, other, other), (high, other, tillering_booting),
    # (high, favorable, other), (high, favorable, tillering_booting)
    p_blast_yes = [0.05, 0.12, 0.15, 0.30, 0.20, 0.40, 0.55, 0.85]
    p_blast_no = [round(1.0 - p, 4) for p in p_blast_yes]

    cpd_blast = TabularCPD(
        variable="blast_disease",
        variable_card=2,
        values=[p_blast_no, p_blast_yes],
        evidence=["humidity", "temperature", "growth_stage"],
        evidence_card=[2, 2, 2],
        state_names={
            "blast_disease": ["no", "yes"],
            "humidity": ["low", "high"],
            "temperature": ["other", "favorable_20_28C"],
            "growth_stage": ["other", "tillering_booting"],
        },
    )

    # 5. Triệu chứng vết hình thoi phụ thuộc vào bệnh đạo ôn
    cpd_lesion = TabularCPD(
        variable="diamond_lesion",
        variable_card=2,
        values=[
            [0.92, 0.15],  # diamond_lesion = no
            [0.08, 0.85],  # diamond_lesion = yes
        ],
        evidence=["blast_disease"],
        evidence_card=[2],
        state_names={
            "diamond_lesion": ["no", "yes"],
            "blast_disease": ["no", "yes"],
        },
    )

    model.add_cpds(
        cpd_humidity,
        cpd_temperature,
        cpd_growth_stage,
        cpd_blast,
        cpd_lesion,
    )

    if not model.check_model():
        raise ValueError("Mô hình mạng Bayes không hợp lệ (kiểm tra lại CPD).")

    return model


def run_posterior_queries(model: DiscreteBayesianNetwork) -> None:
    """Chạy một số ví dụ truy vấn xác suất hậu nghiệm."""
    infer = VariableElimination(model)

    # Ví dụ 1: Có triệu chứng vết hình thoi -> xác suất mắc bệnh đạo ôn
    q1 = infer.query(
        variables=["blast_disease"],
        evidence={"diamond_lesion": "yes"},
    )
    print("=== Truy vấn 1: P(blast_disease | diamond_lesion='yes') ===")
    print(q1)

    # Ví dụ 2: Có vết hình thoi, độ ẩm cao, nhiệt độ thuận lợi, giai đoạn đẻ nhánh - làm đòng
    q2 = infer.query(
        variables=["blast_disease"],
        evidence={
            "diamond_lesion": "yes",
            "humidity": "high",
            "temperature": "favorable_20_28C",
            "growth_stage": "tillering_booting",
        },
    )
    print("\n=== Truy vấn 2: P(blast_disease | bằng chứng đầy đủ) ===")
    print(q2)

    # Ví dụ 3: Chỉ biết độ ẩm cao và nhiệt độ thuận lợi -> xác suất xuất hiện vết hình thoi
    q3 = infer.query(
        variables=["diamond_lesion"],
        evidence={
            "humidity": "high",
            "temperature": "favorable_20_28C",
        },
    )
    print("\n=== Truy vấn 3: P(diamond_lesion | humidity='high', temperature='favorable_20_28C') ===")
    print(q3)


if __name__ == "__main__":
    bn_model = build_blast_bayesian_network()
    run_posterior_queries(bn_model)