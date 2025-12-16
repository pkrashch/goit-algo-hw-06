import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import heapq
import sys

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
# CUSTOM ALGORITHMS (For Task 2 & 3)
# ==============================================================================

def dfs_path(graph, start, end):
    """
    Custom DFS implementation using a list as a Stack (LIFO).
    """
    # Stack stores tuples: (current_node, path_so_far)
    stack = [(start, [start])] 
    visited = set()

    while stack:
        (vertex, path) = stack.pop()
        
        if vertex == end:
            return path # Path found

        if vertex not in visited:
            visited.add(vertex)
            
            # Explore neighbors: reverse list() ensures a specific exploration order
            for neighbor in reversed(list(graph.neighbors(vertex))):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None

def bfs_path(graph, start, end):
    """
    Custom BFS implementation using collections.deque as a Queue (FIFO).
    """
    # Queue stores tuples: (current_node, path_so_far)
    queue = deque([(start, [start])]) 
    visited = {start}

    while queue:
        (vertex, path) = queue.popleft()

        if vertex == end:
            return path # Shortest path found

        for neighbor in graph.neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return None

def dijkstra_algorithm(graph, start_node):
    """
    Custom Dijkstra's algorithm implementation using heapq (Min-Priority Queue).
    """
    # Priority Queue: stores (distance, node)
    pq = [(0, start_node)]
    
    # Stores the minimum distance found so far
    distances = {node: float('inf') for node in graph.nodes}
    distances[start_node] = 0
    
    # Stores the predecessor of each node for path reconstruction
    predecessors = {}

    while pq:
        (current_distance, current_node) = heapq.heappop(pq)

        # If we have found a shorter path already, skip
        if current_distance > distances[current_node]:
            continue

        # Iterate over neighbors (adjacencies)
        for neighbor in graph.neighbors(current_node):
            
            # Get the weight of the edge (graph[u][v].get('weight', 1))
            # We assume weighted edges are present as per Task 3 setup
            weight = graph[current_node][neighbor].get('weight', 1) 
            
            distance = current_distance + weight

            # Relaxation step: If a shorter path is found
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
                
    # Reconstruct the full path from start_node to a target node
    def reconstruct_path(target):
        path = []
        current = target
        while current in predecessors:
            path.append(current)
            current = predecessors[current]
        
        if path or target == start_node:
            path.append(start_node)
            return path[::-1] # Reverse to get path from start to target
        return None

    # Construct the dictionary of shortest paths
    shortest_paths = {node: reconstruct_path(node) for node in graph.nodes if distances[node] != float('inf')}
    
    return distances, shortest_paths

# ==============================================================================
# TASK 2: DFS and BFS Path Finding and Comparison
# ==============================================================================

def task_2_pathfinding(G):
    """
    Uses custom DFS and BFS implementations to find paths and compares results.
    """
    print("\n--- TASK 2: DFS vs BFS Pathfinding (Custom Implementation) ---")
    
    start_node = 'Center'
    end_node = 'Market Square'
    
    print(f"Searching path from '{start_node}' to '{end_node}':")

    # --- Depth-First Search (DFS) using custom function ---
    path_dfs = dfs_path(G, start_node, end_node)
    if path_dfs:
        print(f"\n1. DFS Path (Custom): {path_dfs}")
        print(f"   Length (edges): {len(path_dfs) - 1}")
    else:
        print("1. DFS Path: Not found.")

    # --- Breadth-First Search (BFS) using custom function ---
    path_bfs = bfs_path(G, start_node, end_node)
    if path_bfs:
        print(f"\n2. BFS Path (Custom, Shortest by edges): {path_bfs}")
        print(f"   Length (edges): {len(path_bfs) - 1}")
    else:
        print("2. BFS Path: Not found.")
    
    # --- Comparison Rationale (for readme.md) ---
    print("\n--- Comparison Rationale ---")
    print("BFS guarantees finding the shortest path in an unweighted graph (by the number of edges).")
    print("DFS finds *a* path, but it is not guaranteed to be the shortest.")
    if path_dfs and path_bfs and path_dfs == path_bfs:
        print("In this case, both paths are identical because the shortest path (2 edges) was likely the first one DFS explored due to the graph's structure.")
    elif path_dfs and path_bfs:
        print("The paths are different. BFS found the optimal path (fewest stops), while DFS found a longer path due to its depth-first exploration order.")


# ==============================================================================
# TASK 3: Dijkstra's Algorithm for Shortest Weighted Path
# ==============================================================================

def task_3_dijkstra():
    """
    Creates a weighted graph and uses custom Dijkstra's algorithm to find the 
    shortest paths (by weight) from a source node to all others.
    """
    print("\n--- TASK 3: Dijkstra's Algorithm (Custom Implementation) ---")
    
    # Create a Weighted Graph
    W = nx.Graph()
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
    
    start_node = 'Center'
    
    print(f"\nFinding shortest paths (by travel time/weight) from: '{start_node}'")

    # Execute Custom Dijkstra's Algorithm
    distances, shortest_paths = dijkstra_algorithm(W, start_node)

    # Output Results
    print("\nShortest Paths and Total Weights:")
    for target_node, length in distances.items():
        if target_node != start_node and length != float('inf'):
            path = shortest_paths.get(target_node, "Path not found")
            print(f"-> To '{target_node}':")
            print(f"  Path: {path}")
            print(f"  Total Weight: {length}")
    
    # Example comparison: Path to Market Square
    specific_target = 'Market Square'
    path_to_market = shortest_paths.get(specific_target, "N/A")
    length_to_market = distances.get(specific_target, "N/A")

    print(f"\n--- Comparison Example ---")
    print(f"Dijkstra's shortest path (by weight) to '{specific_target}': {path_to_market}")
    print(f"Total Weight: {length_to_market}")
    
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