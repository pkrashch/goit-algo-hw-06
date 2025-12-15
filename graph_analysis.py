import networkx as nx
import matplotlib.pyplot as plt

# ==============================================================================
# TASK 1: Graph Creation, Visualization, and Basic Analysis
# We model a simplified urban transport network.
# ==============================================================================

def task_1_create_and_analyze_graph():
    """
    Creates a simple undirected graph, visualizes it, and calculates basic properties.
    """
    print("--- TASK 1: Graph Creation and Analysis ---")
    
    G = nx.Graph()
    nodes = [
        'Center', 'Station', 'Park', 'Museum', 
        'University', 'Library', 'Market Square'
    ]
    G.add_nodes_from(nodes)
    G.add_edges_from([
        ('Center', 'Station'), ('Center', 'Park'), 
        ('Center', 'Museum'), ('Station', 'University'), 
        ('Park', 'Library'), ('Museum', 'Market Square'), 
        ('University', 'Library'), ('Library', 'Market Square'),
        ('Station', 'Park')
    ])

    print(f"Graph created with {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")
    
    # Basic Characteristics Analysis
    print("\nBasic Graph Characteristics:")
    print(f"Number of Nodes (n): {G.number_of_nodes()}")
    print(f"Number of Edges (m): {G.number_of_edges()}")

    # Degree of nodes 
    degrees = dict(G.degree())
    print("\nNode Degrees:")
    for node, degree in degrees.items():
        print(f"  {node}: {degree}")
        
    # Density
    density = nx.density(G)
    print(f"\nGraph Density: {density:.4f}")
    
    # 3. Visualization
    plt.figure(figsize=(10, 7))
    pos = nx.spring_layout(G, seed=42)
    
    nx.draw(
        G, pos, 
        with_labels=True, 
        node_size=2500, 
        node_color='#87CEEB', 
        font_size=10, 
        font_weight='bold', 
        edge_color='#808080', 
        linewidths=1,
        edgecolors='#4682B4' 
    )
    plt.title("Simplified Urban Transport Network Model")
    plt.show()
    
    return G

# ==============================================================================
# TASK 2: DFS and BFS Path Finding and Comparison
# ==============================================================================

def task_2_pathfinding(G):
    """
    Uses DFS and BFS to find paths between two nodes and compares the results.
    """
    print("\n--- TASK 2: DFS vs BFS Pathfinding ---")
    
    start_node = 'Center'
    end_node = 'Market Square'
    
    print(f"Searching path from '{start_node}' to '{end_node}':")

    # --- Depth-First Search (DFS) ---
    # DFS explores as far as possible along each branch. 
    try:
        path_dfs = next(nx.all_simple_paths(G, source=start_node, target=end_node))
        print(f"\n1. DFS Path: {path_dfs}")
        print(f"   Length (edges): {len(path_dfs) - 1}")
    except StopIteration:
        print("1. DFS Path: Not found.")
        path_dfs = None

    # --- Breadth-First Search (BFS) ---
    # BFS explores level by level and always finds the shortest path (by edge count).
    try:
        path_bfs = nx.shortest_path(G, source=start_node, target=end_node)
        print(f"\n2. BFS Path (Shortest by edges): {path_bfs}")
        print(f"   Length (edges): {len(path_bfs) - 1}")
    except nx.NetworkXNoPath:
        print("2. BFS Path: Not found.")
        path_bfs = None
        
    # --- Comparison Rationale (for readme.md) ---
    print("\n--- Comparison Rationale ---")
    print("BFS guarantees finding the shortest path in an unweighted graph (by the number of edges).")
    print("DFS finds *a* path, but it is not guaranteed to be the shortest.")
    if path_dfs and path_bfs and path_dfs == path_bfs:
        print("In this case, both paths are identical because the shortest path (2 edges) was likely the first one DFS explored.")
    elif path_dfs and path_bfs:
        print("The paths are different. BFS found the optimal path (fewest stops), while DFS found a longer path due to its depth-first exploration order.")


# ==============================================================================
# TASK 3: Dijkstra's Algorithm for Shortest Weighted Path
# We add weights (e.g., travel time in minutes) to the graph.
# ==============================================================================

def task_3_dijkstra():
    """
    Creates a weighted graph and uses Dijkstra's algorithm to find the 
    shortest paths (by weight) from a source node to all others.
    """
    print("\n--- TASK 3: Dijkstra's Algorithm ---")
    
    # 1. Create a Weighted Graph
    W = nx.Graph()
    # Adding edges with weights
    W.add_weighted_edges_from([
        ('Center', 'Station', 10), 
        ('Center', 'Park', 8), 
        ('Center', 'Museum', 5), 
        ('Station', 'University', 7), 
        ('Park', 'Library', 4), 
        ('Museum', 'Market Square', 6), 
        ('University', 'Library', 9), 
        ('Library', 'Market Square', 3), 
        ('Station', 'Park', 12)
    ])
    
    # 2. Dijkstra's Algorithm Implementation
    start_node = 'Center'
    
    print(f"\nFinding shortest paths (by travel time/weight) from: '{start_node}'")

    # 1. Find the shortest path lengths (total weight)
    shortest_lengths = nx.single_source_dijkstra_path_length(W, source=start_node)
    
    # 2. Find the shortest paths (sequence of nodes)
    shortest_paths = nx.single_source_dijkstra_path(W, source=start_node)

    # 3. Output Results
    print("\nShortest Paths and Total Weights:")
    for target_node, length in shortest_lengths.items():
        if target_node != start_node:
            path = shortest_paths[target_node]
            print(f"-> To '{target_node}':")
            print(f"  Path: {path}")
            print(f"  Total Weight: {length}")
    
    # Example comparison: Path to Market Square
    specific_target = 'Market Square'
    shortest_path_to_market = nx.dijkstra_path(W, source=start_node, target=specific_target) 
    shortest_length_to_market = nx.dijkstra_path_length(W, source=start_node, target=specific_target) 

    print(f"\n--- Comparison Example ---")
    print(f"Dijkstra's shortest path (by weight) to '{specific_target}': {shortest_path_to_market}")
    print(f"Total Weight: {shortest_length_to_market}")

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================
if __name__ == "__main__":
    # Execute Task 1: Create and Analyze Graph
    G = task_1_create_and_analyze_graph()
    
    # Execute Task 2: DFS and BFS
    task_2_pathfinding(G)
    
    # Execute Task 3: Dijkstra
    task_3_dijkstra()