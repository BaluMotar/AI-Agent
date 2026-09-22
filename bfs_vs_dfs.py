from collections import deque
from timeit import repeat

GRID_SIZE = 80
START = (0, 0)
GOAL = (GRID_SIZE - 1, GRID_SIZE - 1)
DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def neighbors(node):
    r, c = node
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < GRID_SIZE and 0 <= nc < GRID_SIZE:
            yield nr, nc

def bfs():
    queue = deque([START])
    visited = {START}
    expanded = 0

    while queue:
        node = queue.popleft()
        expanded += 1

        if node == GOAL:
            return expanded

        for nxt in neighbors(node):
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

    return expanded

def dfs():
    stack = [START]
    visited = set()
    expanded = 0

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        visited.add(node)
        expanded += 1

        if node == GOAL:
            return expanded

        for nxt in reversed(list(neighbors(node))):
            if nxt not in visited:
                stack.append(nxt)

    return expanded

def profile(function, runs=5):
    times = repeat(function, repeat=runs, number=1)
    return (sum(times) / runs) * 1000, function()

if __name__ == "__main__":
    bfs_time, bfs_nodes = profile(bfs)
    dfs_time, dfs_nodes = profile(dfs)

    print("SLE-2: BFS vs DFS Profiling")
    print(f"Grid: {GRID_SIZE} x {GRID_SIZE}")
    print(f"{'Metric':<22}{'BFS':>15}{'DFS':>15}")
    print("-" * 52)
    print(f"{'Average time (ms)':<22}{bfs_time:>15.3f}{dfs_time:>15.3f}")
    print(f"{'Nodes expanded':<22}{bfs_nodes:>15}{dfs_nodes:>15}")
