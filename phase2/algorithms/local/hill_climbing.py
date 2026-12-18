
import random
import time

from phase2.common.grid import get_neighbors, OBSTACLE
from phase2.common.heuristics import manhattan_distance
from phase2.common.metrics import make_result


def hill_climbing(
    grid,
    start,
    goal,
    heuristic=manhattan_distance,
    max_iterations=1000,
    seed=None
):
    """Find a path using the Hill Climbing algorithm."""

    start_time = time.perf_counter()

    rng = random.Random(seed)

    expansion_order = []
    nodes_generated = 0
    nodes_expanded = 0
    evaluations = 0
    iterations = 0

    # Check if the start and goal positions are valid.
    def is_valid_position(position):
        row, col = position

        return (
            0 <= row < len(grid)
            and 0 <= col < len(grid[row])
            and grid[row][col] != OBSTACLE
        )

    if not grid or not grid[0] or not is_valid_position(start) or not is_valid_position(goal):

        return make_result(
            algorithm="Hill Climbing",
            path=None,
            path_cost=None,
            running_time=time.perf_counter() - start_time,
            nodes_generated=0,
            nodes_expanded=0,
            max_frontier_size=None,
            expansion_order=[],
            iterations=0,
            evaluations=0,
            population_size=None,
            seed=seed,
            details={"stop_reason": "invalid_start_or_goal"}
        )

    # Start from the initial position.
    current = start
    path = [start]
    visited = {start}

    current_heuristic = heuristic(current, goal)
    evaluations += 1

    stop_reason = "max_iterations_reached"

    # Check whether the start is already the goal.
    if current == goal:
        stop_reason = "goal_reached"

    else:
        for _ in range(max_iterations):

            iterations += 1

            # Expand the current position.
            expansion_order.append(current)
            nodes_expanded += 1

            neighbors = get_neighbors(grid, current)

            nodes_generated += len(neighbors)

            # Evaluate all valid neighboring positions.
            candidates = []

            for next_state, step_cost in neighbors:

                next_heuristic = heuristic(next_state, goal)
                evaluations += 1

                if next_state not in visited:

                    candidates.append(
                        (next_state, step_cost, next_heuristic)
                    )

            # Stop if there are no unexplored neighbors.
            if not candidates:
                stop_reason = "no_unvisited_neighbors"
                break

            # Find the neighbor with the lowest heuristic value.
            best_heuristic = min(
                candidate[2] for candidate in candidates
            )

            # Stop if no neighbor improves the current heuristic.
            if best_heuristic >= current_heuristic:
                stop_reason = "local_optimum"
                break

            # Keep only the neighbors with the best heuristic.
            best_candidates = [
                candidate
                for candidate in candidates
                if candidate[2] == best_heuristic
            ]

            # Randomly choose between equally good neighbors.
            next_state, step_cost, next_heuristic = rng.choice(
                best_candidates
            )

            current = next_state
            current_heuristic = next_heuristic

            path.append(current)
            visited.add(current)

            # Stop when the goal is reached.
            if current == goal:
                stop_reason = "goal_reached"
                break

    # Return a path only if the goal was reached.
    if current == goal:

        result_path = path

        # Calculate the total cost of entering the path cells.
        path_cost = sum(
            grid[row][col]
            for row, col in path[1:]
        )

    else:

        result_path = None
        path_cost = None

    running_time = time.perf_counter() - start_time

    return make_result(
        algorithm="Hill Climbing",
        path=result_path,
        path_cost=path_cost,
        running_time=running_time,
        nodes_generated=nodes_generated,
        nodes_expanded=nodes_expanded,
        max_frontier_size=None,
        expansion_order=expansion_order,
        iterations=iterations,
        evaluations=evaluations,
        population_size=None,
        seed=seed,
        details={
            "stop_reason": stop_reason,
            "best_partial_path": path if result_path is None else None,
            "best_partial_heuristic": current_heuristic,
            "visited_count": len(visited)
        }
    )
