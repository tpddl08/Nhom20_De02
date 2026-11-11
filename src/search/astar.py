import heapq
import itertools
import math
from collections import deque

import numpy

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


# problem cần có: gennextstate, cost, heuristic, isgoal (giống class DRONE)
def astar_search(problem, root, key=state_key, max_expansions=1_000_000):
    counter = itertools.count()
    nodes = {key(root): (root, None)}
    g = {key(root): 0}
    closed = set()

    heap = [(problem.heuristic(root), 0, next(counter), root)]

    while heap:
        _, gcost, _, state = heapq.heappop(heap)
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

            if ng < g.get(nk, math.inf):
                g[nk] = ng
                nodes[nk] = (nxt, k)

                closed.discard(nk)

                heapq.heappush(
                    heap,
                    (ng + problem.heuristic(nxt), ng, next(counter), nxt)
                )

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

    counter = itertools.count()
    g = {start: 0}
    parent = {start: None}
    closed = set()
    heap = [(h(start), 0, next(counter), start)]

    while heap:
        _, gc, _, p = heapq.heappop(heap)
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
            if ng < g.get(q, math.inf):
                g[q] = ng
                parent[q] = p
                heapq.heappush(heap, (ng + h(q), ng, next(counter), q))
    return None


def bfs_distances(mapgrid, source):
    source = tuple(source)
    if not _passable(mapgrid, source):
        return {}
    dist = {source: 0}
    queue = deque([source])
    while queue:
        p = queue.popleft()
        for dr, dc in DIRECTIONS:
            q = (p[0] + dr, p[1] + dc)
            if q not in dist and _passable(mapgrid, q):
                dist[q] = dist[p] + 1
                queue.append(q)
    return dist


# không đến được thì giá trị là inf
def distance_matrix(mapgrid, points):
    points = [tuple(p) for p in points]
    n = len(points)
    M = numpy.full((n, n), numpy.inf)
    for i, a in enumerate(points):
        dist = bfs_distances(mapgrid, a)
        for j, b in enumerate(points):
            if b in dist:
                M[i, j] = dist[b]
    return M
