from astar import distance_matrix, stationlist, simu


def hill_climbing_search(drone, quay_ve=True, max_iterations=500, random_restarts=20, seed=42):
    """
    Tối ưu thứ tự ghé các ô bệnh bằng Hill Climbing.
    - Xét giới hạn pin
    - Xét giới hạn thuốc
    - Tùy chọn quay về vị trí xuất phát
    """

    # Lấy vị trí, pin, thuốc và các ô bệnh từ trạng thái hiện tại của drone.
    start = tuple(drone.rootstate["position"])
    targets = set(drone.targets) - set(drone.rootstate.get("completed", set()))
    battery = drone.rootstate["battery"]
    medicine = drone.rootstate["medicine"]

    # Tạo kết quả thất bại với các thông tin trạng thái hiện tại.
    def fail(message):
        return {
            "success": False,
            "message": message,
            "order": [start],
            "distance": 0,
            "position": start,
            "battery": battery,
            "medicine": medicine,
            "completed": set(drone.rootstate.get("completed", set()))
        }

    # Nếu không còn ô bệnh thì không cần tìm thứ tự.
    if not targets:
        return {
            "success": True,
            "message": "Không còn ô bệnh nào cần xử lý.",
            "order": [start],
            "distance": 0,
            "position": start,
            "battery": battery,
            "medicine": medicine,
            "completed": set(drone.rootstate.get("completed", set()))
        }

    # Tạo ma trận khoảng cách giữa điểm xuất phát và các ô bệnh.
    points = [start] + sorted(targets) + stationlist(drone.map)
    dist = distance_matrix(drone.map, points)

    # Ánh xạ mỗi vị trí sang chỉ số tương ứng trong ma trận khoảng cách.
    index_of = {p: i for i, p in enumerate(points)}
    stationidx = list(range(len(targets)+1, len(points)))

    def evaluate_order(order):
        order = list(order)
        if len(order) != len(targets):
            return None
        if set(order) != targets:
            return None
        
        kq = simu([index_of[c] for c in order], points, dist, stationidx,
                      drone.maxbattery, drone.maxmedicine, battery, medicine, quay_ve)
        return kq if kq["success"] else None

    # Bộ sinh số giả ngẫu nhiên (LCG), không cần import thư viện random.
    lcg_state = [seed]

    def next_int(n):
        """Trả về số nguyên trong khoảng [0, n)."""
        lcg_state[0] = (1103515245 * lcg_state[0] + 12345) % (2 ** 31)
        return (lcg_state[0] >> 8) % n

    # Tạo thứ tự ban đầu; có thể chọn gần nhất hoặc chọn ngẫu nhiên trong nhóm gần.
    def build_feasible_seed(randomized=False):
        remaining = set(targets)
        current_pos = start
        current_battery = battery
        order = []

        while remaining:
            choices = []

            # Chỉ chọn những ô có thể đến được với lượng pin hiện tại.
            for cell in remaining:
                dist_value = dist[index_of[current_pos]][index_of[cell]]
                if dist_value != float("inf"):
                    choices.append((dist_value, cell))

            # Không còn ô nào có thể đến được.
            if not choices:
                return None

            if randomized:
                # Chọn ngẫu nhiên trong tối đa 3 lựa chọn gần nhất.
                choices.sort(key=lambda x: x[0])
                top = choices[:min(3, len(choices))]
                cell = top[next_int(len(top))][1]
            else:
                # Chọn ô gần nhất trong các ô có thể đến được.
                cell = min(choices, key=lambda x: x[0])[1]

            # Cập nhật thứ tự, pin còn lại và vị trí hiện tại.
            order.append(cell)
            remaining.remove(cell)
            current_battery -= dist[index_of[current_pos]][index_of[cell]]
            current_pos = cell

        return order

    best_result = None

    # Thử nhiều thứ tự ban đầu để tăng cơ hội tìm được kết quả tốt hơn.
    for restart in range(random_restarts):
        current_order = build_feasible_seed(randomized=(restart > 0))
        if current_order is None:
            continue

        current_result = evaluate_order(current_order)
        if current_result is None:
            continue

        # Thử đổi chỗ từng cặp ô để tìm thứ tự có quãng đường ngắn hơn.
        improved = True
        while improved:
            improved = False
            best_neighbor = None
            best_neighbor_result = None

            for i in range(len(current_order) - 1):
                for j in range(i + 1, len(current_order)):
                    cand = current_order[:]
                    cand[i], cand[j] = cand[j], cand[i]

                    # Bỏ qua thứ tự không khả thi hoặc không cải thiện quãng đường.
                    result = evaluate_order(cand)
                    if result is None or result["distance"] >= current_result["distance"]:
                        continue

                    # Lưu láng giềng tốt nhất tìm được ở vòng này.
                    if best_neighbor_result is None or result["distance"] < best_neighbor_result["distance"]:
                        best_neighbor = cand
                        best_neighbor_result = result

            # Chuyển sang thứ tự tốt hơn nếu tìm thấy.
            if best_neighbor is not None:
                current_order = best_neighbor
                current_result = best_neighbor_result
                improved = True

        # Lưu kết quả tốt nhất trong các lần khởi tạo.
        if best_result is None or current_result["distance"] < best_result["distance"]:
            best_result = current_result
            best_order = current_order

    # Không có thứ tự nào vượt qua được các giới hạn trong mô phỏng.
    if best_result is None:
        return fail("Không tìm được thứ tự khả thi với pin và thuốc hiện tại.")

    best_result["order"] = best_result["order"]
    best_result["message"] = "Hoàn thành bằng Hill Climbing."
    return best_result
