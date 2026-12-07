"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    visited = set() # Set to keep track of visited nodes, ensuring each node is processed only once
    queue = deque([start]) # BFS uses a queue to explore nodes level by level, ensuring that all neighbors of a node are visited before moving deeper into the graph.
    traversal_order = [] # List to keep track of the order in which nodes are visited

    while queue:
        current = queue.popleft()
        if current not in visited:
            visited.add(current)
            traversal_order.append(current)

            # Add unvisited neighbors to the queue
            for neighbor in graph.get(current, []):
                if neighbor not in visited:
                    queue.append(neighbor)

    return traversal_order
# BFS differs from depth-first traversal in that it explores all neighbors of a node before moving on to the next level, while depth-first traversal goes as deep as possible along one branch before backtracking.


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    for node, neighbors in graph.items():
        print(f"{node}: {neighbors} # Node {node} is connected to {neighbors}")
        # The nodes represent points or locations in the graph, and the edges are the connections or paths between them.


    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.
    print("\n=== BFS TRAVERSAL ===")
    start_node = 'A'
    traversal_order = bfs(graph, start_node)
    print(f"\nBFS traversal starting from node {start_node}: {traversal_order}")
    # BFS visits nodes level by level, exploring all neighbors of the current node before moving to the next level of nodes.
    graph['G'] = ['E']  # Adding a new node G connected to E
    graph['E'].append('G') # Adding the connection from E to G
    updated_traversal_order = bfs(graph, start_node)
    print(f"Updated BFS traversal after adding node G: {updated_traversal_order}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.


    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Start from a different node
    start_node = 'D'
    traversal_order = bfs(graph, start_node)
    print(f"\nBFS traversal starting from node {start_node}: {traversal_order}")
    # Starting from node D, BFS visits D first, then its neighbor B, and then the neighbors of B, and so on until all reachable nodes are visited.

    # Edge case 2: Disconnected graph
    disconnected_graph = {
        'A': ['B'],
        'B': ['A'],
        'C': ['D'],
        'D': ['C']
    }
    traversal_order = bfs(disconnected_graph, 'A')
    print(f"\nBFS traversal in disconnected graph: {traversal_order}")
    # BFS only visits nodes connected to the starting node, and C and D are disconnected from A and B, so they are not included in the traversal

if __name__ == "__main__":
    main()