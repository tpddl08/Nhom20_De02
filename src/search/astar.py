OBSTACLE = 2  # giá trị chướng ngại vật trong mapgrid
CHARGING = 1  # trạm sạc
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def state_key(state):
    return (
        state["position"],
        state["medicine"],
        state["battery"],
        frozenset(state["completed"]),
    )


def astar_search(problem, root, key=state_key, max_expansions=1_000_000):
    nodes = {key(root): (root, None)}
    g = {key(root): 0}
    closed = set()

    open_list = [(problem.heuristic(root), 0, 0, root)]
    count = 1

    while open_list:
        best_index = 0
        for i in range(1, len(open_list)):
            if open_list[i][0] < open_list[best_index][0]:
                best_index = i
            elif (open_list[i][0] == open_list[best_index][0]
                  and open_list[i][1] < open_list[best_index][1]):
                best_index = i

        _, gcost, _, state = open_list.pop(best_index)
        k = key(state)

        if gcost != g[k]:
            continue

        if problem.isgoal(state):
            return _rebuild_path(nodes, k)

        if k in closed:
            continue

        closed.add(k)

        if len(closed) > max_expansions:
            return None

        for nxt in problem.gennextstate(state):
            nk = key(nxt)
            ng = gcost + problem.cost(state, nxt)

            if ng < g.get(nk, float("inf")):
                g[nk] = ng
                nodes[nk] = (nxt, k)
                closed.discard(nk)

                open_list.append((
                    ng + problem.heuristic(nxt),
                    ng,
                    count,
                    nxt
                ))
                count += 1

    return None


def _rebuild_path(nodes, k):
    path = []
    while k is not None:
        state, parent = nodes[k]
        path.append(state)
        k = parent
    return path[::-1]


def _passable(mapgrid, cell):
    r, c = cell
    return (
        0 <= r < mapgrid.shape[0]
        and 0 <= c < mapgrid.shape[1]
        and mapgrid[r, c] != OBSTACLE
    )


def grid_astar(mapgrid, start, goal):
    start, goal = tuple(start), tuple(goal)

    if not (_passable(mapgrid, start) and _passable(mapgrid, goal)):
        return None

    def h(p):
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1])

    g = {start: 0}
    parent = {start: None}
    closed = set()

    open_list = [(h(start), 0, 0, start)]
    count = 1

    while open_list:
        best_index = 0
        for i in range(1, len(open_list)):
            if open_list[i][0] < open_list[best_index][0]:
                best_index = i
            elif (open_list[i][0] == open_list[best_index][0]
                  and open_list[i][1] < open_list[best_index][1]):
                best_index = i

        _, gc, _, p = open_list.pop(best_index)

        if p in closed:
            continue

        if p == goal:
            path = []
            while p is not None:
                path.append(p)
                p = parent[p]
            return path[::-1]

        closed.add(p)

        for dr, dc in DIRECTIONS:
            q = (p[0] + dr, p[1] + dc)

            if q in closed or not _passable(mapgrid, q):
                continue

            ng = gc + 1

            if ng < g.get(q, float("inf")):
                g[q] = ng
                parent[q] = p

                open_list.append((
                    ng + h(q),
                    ng,
                    count,
                    q
                ))
                count += 1

    return None


def bfs_distances(mapgrid, source):
    source = tuple(source)

    if not _passable(mapgrid, source):
        return {}

    dist = {source: 0}
    queue = [source]
    front = 0

    while front < len(queue):
        p = queue[front]
        front += 1

        for dr, dc in DIRECTIONS:
            q = (p[0] + dr, p[1] + dc)

            if q not in dist and _passable(mapgrid, q):
                dist[q] = dist[p] + 1
                queue.append(q)

    return dist


# Không đến được thì giá trị là vô cùng
def distance_matrix(mapgrid, points):
    points = [tuple(p) for p in points]
    M = [[float("inf")] * len(points) for _ in points]

    for i, a in enumerate(points):
        for j, b in enumerate(points):
            if i==j:
                M[i][j] = 0
                continue
            path = grid_astar(mapgrid,a,b)
            if path is not None:
                M[i][j] = len(path) - 1
    return M

def stationlist(mapgrid):
    return sorted(
        (r, c)
        for r in range(mapgrid.shape[0])
        for c in range(mapgrid.shape[1])
        if mapgrid[r, c] == CHARGING
    )


def simu(order,points, M, tram, p, k, battery, medicine, goback=True):
    position, sum, refill = 0, 0, 0
    route = [0]
    dones = []

    def visitstation():
        nonlocal position, sum, refill, battery, medicine
        cand = [(M[position][s], s) for s in tram if M[position][s] <= battery]
        if not cand:
            return False
        d, s = min(cand)
        sum += d
        position = s
        route.append(s)
        battery, medicine = p, k
        refill += 1
        return True

    def goto(goal, check=True, ve=False):
        nonlocal position, sum, battery
        d = M[position][goal]
        thieu = d > battery
        ket = False

        if not thieu and check and (battery < p or medicine < k):
            con_lai = battery - d
            ket = not (any(M[goal][s] <= con_lai for s in tram)
                       or (ve and M[goal][0] <= con_lai))

        if thieu or ket:
            if visitstation():
                d = M[position][goal]
                if d > battery:
                    return False
            elif thieu:
                return False

        sum += d
        battery -= d
        position = goal
        route.append(goal)
        return True

    ok = True
    for i in order:
        cuoi = (i == order[-1])
        if (medicine <= 0 and not visitstation()) or not goto(i, check=(not cuoi or goback), ve=(cuoi and goback)):
            ok = False
            break
        medicine -= 1
        dones.append(i)

    if ok and goback and position != 0:
        ok = goto(0, check=False)

    return {
        "success": ok,
        "message": "Hoàn thành" if ok else "Không đủ pin hoặc thuốc hoặc không đến được ô",
        "order": [points[i] for i in route],
        "distance": sum,
        "position": points[position],
        "battery": battery,
        "medicine": medicine,
        "completed": {points[i] for i in dones},
        "refilltime": refill,
    }
