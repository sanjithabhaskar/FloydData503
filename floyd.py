def floyd():
    total_nodes = int(input("Enter the number of nodes: "))

    # Initialize distance and next_step matrices
    distance = [[float('inf')] * total_nodes for _ in range(total_nodes)]
    next_step = [[None] * total_nodes for _ in range(total_nodes)]

    # Set diagonal to 0 in the distance matrix
    for node in range(total_nodes):
        distance[node][node] = 0
        next_step[node][node] = node

    # Get the distances between the nodes
    for row in range(total_nodes):
        while True:
            row_input = input(f"Row {row + 1}: ").strip().split()
            if len(row_input) != total_nodes:
                continue
            try:
                for col in range(total_nodes):
                    if row_input[col] == 'i':
                        distance[row][col] = float('inf')
                    else:
                        distance[row][col] = float(row_input[col])
                        next_step[row][col] = col
                break
            except ValueError:
                continue

    # Floyd-Warshall algorithm to calculate shortest paths
    for mid in range(total_nodes):
        for start in range(total_nodes):
            for end in range(total_nodes):
                if distance[start][mid] + distance[mid][end] < distance[start][end]:
                    distance[start][end] = distance[start][mid] + distance[mid][end]
                    next_step[start][end] = next_step[start][mid]

    # Function to reconstruct the shortest path
    def get_path(start, end):
        if next_step[start][end] is None:
            return []
        path = [start]
        while start != end:
            start = next_step[start][end]
            path.append(start)
        return path

    # Print the shortest path distance matrix
    print("\nShortest path distance matrix:")
    for start in range(total_nodes):
        for end in range(total_nodes):
            if distance[start][end] == float('inf'):
                print("  i", end=" ")
            else:
                print(f"{int(distance[start][end]):3}", end=" ")
        print()

    # Print the shortest paths
    print("\nShortest paths:")
    for start in range(total_nodes):
        for end in range(total_nodes):
            if start != end:
                if distance[start][end] == float('inf'):
                    print(f"{start + 1} → {end + 1}: No path")
                else:
                    path = get_path(start, end)
                    path_str = " → ".join(str(node + 1) for node in path)
                    print(f"{start + 1} → {end + 1}: Distance = {int(distance[start][end])}, Path = {path_str}")


floyd()

# i for infinity, 0 for - 
