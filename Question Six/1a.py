# Task 6: Uninformed Search Algorithms (DFS and BFS)

import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# State Space Representation based on Diagram (a) [cite: 369]
graph_a = {
    'Glogow': ['Poznań', 'Leszno', 'Wrocław'],
    'Poznań': ['Glogow', 'Bydgoszcz', 'Konin'],
    'Leszno': ['Glogow', 'Poznań', 'Kalisz'],
    'Bydgoszcz': ['Poznań', 'Włocławek'],
    'Włocławek': ['Bydgoszcz', 'Konin', 'Plock'],
    'Konin': ['Poznań', 'Włocławek', 'Łódź'],
    'Plock': ['Włocławek', 'Warsaw'],
    'Wrocław': ['Glogow', 'Opole'],
    'Kalisz': ['Leszno', 'Łódź'],
    'Łódź': ['Konin', 'Kalisz', 'Warsaw', 'Radom', 'Katowice'],
    'Warsaw': ['Plock', 'Łódź', 'Radom'],
    'Opole': ['Wrocław', 'Częstochowa', 'Katowice'],
    'Częstochowa': ['Opole', 'Katowice'],
    'Katowice': ['Opole', 'Częstochowa', 'Łódź', 'Kraków'],
    'Radom': ['Warsaw', 'Łódź', 'Kielce'],
    'Kielce': ['Radom', 'Kraków'],
    'Kraków': ['Katowice', 'Kielce']
}

def uninformed_search(start, goal, mode='DFS'):
    # Open Container: Stack for DFS (LIFO), Queue for BFS (FIFO) [cite: 370, 372]
    open_container = [(start, [start])]
    # Closed Container: Set to track visited nodes [cite: 370, 372]
    closed_container = set()
    # Track exploration order for visualization
    exploration_order = []

    print(f"--- Starting {mode} Search ---")
    while open_container:
        # Extract node based on mode
        node, path = open_container.pop() if mode == 'DFS' else open_container.pop(0)

        if node == goal:
            return path, exploration_order

        if node not in closed_container:
            closed_container.add(node)
            exploration_order.append(node)
            for neighbor in graph_a.get(node, []):
                if neighbor not in closed_container:
                    open_container.append((neighbor, path + [neighbor]))
    return None, exploration_order

def visualize_graph(path_dfs=None, path_bfs=None, exploration_dfs=None, exploration_bfs=None):
    """Visualize the graph with DFS and BFS paths highlighted"""
    # Create NetworkX graph
    G = nx.Graph()
    for node, neighbors in graph_a.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)
    
    # Create figure with subplots
    fig, axes = plt.subplots(1, 2, figsize=(18, 8))
    fig.suptitle('Uninformed Search Visualization: DFS vs BFS', fontsize=16, fontweight='bold')
    
    # Use consistent layout for both plots
    pos = nx.spring_layout(G, seed=42, k=2, iterations=50)
    
    # ===== DFS Visualization =====
    ax1 = axes[0]
    ax1.set_title('Depth-First Search (DFS)', fontsize=14, fontweight='bold', pad=20)
    
    # Draw all edges in light gray
    nx.draw_networkx_edges(G, pos, ax=ax1, edge_color='#e0e0e0', width=2, alpha=0.6)
    
    # Draw all nodes
    nx.draw_networkx_nodes(G, pos, ax=ax1, node_color='#90caf9', 
                          node_size=1500, edgecolors='#1976d2', linewidths=2)
    
    # Highlight explored nodes in order
    if exploration_dfs:
        for i, node in enumerate(exploration_dfs):
            color = plt.cm.YlOrRd(0.3 + (i / len(exploration_dfs)) * 0.5)
            nx.draw_networkx_nodes(G, pos, nodelist=[node], ax=ax1,
                                  node_color=[color], node_size=1500, 
                                  edgecolors='#d32f2f', linewidths=2.5)
    
    # Highlight DFS path
    if path_dfs and len(path_dfs) > 1:
        path_edges = [(path_dfs[i], path_dfs[i+1]) for i in range(len(path_dfs)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax1,
                              edge_color='#d32f2f', width=4, arrows=True,
                              arrowsize=20, arrowstyle='->', connectionstyle='arc3,rad=0.1')
        
        # Highlight start and goal nodes
        nx.draw_networkx_nodes(G, pos, nodelist=[path_dfs[0]], ax=ax1,
                              node_color='#4caf50', node_size=1800, 
                              edgecolors='#1b5e20', linewidths=3)
        nx.draw_networkx_nodes(G, pos, nodelist=[path_dfs[-1]], ax=ax1,
                              node_color='#ff5722', node_size=1800, 
                              edgecolors='#bf360c', linewidths=3)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, ax=ax1, font_size=8, font_weight='bold')
    
    # Add path info
    if path_dfs:
        path_str = ' → '.join(path_dfs)
        ax1.text(0.5, -0.05, f'Path: {path_str}\nLength: {len(path_dfs)} nodes | Explored: {len(exploration_dfs)} nodes',
                transform=ax1.transAxes, ha='center', fontsize=10,
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    ax1.axis('off')
    
    # ===== BFS Visualization =====
    ax2 = axes[1]
    ax2.set_title('Breadth-First Search (BFS)', fontsize=14, fontweight='bold', pad=20)
    
    # Draw all edges in light gray
    nx.draw_networkx_edges(G, pos, ax=ax2, edge_color='#e0e0e0', width=2, alpha=0.6)
    
    # Draw all nodes
    nx.draw_networkx_nodes(G, pos, ax=ax2, node_color='#90caf9', 
                          node_size=1500, edgecolors='#1976d2', linewidths=2)
    
    # Highlight explored nodes in order
    if exploration_bfs:
        for i, node in enumerate(exploration_bfs):
            color = plt.cm.YlGn(0.3 + (i / len(exploration_bfs)) * 0.5)
            nx.draw_networkx_nodes(G, pos, nodelist=[node], ax=ax2,
                                  node_color=[color], node_size=1500, 
                                  edgecolors='#388e3c', linewidths=2.5)
    
    # Highlight BFS path
    if path_bfs and len(path_bfs) > 1:
        path_edges = [(path_bfs[i], path_bfs[i+1]) for i in range(len(path_bfs)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax2,
                              edge_color='#388e3c', width=4, arrows=True,
                              arrowsize=20, arrowstyle='->', connectionstyle='arc3,rad=0.1')
        
        # Highlight start and goal nodes
        nx.draw_networkx_nodes(G, pos, nodelist=[path_bfs[0]], ax=ax2,
                              node_color='#4caf50', node_size=1800, 
                              edgecolors='#1b5e20', linewidths=3)
        nx.draw_networkx_nodes(G, pos, nodelist=[path_bfs[-1]], ax=ax2,
                              node_color='#ff5722', node_size=1800, 
                              edgecolors='#bf360c', linewidths=3)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, ax=ax2, font_size=8, font_weight='bold')
    
    # Add path info
    if path_bfs:
        path_str = ' → '.join(path_bfs)
        ax2.text(0.5, -0.05, f'Path: {path_str}\nLength: {len(path_bfs)} nodes | Explored: {len(exploration_bfs)} nodes',
                transform=ax2.transAxes, ha='center', fontsize=10,
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
    
    ax2.axis('off')
    
    # Add legend
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#4caf50', 
                  markersize=12, label='Start Node', markeredgecolor='#1b5e20', markeredgewidth=2),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#ff5722', 
                  markersize=12, label='Goal Node', markeredgecolor='#bf360c', markeredgewidth=2),
        plt.Line2D([0], [0], color='#d32f2f', linewidth=3, label='DFS Path'),
        plt.Line2D([0], [0], color='#388e3c', linewidth=3, label='BFS Path'),
    ]
    fig.legend(handles=legend_elements, loc='upper center', ncol=4, 
              bbox_to_anchor=(0.5, 0.98), fontsize=10, frameon=True, fancybox=True, shadow=True)
    
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()

# Execution
if __name__ == "__main__":
    start_city, goal_city = 'Glogow', 'Plock'
    
    print("="*60)
    print(f"Searching from {start_city} to {goal_city}")
    print("="*60)
    
    # Run DFS
    dfs_path, dfs_exploration = uninformed_search(start_city, goal_city, 'DFS')
    print(f"\nDFS Path: {dfs_path}")
    print(f"DFS Path Length: {len(dfs_path)} nodes")
    print(f"DFS Nodes Explored: {len(dfs_exploration)}")
    print(f"DFS Exploration Order: {dfs_exploration}")
    
    # Run BFS
    bfs_path, bfs_exploration = uninformed_search(start_city, goal_city, 'BFS')
    print(f"\nBFS Path: {bfs_path}")
    print(f"BFS Path Length: {len(bfs_path)} nodes")
    print(f"BFS Nodes Explored: {len(bfs_exploration)}")
    print(f"BFS Exploration Order: {bfs_exploration}")
    
    print("\n" + "="*60)
    print("Comparison:")
    print("="*60)
    print(f"DFS found a path of length {len(dfs_path)} exploring {len(dfs_exploration)} nodes")
    print(f"BFS found a path of length {len(bfs_path)} exploring {len(bfs_exploration)} nodes")
    print(f"BFS guarantees shortest path: {len(bfs_path) <= len(dfs_path)}")
    
    # Visualize both paths
    print("\nGenerating visualization...")
    visualize_graph(dfs_path, bfs_path, dfs_exploration, bfs_exploration)