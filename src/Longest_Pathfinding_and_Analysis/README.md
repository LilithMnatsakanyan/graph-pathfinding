# 📊 Longest Pathfinding and Analysis in Directed Graphs

## 📌 Introduction  
This project aims to analyze a **document flow diagram** represented as a directed graph. The graph's vertices represent **documents**, and edges represent **information flows** between them. The goal is to analyze the graph structure, determine the **longest path**, and compute additional key metrics.

### Problem Overview  
The following key aspects are analyzed:

1. **Identifying Key Elements**:  
   - **Input nodes (t1)**, **Intermediate nodes (t2)**, **Output nodes (t3)**
   - **Internal connections (t5)** and **Output-to-output connections (t6)**
   - Counting respective element types: **t1_count, t2_count, t3_count, t5_count, t6_count**
   - Computing the **accessibility matrix (delta)**
   - Detecting **disconnected elements (t4_list)** and their count **(t4_count)**
   - Analyzing elements grouped by processing time **(t7_count)**

2. **Graph Accessibility and Neighbor Matrices**:  
   - Generates **n-degree adjacency matrices**, where each element indicates the existence of a path of length **n** (for n = 1, ..., N)
   - Identifies the **longest path (N-1)** in the graph

3. **Complexity Analysis**:  
   - **Complexity degree (km)**  
   - **Rationality metric (|km - kmo_mean|)**  
   - **Excess degree of output elements (k)**  

4. **Algorithm Development**:  
   - Implements a **Python-based automated analysis** of directed graphs  
   - Utilizes **NumPy** for efficient matrix operations and computations  

---
## 🚀 How to Use  
1. **Clone the repository**:  
   ```bash
   git clone https://github.com/LilithMnatsakanyan/Graph-Theory-Analysis-Pathfinding.git
   cd Longest_Pathfinding_and_Analysis
   ```
2. **Add a directed graph in matrix format**
3. **Run the program** to analyze **longest path structures**
4. **View computed matrices, connectivity details, and performance indicators**

---
### 📂 Project Structure  
```
Longest-Path-Analysis/
│── graph_analysis.py          # Main script for analyzing the graph
│── README.md                  # Documentation
```

## 📸 Example Graph  
Below is an example visualization of a document flow graph:  

![longest_path_graph.png](..%2FImages%2Flongest_path_graph.png)

## 🔍 Sample Input Matrix  
A sample directed graph represented in matrix form:
```python
matrix = [
    [1, 15],
    [1, 13],
    [1, 17],
    [2, 3],
    [3, 12],
    ... 
]
```
---
## ✨ Features  
✔️ Automated longest path computation  
✔️ Supports user-defined graph input  
✔️ Outputs key graph properties and connectivity matrices  
✔️ Structured and modular code for easy modifications  
✔️ Utilizes **NumPy** for efficient computations  

---
## 🔍 Analysis Results  
Based on the conducted analysis, the **rationality of the document flow scheme** within the given graph was evaluated. The analysis determined that:  

**"The document flow process in the system is organized in an irrational manner."**  

A comprehensive algorithm was developed to analyze the structure and connectivity of the graph using **Python** and **NumPy**. This ensures efficiency in processing large datasets and deriving meaningful insights from complex graph structures.
