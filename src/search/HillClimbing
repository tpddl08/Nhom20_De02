from astar import distance_matrix
import random


def hill_climbing_search(drone, quay_ve=True, max_iterations=500, random_restarts=20, seed=42):
    """
    Tối ưu thứ tự ghé các ô bệnh bằng Hill Climbing.
    - Xét giới hạn pin
    - Xét giới hạn thuốc
    - Tùy chọn quay về vị trí xuất phát
    """

    start = tuple(drone.rootstate["position"])
    targets = set(drone.targets) - set(drone.rootstate.get("completed", set()))
    battery = drone.rootstate["battery"]
    medicine = drone.rootstate["medicine"]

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

    if medicine < len(targets):
        return fail("Không đủ thuốc để xử lý tất cả ô bệnh.")

    # Tạo ma trận khoảng cách giữa các điểm
    points = [start] + sorted(targets)
    dist = distance_matrix(drone.map, points)

    # Chuyển vị trí sang index để tính toán nhanh hơn
    index_of = {p: i for i, p in enumerate(points)}
    start_index = index_of[start]

    def evaluate_order(order):
        """
        Kiểm tra một thứ tự xử lý các ô bệnh có khả thi hay không.
        Nếu khả thi, trả về dict chứa thông tin đường đi.
        """
        order = list(order)
        if len(order) != len(targets):
            return None
        if set(order) != targets:
            return None

        current_pos = start
        current_battery = battery
        current_medicine = medicine
        total_distance = 0
        route = [start]
        visited = set()

        for cell in order:
            from_idx = index_of[current_pos]
            to_idx = index_of[cell]

            if dist[from_idx][to_idx] == float("inf"):
                return None

            # Nếu pin không đủ đi tới điểm đó
            if current_battery < dist[from_idx][to_idx]:
                return None

            # Giảm pin khi đi
            current_battery -= dist[from_idx][to_idx]
            total_distance += dist[from_idx][to_idx]
            current_pos = cell
            route.append(cell)

            # Dùng 1 thuốc để xử lý ô bệnh
            if current_medicine <= 0:
                return None
            current_medicine -= 1
            visited.add(cell)

        # Quay về điểm xuất phát nếu cần
        if quay_ve and current_pos != start:
            from_idx = index_of[current_pos]
            to_idx = start_index

            if dist[from_idx][to_idx] == float("inf"):
                return None

            if current_battery < dist[from_idx][to_idx]:
                return None

            current_battery -= dist[from_idx][to_idx]
            total_distance += dist[from_idx][to_idx]
            route.append(start)

        return {
            "success": True,
            "message": "Hoàn thành.",
            "order": route,
            "distance": total_distance,
            "position": current_pos,
            "battery": current_battery,
            "medicine": current_medicine,
            "completed": visited
        }

    # Tạo 1 seed ban đầu hợp lệ
    def build_feasible_seed(randomized=False):
        remaining = set(targets)
        current_pos = start
        current_battery = battery
        order = []

        rng = random.Random(seed + len(order) + random.randint(0, 999999))

        while remaining:
            choices = []

            for cell in remaining:
                dist_value = dist[index_of[current_pos]][index_of[cell]]
                if dist_value != float("inf") and current_battery >= dist_value:
                    choices.append((dist_value, cell))

            if not choices:
                return None

            if randomized:
                # Chọn 1 trong 3 lựa chọn gần nhất để tăng đa dạng
                choices.sort(key=lambda x: x[0])
                pick = random.choice(choices[:min(3, len(choices))])
                cell = pick[1]
            else:
                cell = min(choices, key=lambda x: x[0])[1]

            order.append(cell)
            remaining.remove(cell)
            current_battery -= dist[index_of[current_pos]][index_of[cell]]
            current_pos = cell

        return order

    best_result = None
    best_order = None
    rng = random.Random(seed)

    # Nhiều lần restart để tránh kẹt ở local optimum
    for restart in range(random_restarts):
        current_order = build_feasible_seed(randomized=(restart > 0))
        if current_order is None:
            continue

        current_result = evaluate_order(current_order)
        if current_result is None:
            continue

        improved = True
        while improved:
            improved = False
            best_neighbor = None
            best_neighbor_result = None

            # Tạo các neighbor bằng cách đổi chỗ 2 ô bệnh
            for i in range(len(current_order) - 1):
                for j in range(i + 1, len(current_order)):
                    cand = current_order[:]
                    cand[i], cand[j] = cand[j], cand[i]

                    result = evaluate_order(cand)
                    if result is not None and (best_neighbor_result is None or result["distance"] < best_neighbor_result["distance"]):
                        best_neighbor = cand
                        best_neighbor_result = result

            if best_neighbor is not None:
                current_order = best_neighbor
                current_result = best_neighbor_result
                improved = True

        if best_result is None or current_result["distance"] < best_result["distance"]:
            best_result = current_result
            best_order = current_order

    if best_result is None:
        return fail("Không tìm được thứ tự khả thi với pin và thuốc hiện tại.")

    best_result["order"] = best_result["order"]
    best_result["message"] = "Hoàn thành bằng Hill Climbing."
    return best_result
