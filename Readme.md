# Advanced Algorithms Project

A comprehensive collection of algorithm implementations solving real-world optimization and computational problems using Python.

## 📁 Project Structure

```
Advance Algorithm/
│
├── Question One/
│   ├── a.py                    # Sensor Placement using Geometric Median
│   └── b.py                    # TSP Simulated Annealing
│
├── Question Two/
│   └── trategictileshatter.py  # Strategic Tile Shatter (Dynamic Programming)
│
├── Question Three/
│   └── ServiceCenter.py        # Minimum Service Centers (Tree Algorithm)
│
├── Question Four/
│   └── SmartGrid.py            # Energy Distribution Optimization
│
├── Question Five/
│   ├── GUI.py                  # Emergency Network Simulator (Tkinter GUI)
│   └── 5b_threading.py         # Multi-threaded Merge Sort
│
├── Question Six/
│   ├── 1a.py                   # Uninformed Search (DFS & BFS)
│   ├── 1b.py                   # Informed Search (A*)
│   └── answers.md              # Algorithm Analysis & Comparison
│
├── Images/
│   ├── main.png                # Main GUI interface
│   ├── mst.png                 # MST visualization
│   ├── kdisjoint.png           # K-disjoint paths
│   ├── nodefailure.png         # Node failure simulation
│   ├── networkvisualization.png # Network graph visualization
│   ├── networkanalysis.png     # Network analysis tools
│   ├── shortestpath.png        # Shortest path finding
│   ├── graphcoloring.png       # Graph coloring algorithm
│   ├── showcomponents.png      # Connected components
│   ├── commandhierarchy.png    # Command hierarchy view
│   ├── optimizetree.png        # Tree optimization
│   └── treestatics.png         # Tree statistics display
│
└── README.md                   # This file
```

## 🚀 Features

### Question 1: Optimization Algorithms

#### a.py - Sensor Placement Optimization
- **Algorithm**: Geometric Median Calculation
- **Purpose**: Find optimal hub position to minimize total distance to all sensors
- **Method**: Iterative Weiszfeld's algorithm
- **Complexity**: O(n × iterations)
- **Use Case**: IoT sensor network optimization

**Key Functions:**
- `get_geometric_median(locations, threshold)` - Calculates optimal hub location

**Example Usage:**
```bash
python a.py
```

**Sample Output:**
```
Question 1(a): Sensor Placement
Optimal Hub: [1. 1.]
Minimum Distance Sum: 4.00000
```

#### b.py - Traveling Salesman Problem (TSP)
- **Algorithm**: Simulated Annealing
- **Purpose**: Find near-optimal tour visiting all cities
- **Cooling Schedules**: 
  - Exponential: T = T × α (α = 0.995)
  - Linear: T = T - β (β = 0.5)
- **Neighborhood**: 2-opt edge reversal
- **Complexity**: O(n² × iterations)

**Key Functions:**
- `calculate_tour_distance(tour, cities)` - Computes total tour distance
- `simulated_annealing(cities, schedule)` - Finds optimal tour

**Example Usage:**
```bash
python b.py
```

**Sample Output:**
```
Question 1(b): TSP Simulated Annealing
Results using exponential cooling: 7842.34
Results using linear cooling: 8156.72
```

---

### Question 2: Strategic Tile Shatter

#### trategictileshatter.py - Maximum Points Game
- **Algorithm**: Dynamic Programming (Interval DP)
- **Purpose**: Maximize points by strategically shattering tiles
- **Complexity**: O(n³)
- **Problem Type**: Burst Balloons variant

**Rules:**
- Each tile has a multiplier
- Points = left_multiplier × tile_multiplier × right_multiplier
- Choose optimal shattering order

**Key Functions:**
- `max_points(tile_multipliers)` - Computes maximum achievable points

**Example Usage:**
```bash
python trategictileshatter.py
```

**Sample Output:**
```
Example 1 Output: 167
Example 2 Output: 10
```

---

### Question 3: Service Center Placement

#### ServiceCenter.py - Minimum Service Centers in Tree
- **Algorithm**: Tree Dynamic Programming with DFS
- **Purpose**: Minimize service centers needed to cover all nodes
- **Complexity**: O(n)
- **Problem Type**: Dominating Set on Trees

**States:**
- 0: Node is NOT covered
- 1: Node HAS a service center
- 2: Node IS covered by another node

**Key Classes & Functions:**
- `TreeNode` - Binary tree node structure
- `min_service_centers(root)` - Finds minimum centers needed
- `build_tree()` - Constructs sample tree

**Example Usage:**
```bash
python ServiceCenter.py
```

**Sample Output:**
```
Minimum Service Centers Required: 2
```

---

### Question 4: Smart Grid Energy Optimization

#### SmartGrid.py - Energy Distribution System
- **Algorithm**: Greedy Allocation with Time-based Constraints
- **Purpose**: Optimize energy distribution across districts
- **Features**:
  - Multi-source allocation (Solar, Hydro, Diesel)
  - Time-based availability windows
  - Cost optimization
  - Renewable energy tracking

**Key Functions:**
- `optimize_energy_distribution(demand_data, source_data)` - Allocates energy optimally

**Data Models:**
- **Demand Table**: Hourly energy demand per district
- **Source Table**: Energy sources with capacity, availability, and cost

**Example Usage:**
```bash
python SmartGrid.py
```

**Sample Output:**
```
Hour  | Dist       | Solar  | Hydro  | Diesel | Total  | Demand | % Met
---------------------------------------------------------------------------
6     | District A | 20     | 0      | 0      | 20     | 20     | 100.0%
6     | District B | 15     | 0      | 0      | 15     | 15     | 100.0%
...

Total Cost: Rs. 215.5
Renewable Energy Usage: 72.34%
```

---

### Question 5: Emergency Network & Threading

#### GUI.py - Interactive Network Visualization
- **Framework**: Tkinter + NetworkX + Matplotlib
- **Purpose**: Simulate and visualize emergency response networks
- **Algorithms**:
  - Minimum Spanning Tree (Kruskal's Algorithm)
  - K-Disjoint Paths (Redundant routing)
  - Node Failure Simulation

**Features:**
1. **Generate MST** - Visualizes optimal network backbone
2. **Find K-Disjoint Paths** - Identifies redundant routes
3. **Simulate Node Failure** - Tests network resilience
4. **Reset Network** - Restores original topology

**Key Components:**
- `EmergencySimulator` class - Main application
- `add_sample_data()` - Initializes Nepal city network
- `visualize_mst()` - Highlights minimum spanning tree
- `find_k_paths()` - Finds edge-disjoint paths
- `fail_node()` - Simulates node failure
- `draw_graph()` - Renders network visualization

**Example Usage:**
```bash
python GUI.py
```

**GUI Controls:**
- Click "Generate MST" to see optimal connections (red edges)
- Click "Find K-Disjoint Paths" to find redundant routes
- Click "Simulate Node Failure" to remove Pokhara node
- Click "Reset Network" to restore original network

**Network Data:**
- Preloaded cities: Kathmandu, Lalitpur, Bhaktapur, Pokhara, Chitwan, Banepa
- Weighted edges representing distances

#### 5b_threading.py - Multi-threaded Merge Sort
- **Algorithm**: Parallel Merge Sort using Threading
- **Purpose**: Demonstrate concurrent sorting with thread synchronization
- **Complexity**: O(n log n) with parallel speedup
- **Threading Model**: Parent-child thread coordination

**Implementation Details:**
- **Global Arrays**: `original_list` and `sorted_list`
- **Thread 1**: Sorts first half of array
- **Thread 2**: Sorts second half of array
- **Thread 3**: Merges both sorted halves
- **Synchronization**: Uses `join()` to ensure proper ordering

**Key Functions:**
- `sorting_thread_func(start_index, end_index)` - Sorts subarray segment
- `merging_thread_func(mid)` - Merges two sorted halves
- Uses Python's `threading.Thread` for concurrent execution

**Example Usage:**
```bash
python 5b_threading.py
```

**Sample Output:**
```
Original List: [7, 12, 19, 3, 18, 4, 2, 6, 15, 8]
Thread sorting range 0 to 5: [3, 7, 12, 18, 19]
Thread sorting range 5 to 10: [2, 4, 6, 8, 15]
Merging thread completed. Result: [2, 3, 4, 6, 7, 8, 12, 15, 18, 19]
Final Sorted List: [2, 3, 4, 6, 7, 8, 12, 15, 18, 19]
```

**Thread Execution Flow:**
```
Parent Thread
    ├─> Thread 0 (Sort left half)  ──┐
    ├─> Thread 1 (Sort right half) ──┤ join()
    └─> Thread 2 (Merge both)      ──┘ join()
Final Output
```

---

### Question 6: Graph Search Algorithms

A comprehensive exploration of search strategies using the Polish road network (17 cities from Glogow to Plock).

#### 1a.py - Uninformed Search Algorithms
- **Algorithms**: Depth-First Search (DFS) & Breadth-First Search (BFS)
- **Purpose**: Compare uninformed search strategies
- **Graph**: Polish cities connected by roads
- **Visualization**: Side-by-side comparison with path highlighting

**Algorithm Details:**

**1. Depth-First Search (DFS)**
- **Strategy**: Explores deepest path first (LIFO)
- **Data Structure**: Stack (Last In, First Out)
- **Open Container**: Uses `pop()` to get most recent node
- **Closed Container**: Set to track visited nodes
- **Completeness**: Yes (in finite graphs)
- **Optimality**: No - may find longer paths
- **Memory**: O(h) where h is maximum depth
- **Use Case**: When memory is limited or exploring all paths

**2. Breadth-First Search (BFS)**
- **Strategy**: Explores level by level (FIFO)
- **Data Structure**: Queue (First In, First Out)
- **Open Container**: Uses `pop(0)` to get oldest node
- **Closed Container**: Set to track visited nodes
- **Completeness**: Yes
- **Optimality**: Yes (for unweighted graphs - finds path with fewest hops)
- **Memory**: O(b^d) where b is branching factor, d is depth
- **Use Case**: Finding shortest path by number of connections

**Key Functions:**
- `uninformed_search(start, goal, mode)` - Generic search supporting both DFS and BFS
- `visualize_graph()` - Creates side-by-side visualization of both algorithms

**Graph Structure:**
- **17 Polish cities**: Glogow, Poznań, Warsaw, Kraków, Plock, etc.
- **Start**: Glogow
- **Goal**: Plock
- **Edges**: Unweighted connections between cities

**Visualization Features:**
- Color-coded exploration order (darker = explored later)
- Highlighted paths with directional arrows
- Start node (green) and goal node (orange/red)
- Path statistics (length, nodes explored)
- Side-by-side DFS vs BFS comparison

**Example Usage:**
```bash
python 1a.py
```

**Sample Output:**
```
--- Starting DFS Search ---
DFS Path: (['Glogow', 'Poznań', 'Bydgoszcz', 'Włocławek', 'Plock'], 
           ['Glogow', 'Poznań', 'Bydgoszcz', 'Włocławek', 'Plock'])

--- Starting BFS Search ---
BFS Path: (['Glogow', 'Poznań', 'Bydgoszcz', 'Włocławek', 'Plock'], 
           ['Glogow', 'Poznań', 'Leszno', 'Wrocław', 'Bydgoszcz', 'Włocławek', 'Konin', 'Plock'])
```

The visualization window shows both search patterns simultaneously.

#### 1b.py - Informed Search Algorithm (A*)
- **Algorithm**: A* Search
- **Purpose**: Find optimal path using heuristic guidance
- **Graph**: Weighted Polish road network
- **Heuristic**: Straight-line distances to goal (Plock)

**Algorithm Details:**

**A* Search**
- **Strategy**: Best-first search with cost + heuristic
- **Data Structure**: Priority Queue (min-heap)
- **Evaluation Function**: **f(n) = g(n) + h(n)**
  - **g(n)**: Actual cost from start to node n (road distance in km)
  - **h(n)**: Heuristic estimate from n to goal (straight-line distance)
- **Open Container**: Priority queue sorted by f(n)
- **Closed Container**: Set of visited nodes
- **Completeness**: Yes
- **Optimality**: Yes (with admissible heuristic)
- **Memory**: O(b^d)
- **Advantage**: Explores fewer nodes than uninformed search

**Heuristic Function:**
The heuristic uses straight-line distances to Plock:
- Glogow: 200 km
- Poznań: 150 km
- Bydgoszcz: 90 km
- Włocławek: 44 km
- Plock: 0 km (goal)
- And more...

**Admissibility**: The straight-line distance never overestimates actual road distance, making it admissible.

**Key Functions:**
- `a_star_search(start, goal)` - Implements A* with priority queue
- Returns both the optimal path and total distance

**Graph Structure:**
- **17 Polish cities** with weighted edges
- **Edge weights**: Actual road distances in kilometers
- Example: Glogow-Poznań = 90 km, Poznań-Bydgoszcz = 140 km

**Example Usage:**
```bash
python 1b.py
```

**Sample Output:**
```
A* Path Found: Glogow → Poznań → Bydgoszcz → Włocławek → Plock
Total Road Distance: 395 km
```

#### answers.md - Algorithm Analysis & Comparison

Comprehensive discussion comparing BFS, DFS, and A* in the context of finding delivery routes in the Polish road network.

**Topics Covered:**

1. **Breadth-First Search Analysis**
   - Advantages: Optimal by hops, complete
   - Disadvantages: Memory intensive, ignores edge weights
   - Context: Finds path with fewest cities, not shortest distance

2. **Depth-First Search Analysis**
   - Advantages: Low memory overhead, fast in some cases
   - Disadvantages: Non-optimal, risk of long detours
   - Context: May take inefficient route through southern cities

3. **A* Search Analysis**
   - Advantages: Optimal and efficient, targeted search
   - Disadvantages: Heuristic dependency, implementation complexity
   - Context: Most fuel-efficient route using distance heuristic

4. **Summary Comparison Table**

| Feature | BFS | DFS | A* |
|---------|-----|-----|-----|
| **Shortest Path?** | Yes (by hops) | No | Yes (by distance) |
| **Memory Usage** | High | Low | Moderate |
| **Uses Heuristics?** | No | No | Yes |
| **Best For...** | Fewest connections | Limited memory | Fastest overall travel |

**Key Insights:**
- BFS guarantees fewest city transitions but ignores road lengths
- DFS is memory efficient but may find suboptimal routes
- A* combines best of both: optimal paths with efficient search
- Choice depends on problem constraints (memory, optimality needs)

---

## 📸 Screenshots & Visualizations

The `Images/` folder contains comprehensive visual documentation:

### Main GUI Interface
![Main Interface](Images/main.png)
- Clean control panel with multiple network operations
- Interactive graph visualization area
- Real-time network manipulation

### Network Analysis Tools
![Network Analysis](Images/networkanalysis.png)
- Advanced network analysis features
- Statistical computations
- Connectivity metrics

### Network Visualization
![Network Visualization](Images/networkvisualization.png)
- Full graph layout with all cities
- Edge weights displayed
- Interactive node selection

### MST Generation
![MST](Images/mst.png)
- Kruskal's algorithm in action
- Minimum spanning tree highlighted in red
- Total MST weight displayed

### K-Disjoint Paths
![K-Disjoint Paths](Images/kdisjoint.png)
- Multiple independent paths for redundancy
- Edge-disjoint path visualization
- Network resilience demonstration

### Node Failure Simulation
![Node Failure](Images/nodefailure.png)
- Network resilience testing
- Rerouting after node removal
- Impact analysis on connectivity

### Shortest Path Finding
![Shortest Path](Images/shortestpath.png)
- Dijkstra's shortest path algorithm
- Path highlighting with distance
- Source-to-destination routing

### Graph Coloring
![Graph Coloring](Images/graphcoloring.png)
- Vertex coloring algorithm
- Chromatic number visualization
- Color assignment display

### Connected Components
![Show Components](Images/showcomponents.png)
- Connected component analysis
- Component isolation and counting
- Graph partitioning visualization

### Command Hierarchy
![Command Hierarchy](Images/commandhierarchy.png)
- Menu structure and organization
- Available operations overview
- GUI navigation guide

### Tree Optimization
![Optimize Tree](Images/optimizetree.png)
- Tree structure optimization
- Balanced tree generation
- Performance improvements

### Tree Statistics
![Tree Statistics](Images/treestatics.png)
- Tree metrics and properties
- Depth, height, node count
- Balance factor analysis

---

## 🛠️ Installation & Setup

### Prerequisites
```bash
python 3.8+
```

### Required Libraries
```bash
pip install numpy
pip install networkx
pip install matplotlib
pip install tkinter  # Usually comes with Python
```

### Alternative: Install all at once
```bash
pip install numpy networkx matplotlib
```

### Verify Installation
```bash
python -m tkinter  # Should open a test window
python -c "import numpy, networkx, matplotlib; print('All libraries installed!')"
```

---

## 📊 Algorithm Complexity Summary

| Problem | Algorithm | Time Complexity | Space Complexity |
|---------|-----------|-----------------|------------------|
| Sensor Placement | Geometric Median | O(n × k) | O(n) |
| TSP | Simulated Annealing | O(n² × iterations) | O(n) |
| Tile Shatter | Dynamic Programming | O(n³) | O(n²) |
| Service Centers | Tree DP | O(n) | O(h) |
| Smart Grid | Greedy Allocation | O(h × d × s) | O(h × d) |
| Network MST | Kruskal's Algorithm | O(E log E) | O(V + E) |
| Threaded Sort | Parallel Merge Sort | O(n log n) | O(n) |
| DFS | Graph Traversal | O(V + E) | O(h) |
| BFS | Graph Traversal | O(V + E) | O(V) |
| A* Search | Informed Search | O(b^d)* | O(b^d) |

*In practice, A* explores fewer nodes than the worst case when using a good heuristic

**Legend:**
- n = problem size
- k = iterations
- h = tree height/maximum depth
- d = districts/depth
- s = sources
- V = vertices
- E = edges
- b = branching factor

---

## 🎯 Key Concepts Demonstrated

1. **Optimization Techniques**
   - Geometric algorithms
   - Metaheuristics (Simulated Annealing)
   - Greedy algorithms

2. **Dynamic Programming**
   - Interval DP
   - Tree DP

3. **Graph Algorithms**
   - Minimum Spanning Tree
   - Uninformed Search (DFS, BFS)
   - Informed Search (A*)
   - Network resilience
   - Heuristic design

4. **Parallel Computing**
   - Multi-threading
   - Thread synchronization
   - Concurrent sorting

5. **Search Strategies**
   - Depth-First Search (Stack-based)
   - Breadth-First Search (Queue-based)
   - A* (Priority Queue with heuristic)
   - Open/Closed container management

6. **Real-World Applications**
   - IoT network design
   - Route optimization and delivery planning
   - Resource allocation
   - Infrastructure planning
   - Energy management
   - Emergency response systems

---

## 📖 Usage Examples

### Running Individual Scripts

```bash
# Question 1a: Sensor placement
cd "Question One"
python a.py

# Question 1b: TSP optimization
python b.py

# Question 2: Tile shatter game
cd "../Question Two"
python trategictileshatter.py

# Question 3: Service center optimization
cd "../Question Three"
python ServiceCenter.py

# Question 4: Energy distribution
cd "../Question Four"
python SmartGrid.py

# Question 5a: Network simulator GUI
cd "../Question Five"
python GUI.py

# Question 5b: Multi-threaded sorting
python 5b_threading.py

# Question 6a: Uninformed search (DFS & BFS)
cd "../Question Six"
python 1a.py

# Question 6b: Informed search (A*)
python 1b.py
```

### Viewing Analysis
```bash
# View search algorithm comparison
cd "Question Six"
cat answers.md
# Or open in your preferred markdown viewer
```

### Running All Tests
```bash
# Bash script to run all implementations
#!/bin/bash

echo "=== Question 1a: Sensor Placement ==="
cd "Question One" && python a.py

echo -e "\n=== Question 1b: TSP Optimization ==="
python b.py

echo -e "\n=== Question 2: Tile Shatter ==="
cd "../Question Two" && python trategictileshatter.py

echo -e "\n=== Question 3: Service Centers ==="
cd "../Question Three" && python ServiceCenter.py

echo -e "\n=== Question 4: Smart Grid ==="
cd "../Question Four" && python SmartGrid.py

echo -e "\n=== Question 5b: Threading ==="
cd "../Question Five" && python 5b_threading.py

echo -e "\n=== Question 6a: DFS & BFS ==="
cd "../Question Six" && python 1a.py

echo -e "\n=== Question 6b: A* Search ==="
python 1b.py
```

---

## 🔧 Customization

### Modifying Question 1a - Sensor Locations
Edit `a.py`:
```python
ex1_sensors = [[0,1], [1,0], [1,2], [2,1]]  # Add your coordinates
```

### Modifying Question 1b - City Count
Edit `b.py`:
```python
num_cities = 30  # Change to desired number
```

### Modifying Question 4 - Energy Data
Edit `SmartGrid.py`:
```python
demand_table = [
    {"hour": 6, "District A": 20, "District B": 15, "District C": 25},
    # Add more hourly data
]
```

### Modifying Question 5a - Network Topology
Edit `GUI.py`:
```python
edges = [
    ('City1', 'City2', distance),
    # Add more edges
]
```

### Modifying Question 5b - Array Size
Edit `5b_threading.py`:
```python
original_list = [7, 12, 19, 3, 18, 4, 2, 6, 15, 8]  # Modify list
```

### 6a - Graph Structure
Edit `1a.py`:
```python
graph_a = {
    'CityA': ['CityB', 'CityC'],  # Add unweighted connections
    # Add more cities and connections
}
```

### 6b - Weights and Heuristics
Edit `1b.py`:
```python
weighted_graph = {
    'CityA': [('CityB', distance), ...],
    # Add weighted connections
}

h_to_plock = {
    'CityA': straight_line_distance_to_goal,
    # Add heuristic values
}
```

---

## 🧪 Testing

### Individual Tests
All scripts include built-in test cases and can be run directly:

```bash
python <script_name>.py
```

### Expected Outputs

**Question 1a:**
```
Optimal Hub: [1. 1.]
Minimum Distance Sum: 4.00000
```

**Question 1b:**
```
Results using exponential cooling: ~7800-8000
Results using linear cooling: ~8000-8300
```

**Question 2:**
```
Example 1 Output: 167
Example 2 Output: 10
```

**Question 3:**
```
Minimum Service Centers Required: 2
```

**Question 5b:**
```
Final Sorted List: [2, 3, 4, 6, 7, 8, 12, 15, 18, 19]
```

**Question 6a:**
```
Both DFS and BFS should find valid paths from Glogow to Plock
Visualization window shows exploration patterns
```

**Question 6b:**
```
A* Path Found: Glogow → Poznań → Bydgoszcz → Włocławek → Plock
Total Road Distance: 395 km
```

### Verification
```bash
# Verify all algorithms find valid paths
cd "Question Six"

# Run DFS/BFS
python 1a.py
# Expected: Both find paths, visualization shows different exploration patterns

# Run A*
python 1b.py
# Expected: Optimal 395 km path
```

---



## 📝 Notes

- **Question 1a**: Uses Weiszfeld's algorithm for geometric median calculation
- **Question 1b**: Compares exponential vs linear cooling schedules in SA
- **Question 2**: Implements interval DP similar to burst balloons problem
- **Question 3**: Uses tree DP with three states (uncovered, has center, covered)
- **Question 4**: Prioritizes renewable energy sources by cost
- **Question 5a**: Interactive visualization requires display environment (X11, Wayland, etc.)
- **Question 5b**: Demonstrates thread synchronization with join() operations
- **Question 6a**: Provides visual comparison of DFS (depth-first) vs BFS (breadth-first)
- **Question 6b**: Uses admissible heuristic (straight-line distance ≤ actual distance)
- **answers.md**: Provides theoretical analysis and practical insights for search algorithms

---

## 🐛 Troubleshooting

### GUI doesn't display (Question 5a, 6a)
- Ensure `tkinter` is installed: `python -m tkinter`
- On Linux: `sudo apt-get install python3-tk`
- On macOS: Tkinter comes with Python
- On Windows: Reinstall Python with Tk/Tcl option

### Matplotlib visualization issues
```python
import matplotlib
matplotlib.use('TkAgg')  # Add at top of script
```

### Import errors
```bash
pip install --upgrade numpy networkx matplotlib
```

### Threading issues (Question 5b)
- Ensure Python version is 3.x
- Threading module is built-in, no installation needed
- If race conditions occur, results may vary slightly

### Graph search returns None (Question 6)
- Verify graph connectivity
- Check start and goal nodes exist in graph
- Ensure heuristic values are defined for all nodes (Question 6b)

### NetworkX visualization doesn't show
```bash
# Install matplotlib backend
pip install matplotlib --upgrade

# Check display environment
echo $DISPLAY  # Should show :0 or similar on Linux
```

---

## 📚 References

### Algorithms
- **Geometric Median**: Weiszfeld's Algorithm (1937)
- **Simulated Annealing**: Kirkpatrick, Gelatt, and Vecchi (1983)
- **Dynamic Programming**: Bellman's Principle of Optimality
- **Kruskal's Algorithm**: Minimum Spanning Tree (1956)
- **Depth-First Search**: Tarjan's formalization
- **Breadth-First Search**: Moore's shortest path algorithm
- **A* Search**: Hart, Nilsson, and Raphael (1968)
- **Merge Sort**: Von Neumann (1945)

### Libraries
- **NetworkX**: Graph algorithms and visualization
- **NumPy**: Numerical computing with arrays
- **Matplotlib**: Plotting and data visualization
- **Threading**: Python standard library for concurrency
- **Heapq**: Efficient priority queue implementation
- **Collections**: Deque for efficient queue operations

### Problem Types
- **Facility Location Problem** (Question 1a)
- **Traveling Salesman Problem** (Question 1b)
- **Interval Dynamic Programming** (Question 2)
- **Set Cover Problem** (Question 3)
- **Resource Allocation** (Question 4)
- **Network Design** (Question 5)
- **Graph Search** (Question 6)




## 👥 Authors

Created as part of Advanced Algorithms coursework by Prajwal Bhandari.

---



#

## 🔍 Algorithm Selection Guide

**When to use each algorithm:**

| Scenario | Recommended Algorithm | File |
|----------|----------------------|------|
| Find center point for facilities | Geometric Median | Question One/a.py |
| Optimize tour of locations | Simulated Annealing | Question One/b.py |
| Maximize sequential decision value | Interval DP | Question Two/trategictileshatter.py |
| Minimize coverage facilities | Tree DP | Question Three/ServiceCenter.py |
| Allocate limited resources | Greedy with constraints | Question Four/SmartGrid.py |
| Find minimal network connections | Kruskal's MST | Question Five/GUI.py |
| Sort data in parallel | Threaded Merge Sort | Question Five/5b_threading.py |
| Explore all paths (memory limited) | DFS | Question Six/1a.py |
| Find fewest hops | BFS | Question Six/1a.py |
| Find shortest weighted path | A* | Question Six/1b.py |

---

## 📈 Performance Benchmarks

**Typical execution times on modern hardware:**

| Script | Execution Time | Notes |
|--------|---------------|-------|
| a.py | < 0.1s | Fast convergence |
| b.py | 2-5s | Depends on cooling schedule |
| trategictileshatter.py | < 0.1s | Small input size |
| ServiceCenter.py | < 0.1s | Linear tree traversal |
| SmartGrid.py | < 0.1s | Greedy is fast |
| 5b_threading.py | < 0.5s | Thread overhead minimal |
| 1a.py | 1-2s | Includes visualization |
| 1b.py | < 0.1s | A* is efficient |

---

