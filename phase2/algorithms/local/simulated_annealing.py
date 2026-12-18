
import math
import random
import time

from phase2.common.grid import get_neighbors, OBSTACLE
from phase2.common.heuristics import manhattan_distance
from phase2.common.metrics import make_result


def simulated_annealing(
    grid,
    start,
    goal,
    heuristic=manhattan_distance,
    initial_temperature=100.0,
    cooling_rate=0.995,
    minimum_temperature=0.01,
    max_iterations=10000,
    seed=None
):
    """Find a path using Simulated Annealing."""

    start_time = time.perf_counter()
    rng = random.Random(seed)

    if initial_temperature <= 0:
        raise ValueError("Initial temperature must be positive.")

    if not 0 < cooling_rate <= 1:
        raise ValueError("Cooling rate must be between 0 and 1.")

    if not 0 < minimum_temperature < initial_temperature:
        raise ValueError("Minimum temperature must be positive and lower than initial temperature.")

    if max_iterations < 0:
        raise ValueError("Maximum iterations cannot be negative.")

    # Check whether a position is inside the grid and not blocked.
    def is_valid_position(position):
        row, col = position

        return (
            0 <= row < len(grid)
            and 0 <= col < len(grid[row])
            and grid[row][col] != OBSTACLE
        )

    # Handle invalid grid, start, or goal.
    if (
        not grid
        or not grid[0]
        or not is_valid_position(start)
        or not is_valid_position(goal)
    ):
        return make_result(
            algorithm="Simulated Annealing",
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
    path_cost = 0

    current_heuristic = heuristic(current, goal)
    evaluations = 1

    temperature = initial_temperature

    nodes_generated = 0
    nodes_expanded = 0
    iterations = 0

    expansion_order = []

    accepted_moves = 0
    rejected_moves = 0

    # Store the best partial solution found so far.
    best_partial_path = path[:]
    best_partial_heuristic = current_heuristic
    best_partial_cost = 0

    stop_reason = "max_iterations_reached"

    if current == goal:
        stop_reason = "goal_reached"

    else:
        while (
            iterations < max_iterations
            and temperature > minimum_temperature
        ):

            iterations += 1

            # Examine the neighbors of the current position.
            expansion_order.append(current)
            nodes_expanded += 1

            neighbors = get_neighbors(grid, current)

            nodes_generated += len(neighbors)

            if not neighbors:
                stop_reason = "no_valid_neighbors"
                break

            # Evaluate the neighboring positions.
            candidates = []

            for next_state, step_cost in neighbors:

                next_heuristic = heuristic(next_state, goal)
                evaluations += 1

                # Calculate a score for selecting a proposal.
                # Lower heuristic and lower terrain cost are preferred.
                score_change = (
                    next_heuristic - current_heuristic
                    + step_cost - 1
                )

                candidates.append(
                    (next_state, step_cost, next_heuristic, score_change)
                )

            # Choose a candidate using weighted random selection.
            # Better candidates are more likely, but others can still be selected.
            minimum_score = min(
                candidate[3] for candidate in candidates
            )

            weights = [
                math.exp(-0.25 * (candidate[3] - minimum_score))
                for candidate in candidates
            ]

            total_weight = sum(weights)
            choice = rng.random() * total_weight

            selected = candidates[-1]

            for candidate, weight in zip(candidates, weights):
                choice -= weight

                if choice <= 0:
                    selected = candidate
                    break

            next_state, step_cost, next_heuristic, _ = selected

            # Calculate the heuristic difference.
            difference = next_heuristic - current_heuristic

            # Always accept a better or equal candidate.
            # Sometimes accept a worse candidate depending on temperature.
            if (
                difference <= 0
                or rng.random() < math.exp(-difference / temperature)
            ):

                accepted_moves += 1

                # Remove loops if the new position was already in the path.
                if next_state in path:

                    position_index = path.index(next_state)
                    path = path[:position_index + 1]

                    path_cost = sum(
                        grid[row][col]
                        for row, col in path[1:]
                    )

                else:
                    path.append(next_state)
                    path_cost += step_cost

                current = next_state
                current_heuristic = next_heuristic

                # Update the best partial solution.
                if (
                    current_heuristic < best_partial_heuristic
                    or (
                        current_heuristic == best_partial_heuristic
                        and path_cost < best_partial_cost
                    )
                ):
                    best_partial_path = path[:]
                    best_partial_heuristic = current_heuristic
                    best_partial_cost = path_cost

                # Stop when the goal is reached.
                if current == goal:
                    stop_reason = "goal_reached"
                    break

            else:
                rejected_moves += 1

            # Gradually reduce the temperature.
            temperature = max(
                temperature * cooling_rate,
                minimum_temperature
            )

        if current != goal:

            if temperature <= minimum_temperature:
                stop_reason = "minimum_temperature_reached"

            elif iterations >= max_iterations:
                stop_reason = "max_iterations_reached"

    # Return a path only when the goal has been reached.
    if current == goal:

        result_path = path
        result_cost = sum(
            grid[row][col]
            for row, col in path[1:]
        )

    else:
        result_path = None
        result_cost = None

    running_time = time.perf_counter() - start_time

    return make_result(
        algorithm="Simulated Annealing",
        path=result_path,
        path_cost=result_cost,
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
            "best_partial_path": (
                None if result_path is not None else best_partial_path
            ),
            "best_partial_heuristic": best_partial_heuristic,
            "accepted_moves": accepted_moves,
            "rejected_moves": rejected_moves,
            "final_temperature": temperature
        }
    )
