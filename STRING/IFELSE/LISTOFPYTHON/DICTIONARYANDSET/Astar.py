import heapq

class Node:
    def __init__(self, name, parent=None, g=0, h=0):
        self.name = name
        self.parent = parent
        self.g = g  # Cost from start node
        self.h = h  # Heuristic (estimated cost to goal)
        self.f = g + h  # Total cost

    def __lt__(self, other):
        return self.f < other.f

def astar(graph, heuristics, start, goal):
    open_list = []
    closed_list = set()

    # push start node
    start_node = Node(start, None, 0, heuristics[start])
    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)

        if current_node.name == goal:
            # Reconstruct path
            path = []
            while current_node:
                path.append(current_node.name)
                current_node = current_node.parent
            return path[::-1]  # Reverse path

        closed_list.add(current_node.name)

        # Explore neighbors
        for neighbor, cost in graph[current_node.name].items():
            if neighbor in closed_list:
                continue

            g = current_node.g + cost
            h = heuristics[neighbor]
            neighbor_node = Node(neighbor, current_node, g, h)

            # Check if neighbor is already in open_list with lower cost
            if any(open_node.name == neighbor and open_node.g <= g for open_node in open_list):
                continue

            heapq.heappush(open_list, neighbor_node)

    return None  # No path found

# Example usage
if __name__ == "__main__":
    # Graph as adjacency list with edge costs
    graph = {
        'A': {'B': 1, 'C': 3},
        'B': {'D': 3, 'E': 1},
        'C': {'F': 5},
        'D': {},
        'E': {'F': 2},
        'F': {}
    }

    # Heuristic values (straight-line distance estimates to goal 'F')
    heuristics = {
        'A': 6,
        'B': 4,
        'C': 4,
        'D': 4,
        'E': 2,
        'F': 0
    }

    path = astar(graph, heuristics, 'A', 'F')
    print("Shortest Path:", path)