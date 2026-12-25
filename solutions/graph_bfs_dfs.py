"""Graph exercises from "Graphs: BFS, DFS and Topological Sort" lecture.

Exercise 5 (BFS): undirected graph 1-2,1-3,2-4,3-4,4-5. BFS order and distances from 1.
Exercise 6 (DFS): directed graph 1->2,1->3,2->4,3->4,4->5. d/f times.
Exercise 7: topological order.
Exercise 8: why BFS gives shortest paths, DFS does not (counterexample).
"""

from collections import deque


def bfs(adj, s):
    dist = {s: 0}
    parent = {s: None}
    order = []
    q = deque([s])
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                parent[v] = u
                q.append(v)
    return order, dist, parent


def dfs(adj, vertices):
    color = {u: 0 for u in vertices}  # 0 white, 1 gray, 2 black
    d, f = {}, {}
    parent = {u: None for u in vertices}
    time = [0]

    def visit(u):
        time[0] += 1
        d[u] = time[0]
        color[u] = 1
        for v in adj.get(u, []):
            if color.get(v, 0) == 0:
                parent[v] = u
                visit(v)
        color[u] = 2
        time[0] += 1
        f[u] = time[0]

    for u in vertices:
        if color[u] == 0:
            visit(u)
    return d, f, parent


def topological_sort(adj, vertices):
    d, f, parent = dfs(adj, vertices)
    return sorted(vertices, key=lambda u: f[u], reverse=True)


def path(parent, v):
    p = []
    while v is not None:
        p.append(v)
        v = parent[v]
    return p[::-1]


if __name__ == "__main__":
    # Exercise 5: BFS
    adj5 = {
        1: [2, 3], 2: [1, 4], 3: [1, 4],
        4: [2, 3, 5], 5: [4],
    }
    order, dist, parent = bfs(adj5, 1)
    print("Exercise 5 - BFS from 1")
    print("  visiting order:", order)
    print("  distances:", {k: dist[k] for k in sorted(dist)})
    print("  expected:   order [1,2,3,4,5], dist {1:0,2:1,3:1,4:2,5:3}")

    # Exercise 6: DFS
    adj6 = {1: [2, 3], 2: [4], 3: [4], 4: [5], 5: []}
    verts = [1, 2, 3, 4, 5]
    d, f, p = dfs(adj6, verts)
    print("\nExercise 6 - DFS d/f")
    for u in verts:
        print(f"  {u}: d={d[u]}, f={f[u]}")
    print("  expected: 1:1/10, 2:2/7, 3:8/9, 4:3/6, 5:4/5")

    # Exercise 7: topological sort
    topo = topological_sort(adj6, verts)
    print("\nExercise 7 - topological order:", topo)

    # Exercise 8: counterexample for DFS shortest path
    # Graph: s-a-b-t and s-c-t; DFS may take s->a->b->t (3 edges) while shortest is s->c->t (2 edges)
    adj8 = {"s": ["a", "c"], "a": ["b"], "b": ["t"], "c": ["t"], "t": []}
    d8, f8, p8 = dfs(adj8, ["s", "a", "b", "c", "t"])
    print("\nExercise 8 - DFS tree parent:", p8)
    print("  DFS path s->t:", path(p8, "t"))
    _, dist8, _ = bfs(adj8, "s")
    print("  BFS dist t:", dist8["t"], " (shortest in edges)")
    print("  BFS path s->t would be s,c,t (2 edges); DFS can pick a longer branch.")
