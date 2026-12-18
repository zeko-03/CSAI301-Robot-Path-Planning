from collections import deque
from time import perf_counter

from grid import START, GOAL, create_grid, get_neighbors

def bfs(grid, start=START, goal=GOAL):
    """Run Breadth-First Search using a FIFO queue and a visited set."""

    start_time = perf_counter()
    
    # Mark states as visited when they enter the queue to avoid duplicates.
    frontier = deque([start])
    visited = {start}

    parent = {start: None}
    costs = {start: 0}

    nodes_generated = 1
    nodes_expanded = 0
    max_frontier_size = 1

    expansion_order = []
    
    while frontier:

        current = frontier.popleft()

        nodes_expanded += 1
        expansion_order.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(grid, current)

        for neighbor, step_cost in neighbors:

            if neighbor not in visited:

                visited.add(neighbor)

                parent[neighbor] = current

                costs[neighbor] = costs[current] + step_cost

                frontier.append(neighbor)

                nodes_generated += 1

        if len(frontier) > max_frontier_size:
            max_frontier_size = len(frontier)

    running_time = perf_counter() - start_time

    if goal not in parent:

        return {
            "path": None,
            "path_cost": None,
            "nodes_generated": nodes_generated,
            "nodes_expanded": nodes_expanded,
            "max_frontier_size": max_frontier_size,
            "running_time": running_time,
            "expansion_order": expansion_order
        }

    path = []

    current = goal

    while current is not None:

        path.append(current)

        current = parent[current]

    path.reverse()

    return {
        "path": path,
        "path_cost": costs[goal],
        "nodes_generated": nodes_generated,
        "nodes_expanded": nodes_expanded,
        "max_frontier_size": max_frontier_size,
        "running_time": running_time,
        "expansion_order": expansion_order
    }

def main():

    grid = create_grid()

    result = bfs(grid)

    print("Algorithm: BFS")

    print("Start:", START)
    print("Goal:", GOAL)

    print("Path found:", result["path"] is not None)

    print("Path cost:", result["path_cost"])

    if result["path"] is not None:
        print("Path length (moves):", len(result["path"]) - 1)
    else:
        print("Path length (moves): None")

    print("Nodes generated:", result["nodes_generated"])

    print("Nodes expanded:", result["nodes_expanded"])

    print("Maximum frontier size:", result["max_frontier_size"])

    print("Running time (seconds):", result["running_time"])

    print("Expansion order (first 20):")
    print(result["expansion_order"][:20])


if __name__ == "__main__":
    main()