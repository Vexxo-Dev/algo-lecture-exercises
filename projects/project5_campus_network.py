import heapq

class DisjointSetUnion:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
            
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        return True

class CampusNetwork:
    def __init__(self, buildings):
        self.buildings = buildings
        self.edges = []
        self.adj = {b: [] for b in buildings}

    def add_cable(self, u, v, cost):
        self.edges.append((cost, u, v))
        self.adj[u].append((v, cost))
        self.adj[v].append((u, cost))

    def kruskal_mst(self):
        sorted_edges = sorted(self.edges, key=lambda x: x[0])
        dsu = DisjointSetUnion(self.buildings)
        mst_cables = []
        total_cost = 0

        for cost, u, v in sorted_edges:
            if dsu.union(u, v):
                mst_cables.append((u, v, cost))
                total_cost += cost
                if len(mst_cables) == len(self.buildings) - 1:
                    break

        return mst_cables, total_cost

    def dijkstra_shortest_paths(self, start_node):
        distances = {b: float('inf') for b in self.buildings}
        parent = {b: None for b in self.buildings}
        distances[start_node] = 0
        
        pq = [(0, start_node)]

        while pq:
            d, u = heapq.heappop(pq)
            if d > distances[u]:
                continue

            for v, weight in self.adj[u]:
                if distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    parent[v] = u
                    heapq.heappush(pq, (distances[v], v))

        return distances, parent

def run_campus_network():
    buildings = ["A", "B", "C", "D", "E", "F"]
    network = CampusNetwork(buildings)

    cables = [
        ("A", "B", 4), ("A", "C", 3),
        ("B", "C", 2), ("B", "D", 7),
        ("C", "D", 5), ("C", "E", 8),
        ("D", "E", 2), ("D", "F", 6),
        ("E", "F", 3)
    ]
    for u, v, c in cables:
        network.add_cable(u, v, c)

    print("=" * 70)
    print("1. CAMPUS INFRASTRUCTURE: MINIMUM SPANNING TREE (KRUSKAL)")
    print("=" * 70)
    mst, mst_cost = network.kruskal_mst()
    for u, v, cost in mst:
        print(f"  Connect Building {u} <---> Building {v} (Cable Cost: {cost})")
    print(f"\n>> Total Minimal Cable Laying Cost: {mst_cost}")

    print("\n" + "=" * 70)
    print("2. DATA ROUTING: SHORTEST PATHS FROM SERVER ROOM A (DIJKSTRA)")
    print("=" * 70)
    dist, parents = network.dijkstra_shortest_paths("A")
    for b in sorted(buildings):
        curr = b
        path = []
        while curr is not None:
            path.append(curr)
            curr = parents[curr]
            
        print(f"  Target: {b:<2} | Minimum Latency: {dist[b]:<3} | Path: {' -> '.join(path[::-1])}")
    print("=" * 70)

if __name__ == "__main__":
    run_campus_network()
