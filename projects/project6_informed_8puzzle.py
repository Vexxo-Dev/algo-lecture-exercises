"""Informed search project: 8-puzzle solved with A* (Lecture - Informed Search).

State is a tuple of 9 ints (0 = blank). Goal: 1 2 3 / 4 5 6 / 7 8 0.
Heuristics:
  h1 = number of misplaced tiles (Hamming)
  h2 = sum of Manhattan distances of tiles to goal
"""

import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def neighbors(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    moves = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            lst = list(state)
            lst[i], lst[j] = lst[j], lst[i]
            moves.append(tuple(lst))
    return moves


def h1(state):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != GOAL[i])


def h2(state):
    total = 0
    for idx, val in enumerate(state):
        if val == 0:
            continue
        gr, gc = divmod(val - 1, 3)
        r, c = divmod(idx, 3)
        total += abs(r - gr) + abs(c - gc)
    return total


def astar(start, heuristic):
    # returns (path_list, nodes_expanded)
    if start == GOAL:
        return [start], 0
    open_heap = [(heuristic(start), 0, start, None)]
    # g-cost and parent tracking
    g = {start: 0}
    parent = {start: None}
    closed = set()
    expanded = 0
    while open_heap:
        f, gg, state, _ = heapq.heappop(open_heap)
        if state in closed:
            continue
        closed.add(state)
        expanded += 1
        if state == GOAL:
            # rebuild path
            path = []
            cur = state
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path, expanded
        for nb in neighbors(state):
            if nb in closed:
                continue
            ng = g[state] + 1
            if nb not in g or ng < g[nb]:
                g[nb] = ng
                parent[nb] = state
                heapq.heappush(open_heap, (ng + heuristic(nb), ng, nb, None))
    return None, expanded


def print_board(state):
    for i in range(0, 9, 3):
        print(" ".join(str(x) if x != 0 else "_" for x in state[i:i + 3]))


def run_8puzzle():
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    print("=" * 60)
    print("8-Puzzle A* Search")
    print("=" * 60)
    print("Start:")
    print_board(start)
    print("Goal:")
    print_board(GOAL)
    for name, h in (("h1 (misplaced tiles)", h1), ("h2 (Manhattan)", h2)):
        path, expanded = astar(start, h)
        print("-" * 60)
        print(f"Heuristic: {name}")
        print(f"  Solution length: {len(path) - 1} moves")
        print(f"  Nodes expanded: {expanded}")
    print("=" * 60)


if __name__ == "__main__":
    run_8puzzle()
