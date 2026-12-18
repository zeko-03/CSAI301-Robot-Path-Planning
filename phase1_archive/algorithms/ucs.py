import heapq
from itertools import count
from time import perf_counter

from grid import START, GOAL, create_grid, get_neighbors


def ucs(grid, start=START, goal=GOAL):
    """Run Uniform-Cost Search using accumulated path cost as priority."""

    start_time = perf_counter()

    tie_breaker = count()

    frontier = []

    heapq.heappush(frontier, (0, next(tie_breaker), start))

    best_cost = {start: 0}
    parent = {start: None}

    # Track active unique states currently waiting in the frontier.
    expanded = set()
    open_cost = {start: 0}

    nodes_generated = 1
    nodes_expanded = 0
    max_frontier_size = 1

    expansion_order = []
    

    while frontier:

        current_cost, _, current = heapq.heappop(frontier)

        if current_cost != best_cost.get(current):
            continue

        if current in expanded:
            continue

        open_cost.pop(current, None)

        expanded.add(current)

        nodes_expanded += 1
        expansion_order.append(current)

        if current == goal:
            break

        neighbors = get_neighbors(grid, current)

        for neighbor, step_cost in neighbors:

            if neighbor in expanded:
                continue

            new_cost = current_cost + step_cost

            if new_cost < best_cost.get(neighbor, float("inf")):

                nodes_generated += 1

                best_cost[neighbor] = new_cost

                parent[neighbor] = current

                open_cost[neighbor] = new_cost

                heapq.heappush(
                    frontier,
                    (new_cost, next(tie_breaker), neighbor)
                )

        if len(open_cost) > max_frontier_size:
            max_frontier_size = len(open_cost)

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
        "path_cost": best_cost[goal],
        "nodes_generated": nodes_generated,
        "nodes_expanded": nodes_expanded,
        "max_frontier_size": max_frontier_size,
        "running_time": running_time,
        "expansion_order": expansion_order
    }

def main():

    grid = create_grid()

    result = ucs(grid)

    print("Algorithm: UCS")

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