# iteration method
def find_start_end_nodes(graph):
    all_nodes = set(graph.keys())
    incoming_edges = set()
    outgoing_edges = set(graph.keys())

    for neighbors in graph.values():
        for node, _ in neighbors:
            incoming_edges.add(node)
            all_nodes.add(node)

    start_nodes = list(all_nodes - incoming_edges)  # Find the starting node(s)
    end_nodes = list(all_nodes - outgoing_edges)  # Find the ending node(s)

    return start_nodes[0] if start_nodes else None, end_nodes[0] if end_nodes else None


def all_paths(graph, start, end, path=[], total_cost=0):
    path = path + [start]
    if start == end:
        return [(path, total_cost)]  # If we reach the end node, return the path and total cost
    if start not in graph:
        return []

    paths = []
    for node, cost in graph[start]:  # Explore neighbors
        if node not in path:  # Avoid cycles
            paths.extend(all_paths(graph, node, end, path, total_cost + cost))
    return paths


def find_min_paths(paths):
    if not paths:
        return []
    min_distance = min(paths, key=lambda x: x[1])[1]  # Find the minimum path cost
    min_paths = [p for p in paths if p[1] == min_distance]  # Get all paths with the minimum cost
    return min_distance, min_paths


# Graph
graph = {
    '1': [('2', 2), ('3', 5), ('4', 3), ('5', 4)],
    '2': [('6', 5), ('7', 6)],
    '3': [('6', 1), ('8', 6), ('9', 9)],
    '4': [('7', 8), ('8', 7)],
    '5': [('8', 5), ('9', 7), ('10', 6)],
    '6': [('11', 9), ('13', 10)],
    '7': [('11', 6), ('12', 8)],
    '8': [('11', 9), ('12', 8), ('13', 9)],
    '9': [('13', 9)],
    '10': [('12', 7), ('13', 10)],
    '11': [('14', 6), ('15', 12), ('16', 6), ('17', 7)],
    '12': [('15', 9), ('17', 9), ('18', 10)],
    '13': [('16', 8), ('17', 9)],
    '14': [('19', 9), ('21', 7)],
    '15': [('19', 5), ('20', 3)],
    '16': [('19', 6), ('21', 4), ('22', 5)],
    '17': [('20', 3), ('21', 2)],
    '18': [('20', 3), ('22', 6)],
    '19': [('0', 5)],
    '20': [('0', 9)],
    '21': [('0', 3)],
    '22': [('0', 4)],
}

# Find the start and end nodes
start, end = find_start_end_nodes(graph)
print(f"Start: {start}")
print(f"End: {end}")

if start and end:
    paths = all_paths(graph, start, end)
    min_distance, min_paths = find_min_paths(paths)
    print(f"Shortest Path Distance: {min_distance}")
    for path, cost in min_paths:
        print(f"Path: {' -> '.join(path)}, Distance: {cost}")
else:
    print("The graph does not have a clear start and end.")
