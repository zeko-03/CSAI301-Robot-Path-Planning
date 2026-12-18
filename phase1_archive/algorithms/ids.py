from time import perf_counter

from grid import START, GOAL, OBSTACLE, create_grid, get_neighbors


def ids(grid, start=START, goal=GOAL):
    """Run Iterative Deepening Search with a fresh depth limit each iteration."""

    start_time = perf_counter()

    total_generated = 0
    total_expanded = 0
    max_frontier_size = 0

    expansion_order = []

    walkable_cells = sum(
        1 for row in grid for cell in row
        if cell != OBSTACLE
    )
    
    
    max_depth = walkable_cells - 1
    # Restart depth-limited DFS with an increasing depth limit.
    
    for depth_limit in range(max_depth + 1):

        frontier = [(start, 0)]

        best_depth = {start: 0}
        parent = {start: None}

        total_generated += 1

        if len(frontier) > max_frontier_size:
            max_frontier_size = len(frontier)

        while frontier:

            current, depth = frontier.pop()

            total_expanded += 1
            expansion_order.append(current)

            if current == goal:
                
                running_time = perf_counter() - start_time


                path = []
                node = goal

                while node is not None:
                    path.append(node)
                    node = parent[node]

                path.reverse()

                path_cost = sum(
                    grid[r][c] for r, c in path[1:]
                )


                return {
                    "path": path,
                    "path_cost": path_cost,
                    "nodes_generated": total_generated,
                    "nodes_expanded": total_expanded,
                    "max_frontier_size": max_frontier_size,
                    "running_time": running_time,
                    "expansion_order": expansion_order,
                    "depth_limit": depth_limit,
                    "iterations": depth_limit + 1
                }

            if depth == depth_limit:
                continue

            neighbors = get_neighbors(grid, current)
            
            # Keep a state only when it is reached at a smaller depth.
            for neighbor, step_cost in reversed(neighbors):

                new_depth = depth + 1

                if new_depth < best_depth.get(
                    neighbor, float("inf")
                ):

                    best_depth[neighbor] = new_depth
                    parent[neighbor] = current

                    frontier.append((neighbor, new_depth))

                    total_generated += 1

            if len(frontier) > max_frontier_size:
                max_frontier_size = len(frontier)

    running_time = perf_counter() - start_time

    return {
        "path": None,
        "path_cost": None,
        "nodes_generated": total_generated,
        "nodes_expanded": total_expanded,
        "max_frontier_size": max_frontier_size,
        "running_time": running_time,
        "expansion_order": expansion_order,
        "depth_limit": None,
        "iterations": max_depth + 1
    }


def main():

    grid = create_grid()

    result = ids(grid)

    print("Algorithm: IDS")

    print("Start:", START)
    print("Goal:", GOAL)

    print("Path found:", result["path"] is not None)

    print("Path cost:", result["path_cost"])

    if result["path"] is not None:
        print("Path length (moves):", len(result["path"]) - 1)
    else:
        print("Path length (moves): None")

    print("Depth limit:", result["depth_limit"])

    print("Iterations:", result["iterations"])

    print("Nodes generated:", result["nodes_generated"])

    print("Nodes expanded:", result["nodes_expanded"])

    print("Maximum frontier size:", result["max_frontier_size"])

    print("Running time (seconds):", result["running_time"])

    print("Expansion order (first 20):")
    print(result["expansion_order"][:20])


if __name__ == "__main__":
    main()