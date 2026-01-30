# Discussion of Search Algorithms: BFS, DFS, and A*

This discussion evaluates the performance and characteristics of Breadth-First Search (BFS), Depth-First Search (DFS), and A* Search within the context of finding a delivery path from **Glogow** to **Plock** using the Polish city network[cite: 284, 289].

---

## 1. Breadth-First Search (BFS)
[cite_start]BFS explores the network level by level, starting from Glogow and visiting all immediate neighbors before moving to the next set of cities[cite: 372].

* **Advantages:**
    * [cite_start]**Optimality in Hops:** BFS is guaranteed to find the path with the fewest number of cities (edges), regardless of the actual kilometer distance[cite: 376].
    * [cite_start]**Completeness:** In a finite graph like the Poland network, it will always find a solution if one exists[cite: 376].
* **Disadvantages:**
    * [cite_start]**Memory Intensive:** Since it stores all nodes at the current depth in the "Open" container, it can consume significant RAM for larger networks[cite: 372].
    * [cite_start]**Ignorant of Distance:** It treats a 140km road the same as a 45km road, which may lead to a sub-optimal path in terms of total travel time[cite: 286, 350].
* **Contextual Result:** In this problem, BFS finds the path with the minimum number of transitions between cities, but not necessarily the shortest fuel-efficient route.

---

## 2. Depth-First Search (DFS)
[cite_start]DFS explores as deep as possible along a branch from Glogow before backtracking[cite: 370].

* **Advantages:**
    * [cite_start]**Low Memory Overhead:** It only needs to store the current path in the "Open" container (stack), making it memory efficient[cite: 370].
    * **Speed:** It can sometimes find a goal very quickly if the goal happens to be located on the first branch explored.
* **Disadvantages:**
    * [cite_start]**Non-Optimal:** DFS is not guaranteed to find the shortest path; it often finds a long, winding route[cite: 376].
    * [cite_start]**Incompleteness Risk:** While not an issue in this finite map, in infinite spaces, it could get stuck in an endless loop if a "Closed" container (visited list) is not strictly maintained[cite: 370].
* [cite_start]**Contextual Result:** For the Polish network, DFS might take a detour through southern cities like Kraków before reaching the northern goal of Plock, leading to an inefficient delivery route[cite: 326, 333].

---

## 3. A* Search Algorithm
A* uses both the actual path cost ($g$) and a heuristic estimate ($h$) of the distance to Plock (provided in diagram b) to guide its search[cite: 374, 375].

* **Advantages:**
    * [cite_start]**Optimal and Efficient:** By using the formula $f(n) = g(n) + h(n)$, it finds the path that is mathematically the shortest in total distance[cite: 375, 376].
    * **Targeted Search:** It reduces the number of nodes explored by focusing on the direction of the goal city, saving computational resources.
* **Disadvantages:**
    * **Heuristic Dependency:** The efficiency is entirely dependent on the quality of the heuristic function (straight-line distance). [cite_start]If the heuristic is poorly designed, it may perform no better than BFS[cite: 374].
    * **Complexity:** It is more complex to implement than BFS or DFS due to the requirement of a priority queue and a distance-tracking mechanism.
* [cite_start]**Contextual Result:** A* provides the "robot" with the most direct route to Plock by prioritizing cities that are geographically closer to the destination, resulting in the most fuel-efficient delivery[cite: 287, 295].

---

## Summary Comparison Table

| Feature | BFS | DFS | A* |
| :--- | :--- | :--- | :--- |
| **Guarantees Shortest Path?** | Yes (by hops) | No | Yes (by distance) |
| **Memory Usage** | High | Low | Moderate |
| **Uses Heuristics?** | No | No | Yes |
| **Best For...** | Fewest connections | Limited memory | Fastest overall travel |