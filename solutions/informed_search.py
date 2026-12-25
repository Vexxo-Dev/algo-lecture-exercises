"""Informed search exercises from "Informed Search: Greedy Best-First and A*".

Graph example (nodes S,A,B,C,D,G):
  edges: S-A 2, S-B 2, B-D 4, A-C 2, D-G 5, C-G 3
  heuristic h: S=5, A=4, B=3, C=3, D=2, G=0
Practice:
  1. Compute h1 (misplaced tiles) and h2 (Manhattan) for board 1 2 3 / 4 6 _ / 7 5 8.
  2. Run Greedy and A* if h(D)=0. Is h still admissible?
  3. Why is Hamming distance including the blank not admissible?
"""

import heapq


# ---------- Graph helpers ----------
def make_graph():
    adj = {
        "S": [("A", 2), ("B", 2)],
        "A": [("S", 2), ("C", 2)],
        "B": [("S", 2), ("D", 4)],
        "C": [("A", 2), ("G", 3)],
        "D": [("B", 4), ("G", 5)],
        "G": [("C", 3), ("D", 5)],
    }
    return adj


def greedy_best_first(adj, h, start, goal):
    # returns (path, expanded_count, cost)
    frontier = [(h[start], start)]
    parent = {start: None}
    g = {start: 0}
    expanded = set()
    expanded_count = 0
    while frontier:
        _, u = heapq.heappop(frontier)
        if u in expanded:
            continue
        expanded.add(u)
        expanded_count += 1
        if u == goal:
            # reconstruct
            path = []
            cur = u
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path, expanded_count, g[u]
        for v, w in adj[u]:
            if v in expanded:
                continue
            if v not in parent:
                parent[v] = u
                g[v] = g[u] + w
                heapq.heappush(frontier, (h[v], v))
    return None, expanded_count, float("inf")


def astar(adj, h, start, goal):
    g = {start: 0}
    frontier = [(h[start], start)]  # (f, node)
    parent = {start: None}
    expanded = set()
    expanded_count = 0
    while frontier:
        f, u = heapq.heappop(frontier)
        if u in expanded:
            continue
        expanded.add(u)
        expanded_count += 1
        if u == goal:
            path = []
            cur = u
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path, expanded_count, g[u]
        for v, w in adj[u]:
            if v in expanded:
                continue
            new_g = g[u] + w
            if v not in g or new_g < g[v]:
                g[v] = new_g
                parent[v] = u
                heapq.heappush(frontier, (new_g + h[v], v))
    return None, expanded_count, float("inf")


# ---------- 8-puzzle heuristics ----------
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def board_to_tuple(board):
    # board: list of 9 ints row-major
    return tuple(board)


def h1_misplaced(board):
    # count tiles (1..8) not in goal cell; ignore blank
    count = 0
    for i in range(9):
        if board[i] != 0 and board[i] != GOAL[i]:
            count += 1
    return count


def h2_manhattan(board):
    total = 0
    for idx, tile in enumerate(board):
        if tile == 0:
            continue
        goal_idx = GOAL.index(tile)
        r1, c1 = divmod(idx, 3)
        r2, c2 = divmod(goal_idx, 3)
        total += abs(r1 - r2) + abs(c1 - c2)
    return total


def hamming_including_blank(board):
    return sum(1 for i in range(9) if board[i] != GOAL[i])


if __name__ == "__main__":
    adj = make_graph()
    h = {"S": 5, "A": 4, "B": 3, "C": 3, "D": 2, "G": 0}

    # Greedy and A* on original graph
    p_g, n_g, c_g = greedy_best_first(adj, h, "S", "G")
    p_a, n_a, c_a = astar(adj, h, "S", "G")
    print("Greedy path:", p_g, "expanded", n_g, "cost", c_g)
    print("A* path:    ", p_a, "expanded", n_a, "cost", c_a)
    print("expected: Greedy cost 11, A* cost 7")

    # Practice 1
    board = [1, 2, 3, 4, 6, 0, 7, 5, 8]
    print("\nPractice 1 - board 1 2 3 / 4 6 _ / 7 5 8")
    print("  h1 (misplaced tiles):", h1_misplaced(board), "expected 3")
    print("  h2 (Manhattan):     ", h2_manhattan(board), "expected 3")

    # Practice 2: h(D)=0
    h2 = dict(h)
    h2["D"] = 0
    print("\nPractice 2 - h(D)=0")
    pg, ng, cg = greedy_best_first(adj, h2, "S", "G")
    pa, na, ca = astar(adj, h2, "S", "G")
    print("  Greedy path:", pg, "cost", cg, "expanded", ng)
    print("  A* path:    ", pa, "cost", ca, "expanded", na)
    # admissibility: h(D)=0 <= h*(D)=5 (true cost from D to G is 5 via D-G)
    print("  h(D)=0 <= true cost D->G=5, so h is still admissible.")

    # Practice 3
    b = [1, 2, 3, 4, 5, 6, 7, 8, 0]  # one move from goal (slide 8 left)
    # state one move from goal: blank at position 7 (0-indexed), tile 8 at 8
    one_move = [1, 2, 3, 4, 5, 6, 7, 0, 8]
    print("\nPractice 3 - Hamming including blank on one-move state:")
    print("  board:", one_move)
    print("  Hamming incl blank:", hamming_including_blank(one_move), "(overestimates, true cost 1)")
    print("  h1 (tiles only):   ", h1_misplaced(one_move), "(admissible)")
    print("  Reason: one move slides one tile and the blank, so the blank's")
    print("  position can change too, reducing Hamming count by 2 in one move.")
