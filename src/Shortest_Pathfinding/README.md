# 📊 Shortest Pathfinding and Analysis in Directed Graphs

## 📌 Introduction  
This project focuses on solving the **shortest path problem** in a directed graph. The graph consists of **vertices (nodes)** and **edges (links)**, where each edge represents the distance or weight between two nodes. The objective is to determine the **shortest path** from a given start node to an end node using efficient algorithms.

### Problem Overview  
The following aspects are analyzed:

1. **Understanding Graph Components**:  
   - **Vertices (V)** and **Edges (E)**
   - **Edge weights**, representing distances or costs
   - **Adjacency representation** of the graph

2. **Shortest Path Computation Methods**:  
   - **Dijkstra's Algorithm** (for non-negative weights)  
   - **Bellman-Ford Algorithm** (handles negative weights)  

3. **Algorithm Complexity Analysis**:  
   - **Dijkstra's Algorithm**: Efficient for graphs with non-negative weights, with a time complexity of **O((V + E) log V)**
   - **Bellman-Ford Algorithm**: Handles negative weights but runs in **O(V * E)** time, making it less efficient for large graphs

4. **Implementation and Visualization**:  
   - **Python-based automated analysis** of shortest paths in a directed graph  
   - **Graph visualization** of the computed shortest path  

---
## 🚀 How to Use  
1. **Clone the repository**:  
   ```bash
   git clone https://github.com/LilithMnatsakanyan/Graph-Theory-Analysis-Pathfinding.git
   cd Shortest_Pathfinding_and_Analysis
   ```
2. **Add a directed graph in matrix format**
3. **Run the program** to compute the **shortest path**
4. **View computed matrices, shortest path details, and visualization**

---
### 📂 Project Structure  
```
Shortest-Path-Analysis/
│── shortest_path_bellman_ford.py         # BFA script for shortest path analysis
│── shortest_path_iteration_method.py     # Main script for shortest path analysis
│── shortest_path_dijkstra.py             # Dijkstra's script for shortest path analysis
│── README.md                             # Documentation
```

## 📸 Example Graph  
Below is an example visualization of a shortest path in a directed graph:  

![shortest_path_graph.png](..%2FImages%2Fshortest_path_graph.png)

## 🔍 Sample Input Matrix  
A sample directed graph represented in matrix form:
```python
matrix = [
    [1, 2, 4],  # Edge from node 1 to 2 with weight 4
    [1, 3, 2],  # Edge from node 1 to 3 with weight 2
    [2, 3, 5],  # Edge from node 2 to 3 with weight 5
    [2, 4, 10], # Edge from node 2 to 4 with weight 10
    [3, 4, 3],  # Edge from node 3 to 4 with weight 3
    ...
]
```
---
## ✨ Features  
✔️ Automated shortest path computation  
✔️ Supports weighted and unweighted graphs  
✔️ Implements Dijkstra, Bellman-Ford, and iteration method  
✔️ Provides graphical visualization of the shortest path  
✔️ Modular and well-structured code for easy modifications  

