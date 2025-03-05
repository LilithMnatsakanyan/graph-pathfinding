# In any case, we find the start and end of the matrix to use
def find_source_target(matrix_way):
    source, target = None, None

    # Find the name of the initial node // Find the name of the final node
    for i, j, _ in matrix_way:
        if i not in [x[1] for x in matrix_way]:
            source = i
        if j not in [x[0] for x in matrix_way]:
            target = j

    return source, target

# Find the shortest path using the Bellman-Ford method
def find_shortest_path(matrix_way, source, target):
    # Count the number of vertices in the graph
    vertices_set = set()
    for uvw in matrix_way: # uvw = [u, v, weight]
        vertices_set.add(uvw[0])
        vertices_set.add(uvw[1])
    num_vertices = len(vertices_set)

    INF = float('inf')
    distance = [INF] * num_vertices  # Fills unknowns with 'inf' to store the minimum value found each time
    previous = [None] * num_vertices
    distance[source] = 0  # The starting point is set to 0, declared by index [source]

    # Bellman-Ford algorithm
    for _ in range(num_vertices - 1):  # The number of iterations is <number of vertices - 1> according to the algorithm
        for u, v, weight in matrix_way:
            if distance[u] + weight < distance[v]:  # If visiting a neighboring vertex results in a smaller weight, update the stored value
                distance[v] = distance[u] + weight  # Update the distance
                previous[v] = u  # Stores the previous node from which v was visited

    # Retrieve and reverse the path to get it from start to end instead of end to start
    shortest_path = []
    current = target
    while current is not None:  # Until the selected node is None, meaning we've reached the node with no predecessor
        shortest_path.append(current)
        current = previous[current]  # Assigns the selected node's predecessor
    shortest_path.reverse()  # Reverse to get the path from start to end

    # The shortest path length
    total_length = distance[target]

    # Print the shortest path length
    print(f"Shortest path from {source} to {target}:")
    for i in range(len(shortest_path) - 1):  # To reach a certain length, <length>-1 steps are required
        print(f"{shortest_path[i]}-{shortest_path[i + 1]} (length: { distance[shortest_path[i + 1]]- (distance[shortest_path[i]]) }) ", end=" ")
        '''To find the vertex and its closest neighbor, take the first initial element and attach it
        to the closest neighbor using the already formed list, also indicating the path length or weight'''

    print(f"Total length: {total_length}")

# Graph
matrix_way =  [[1,2, 2], [1,3, 5], [1,4, 3],[1,5, 4], [2,6, 5], [2,7, 6], [3,6, 1], [3,8, 6],[3,9, 9], [4,7, 8], [4,8, 7], [5,8, 5], [5,9, 7],
              [5,10, 6], [6,11, 9], [6,13, 10], [7,11, 6], [7,12, 8], [8,11, 9],
              [8,12, 8], [8,13, 9], [9,13, 9], [10,12, 7], [10,13, 10], [11,14, 6], [11,15, 12], [11,16, 6], [11,17, 7],
              [12,15, 9], [12,17, 9], [12,18, 10], [13,16, 8], [13,17, 9], [14,19, 9], [14,21, 7], [15,19, 5], [15,20, 3],[16,19, 6],
              [16,21, 4], [16,22, 5], [17,20, 3], [17,21, 2], [18,20, 3], [18,22, 6], [19,0, 5], [20, 0, 9],
              [21,0, 3], [22,0, 4]]

source, target = find_source_target(matrix_way)
# Use the Bellman-Ford Algorithm
find_shortest_path(matrix_way, source, target)

