# Graph Theory Analysis & Pathfinding

## Introduction to Graphs
Graphs are fundamental structures in computer science and mathematics, representing relationships between objects. A **directed graph** consists of vertices (nodes) connected by edges (arcs) with a specific direction. Graphs are widely used in network analysis, route optimization, dependency resolution, and many other applications.

### References

- **Grokking Algorithms, Second Edition**  
  **Aditya Bhargava**  
  _Published by Manning Publications_  
  [Read More](https://www.oreilly.com/library/view/grokking-algorithms-second/9781633438538VE/)

---
## Project Overview
This project focuses on **directed graph analysis** and **pathfinding**, implementing automated methods for both **longest path** and **shortest path** problems. The code is designed to work for all graphs of similar structure, not just the ones shown in provided images.

### Problem Statements
This project solves two key problems:  

1. **Longest Pathfinding and Analysis**  
   - Given a directed graph, the goal is to analyze it using **information flow methods** and determine the **longest path**.  
   - The solution is fully automated.  
   - Below is an example of a directed graph for this task:  
   
![longest_path_graph.png](src%2FImages%2Flongest_path_graph.png)
   
This graph serves as a visualization, but the algorithm works for all graphs of similar structure.

2. **Shortest Pathfinding** (Weighted Graph)  
   - Given a directed and weighted graph, the goal is to find the **shortest path** using **iterative methods**.  
   - The solution is fully automated.  
   - Below is an example of a directed graph for this task:  
   
   ![shortest_path_graph.png](src%2FImages%2Fshortest_path_graph.png)
   
Again, this image is only an example. The code can process any directed graph of similar type.

## Shortest Path Algorithms and Iterative Methods

The shortest path problem is solved using an **iterative method** designed to efficiently compute the minimum-length path from a starting vertex to a destination vertex in a **directed and weighted graph**. This project implements an automated approach, ensuring optimal pathfinding.

In addition to the iterative method, I also explored and studied various well-known shortest path algorithms:

- **Dijkstra's Algorithm**
- **Bellman-Ford Algorithm**
- **Breadth-First Search (BFS)**

While these algorithms were studied, the focus of this project remains on implementing an **iterative approach** to solving the shortest path problem in directed and weighted graphs.

## Features
 Works for all graphs of similar structure  
 Automated analysis and pathfinding  
 Uses **information flow methods** for longest path detection  
 Uses **iterative methods** for shortest pathfinding  
 Modular and structured for easy modifications  

## How to Use
1. **Clone the repository**:  
   ```bash
   git clone https://github.com/LilithMnatsakanyan/Graph-Theory-Analysis-Pathfinding.git
   cd Graph-Theory-Analysis-Pathfinding
   ```

2. **Run the analysis scripts**:  
   - **For longest path analysis**:  
     ```bash
     cd Longest-Path-Analysis
     python graph_analysis.py
     ```

   - **For shortest path analysis** (choose a method):  
     ```bash
     cd Shortest-Path-Analysis
     python shortest_path_dijkstra.py        # Run Dijkstra's algorithm
     python shortest_path_bellman_ford.py    # Run Bellman-Ford algorithm
     python shortest_path_iteration_method.py # Run iterative method
     ```

## Additional Information
- The project includes **graph images**, but the algorithm is **not hardcoded** for specific graphs—it works for all graphs of similar nature.  
- You can manually add graph data and run the algorithms.  

