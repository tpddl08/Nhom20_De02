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
        dist = bfs_distances(mapgrid, a)

        for j, b in enumerate(points):
            if b in dist:
                M[i][j] = dist[b]

    return M
