from collections import deque

def get_name():
    name = input("Enter your 7-letter last name [ESTRADA]: ").strip().upper()
    if not name:
        name = "ESTRADA"
    if len(name) != 7 or not name.isalpha():
        raise ValueError("Please enter exactly 7 letters (example: ESTRADA).")
    return name

def make_graph(name):
    # Vertices are kept as separate positions so repeated letters remain distinct.
    # Connections follow the graph diagram:
    # E-S, E-T, S-R, S-A1, T-D, T-A2, R-D, A1-D
    edges = [
        (0, 1), (0, 2), (1, 3), (1, 4),
        (2, 5), (2, 6), (3, 5), (4, 5)
    ]
    graph = {i: [] for i in range(7)}
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    return graph

def bfs(graph, start=0):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order

def dfs(graph, start=0):
    visited = set()
    order = []

    def visit(current):
        visited.add(current)
        order.append(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order

def show_order(indices, name):
    return " -> ".join(name[i] for i in indices)

def main():
    try:
        name = get_name()
    except ValueError as error:
        print(error)
        return

    graph = make_graph(name)
    print("\nGRAPH VERTICES:")
    for i, letter in enumerate(name):
        print(f"{i}: {letter}")

    print("\nGRAPH EDGES:")
    edge_list = [(0,1), (0,2), (1,3), (1,4), (2,5), (2,6), (3,5), (4,5)]
    for a, b in edge_list:
        print(f"{name[a]}(node {a}) -- {name[b]}(node {b})")

    print("\nBFS (Breadth-First Search):", show_order(bfs(graph), name))
    print("DFS (Depth-First Search):", show_order(dfs(graph), name))

if __name__ == "__main__":
    main()
