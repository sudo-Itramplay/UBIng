---
assignatura: AA
tags:
  - tipus/teoria
  - assignatura/AA
---

# Complexities

- **Q:** BFS
  - Amb llista adjacències — $O(V+E)$
  - amb matriu adjacències — $O(V^2)$
- Què és una llista d'adjacències? — Diccionari,on per cada node trobem els nodes als k està conectats (arestes)
- **Q:** DFS
  - Amb llista adjacències — $O(V+E)$
  - amb matriu adjacències — $O(V^2)$
- **Q:** Dijkstra
  - Dijkstra sempre implementarà un minHeap
  - amb llista ajacències — $O((V+E)log(V))$
  - amb Matriu adjacències — $V^2log(V)$
- **Q:** Bellman Ford
  - amb llista ajacències — $O(V*E)$
- **Q:** Floyd Warshall
  - amb Matriu adjacències — $V^3$
- **Q:** Kruskal i Prim
  - Kruskal amb Union Find — $Elog(E) == Elog(V)$
  - Prim amb llista i min heap — $(E+V)log(V)$
- **Q:** Quin escollir Kruskal o Prim?
  - **Kruskal's Algorithm:**
    - Optimal for sparse graphs with fewer edges.
    - Time complexity is dominated by edge sorting and union-find operations.
  - **Prim's Algorithm:**
    - Works well with dense graphs when using an adjacency list and min-heap.
    - Efficient priority queue operations keep the time complexity manageable even for larger graphs.
