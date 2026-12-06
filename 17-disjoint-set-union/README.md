
# 17 - Disjoint Set Union (DSU)

## Introduction
Disjoint Set Union (DSU), also called Union-Find, is a data structure used to manage groups of connected elements.

## Problems Covered

1. DSU Find
2. DSU Union
3. Path Compression
4. Union by Rank
5. Union by Size
6. Connected Components Using DSU
7. Number of Provinces
8. Detect Cycle in an Undirected Graph
9. Kruskal's Algorithm Using DSU

## Important Operations

- **Find:** Finds the representative of a set.
- **Union:** Combines two different sets.
- **Path Compression:** Makes future Find operations faster.
- **Union by Rank:** Joins the shorter tree under the taller tree.
- **Union by Size:** Joins the smaller set under the larger set.

## Time Complexity

With path compression and union by rank or size, operations take amortized O(α(n)) time.

Here, α(n) is the inverse Ackermann function, which grows extremely slowly.

## Space Complexity

O(V), where V is the number of elements.

## Applications

- Connected components
- Cycle detection
- Minimum Spanning Tree
- Kruskal's Algorithm
- Network connectivity
