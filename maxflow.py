from collections import deque

def max_flow():
    total_nodes = int(input("Enter the number of nodes: "))
    source = int(input("Enter the source node: ")) - 1
    sink = int(input("Enter the sink node: ")) - 1

    capacity = [[0] * total_nodes for _ in range(total_nodes)]
    entered_edges = set()

    while True:
        entry = input("Edge: ").strip()
        if entry.lower() == 'done':
            break
        try:
            a, b, cap = map(int, entry.split())
            capacity[a - 1][b - 1] = cap
            entered_edges.add((a - 1, b - 1))
        except:
            continue

    def bfs(residual, parent):
        visited = [False] * total_nodes
        queue = deque([source])
        visited[source] = True
        while queue:
            curr = queue.popleft()
            for nxt in range(total_nodes):
                if not visited[nxt] and residual[curr][nxt] > 0:
                    parent[nxt] = curr
                    visited[nxt] = True
                    queue.append(nxt)
                    if nxt == sink:
                        return True
        return False

    residual = [row[:] for row in capacity]
    parent = [-1] * total_nodes
    flow = 0
    iteration = 1

    while bfs(residual, parent):
        print(f"\n--- Iteration {iteration} ---", flush=True)

        path = []
        curr = sink
        path_flow = float('inf')
        while curr != source:
            prev = parent[curr]
            path_flow = min(path_flow, residual[prev][curr])
            path.append(curr + 1)
            curr = prev
        path.append(source + 1)
        path.reverse()

        print(f"Path found: {' → '.join(map(str, path))}", flush=True)
        print(f"Bottleneck capacity: {int(path_flow)}", flush=True)

        print("Residual capacity updates:", flush=True)
        curr = sink
        while curr != source:
            prev = parent[curr]
            forward_before = residual[prev][curr]
            backward_before = residual[curr][prev]

            residual[prev][curr] -= path_flow
            residual[curr][prev] += path_flow

            print(f"  Forward edge {prev + 1} → {curr + 1}: {int(forward_before)} → {int(residual[prev][curr])}", flush=True)
            print(f"  Reverse edge {curr + 1} → {prev + 1}: {int(backward_before)} → {int(residual[curr][prev])}", flush=True)

            curr = prev

        print("Residual graph after this iteration:", flush=True)
        for i in range(total_nodes):
            for j in range(total_nodes):
                if residual[i][j] > 0:
                    print(f"  {i + 1} → {j + 1}: {int(residual[i][j])}", flush=True)

        flow += path_flow
        iteration += 1

    print(f"\nMaximum flow from node {source + 1} to node {sink + 1}: {int(flow)}\n", flush=True)

    print("Flow through each arc:", flush=True)
    for a, b in entered_edges:
        used = capacity[a][b] - residual[a][b]
        if used > 0:
            print(f"{a + 1} → {b + 1}: {int(used)} / {capacity[a][b]}", flush=True)


max_flow()