"""Greedy algorithm exercises from "Lecture 4: Greedy Algorithms".

Examples:
- Activity selection (lecture hall, 8 requests) -> 4 lectures.
- Fractional knapsack (10 study hours) -> 106 marks.
- Huffman coding (5 session types) -> 215 bits.
- Optimal merge patterns (5 grade sheets) -> 53 pages.
- Kruskal / Prim MST on campus network -> cost 15.
- Dijkstra from Server Room A -> F = 13.
"""

import heapq
from collections import defaultdict


# ---------- Activity selection ----------
def activity_selection(requests):
    # requests: list of (name, start, finish)
    s = sorted(requests, key=lambda r: r[2])
    chosen = [s[0]]
    last_finish = s[0][2]
    for name, st, fin in s[1:]:
        if st >= last_finish:
            chosen.append((name, st, fin))
            last_finish = fin
    return chosen


# ---------- Fractional knapsack ----------
def fractional_knapsack(items, capacity):
    # items: list of (name, weight, value)
    ratios = sorted(items, key=lambda it: it[2] / it[1], reverse=True)
    total = 0.0
    left = capacity
    taken = []
    for name, w, v in ratios:
        if left <= 0:
            break
        take = min(w, left)
        total += take * (v / w)
        taken.append((name, take))
        left -= take
    return total, taken


# ---------- Huffman coding ----------
def huffman(freqs):
    # freqs: dict symbol->freq
    heap = [[f, [sym, ""]] for sym, f in freqs.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for pair in lo[1:]:
            pair[1] = "0" + pair[1]
        for pair in hi[1:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])
    codes = {sym: code for sym, code in heap[0][1:]}
    bits = sum(freqs[sym] * len(code) for sym, code in codes.items())
    return codes, bits


# ---------- Optimal merge ----------
def optimal_merge(sizes):
    heap = list(sizes)
    heapq.heapify(heap)
    cost = 0
    while len(heap) > 1:
        x = heapq.heappop(heap)
        y = heapq.heappop(heap)
        cost += x + y
        heapq.heappush(heap, x + y)
    return cost


# ---------- Kruskal MST ----------
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def kruskal(edges, n):
    edges_sorted = sorted(edges, key=lambda e: e[2])
    dsu = DSU(n)
    mst = []
    cost = 0
    for u, v, w in edges_sorted:
        if dsu.union(u, v):
            mst.append((u, v, w))
            cost += w
            if len(mst) == n - 1:
                break
    return mst, cost


# ---------- Prim MST ----------
def prim(adj, start=0):
    n = len(adj)
    INF = float("inf")
    key = [INF] * n
    key[start] = 0
    in_mst = [False] * n
    parent = [-1] * n
    pq = [(0, start)]
    cost = 0
    while pq:
        k, u = heapq.heappop(pq)
        if in_mst[u]:
            continue
        in_mst[u] = True
        cost += k
        for v, w in adj[u]:
            if not in_mst[v] and w < key[v]:
                key[v] = w
                parent[v] = u
                heapq.heappush(pq, (w, v))
    return cost, parent


# ---------- Dijkstra ----------
def dijkstra(adj, src):
    n = len(adj)
    INF = float("inf")
    dist = [INF] * n
    dist[src] = 0
    pq = [(0, src)]
    parent = [-1] * n
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))
    return dist, parent


if __name__ == "__main__":
    # Activity selection
    reqs = [
        ("a1 Algorithms", 8, 10), ("a2 Databases", 9, 11),
        ("a3 Operating Sys.", 10, 12), ("a4 AI", 11, 13),
        ("a5 Security", 12, 14), ("a6 Networks", 9, 14),
        ("a7 ML", 13, 16), ("a8 Compilers", 14, 16),
    ]
    chosen = activity_selection(reqs)
    print("Activity selection ->", [r[0] for r in chosen], "count", len(chosen))
    print("  expected: 4 (a1, a3, a5, a8)")

    # Fractional knapsack
    items = [("A", 6, 66), ("B", 5, 50), ("C", 5, 45)]
    total, taken = fractional_knapsack(items, 10)
    print("\nFractional knapsack ->", total, taken)
    print("  expected: 106")

    # Huffman
    freqs = {"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8}
    codes, bits = huffman(freqs)
    print("\nHuffman codes:", codes)
    print("  total bits:", bits, "expected 215")

    # Optimal merge
    sizes = [4, 6, 9, 2, 3]
    print("\nOptimal merge cost:", optimal_merge(sizes), "expected 53")

    # Campus graph edges (9 edges)
    # A=0 B=1 C=2 D=3 E=4 F=5
    edges = [
        (1, 2, 2), (3, 4, 2), (0, 2, 3), (4, 5, 3),
        (0, 1, 4), (2, 3, 5), (3, 5, 6), (1, 3, 7), (2, 4, 8),
    ]
    mst, cost = kruskal(edges, 6)
    print("\nKruskal MST cost:", cost, "edges:", mst)
    print("  expected cost 15")

    adj = [[] for _ in range(6)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    prim_cost, _ = prim(adj, 0)
    print("Prim MST cost:", prim_cost, "expected 15")

    dist, parent = dijkstra(adj, 0)
    print("\nDijkstra from A:", dist)
    print("  F (index 5) =", dist[5], "expected 13")
    # reconstruct path to F
    path = []
    u = 5
    while u != -1:
        path.append(u)
        u = parent[u]
    path.reverse()
    print("  path:", path, "-> labels", [chr(ord('A') + x) for x in path])
