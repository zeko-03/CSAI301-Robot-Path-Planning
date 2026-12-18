import heapq
from itertools import count
from time import perf_counter

from phase2.common.grid import get_neighbors
from phase2.common.metrics import make_result


def a_star_search(grid, start, goal, heuristic):
    """Run A* Search using path cost plus heuristic as priority."""

    start_time = perf_counter()

    tie_breaker = count()

    frontier = []

    heuristic_values = {
        start: heuristic(start, goal)
    }

    heapq.heappush(
        frontier,
        (
            heuristic_values[start],
            next(tie_breaker),
            0,
            start
        )
    )

    best_cost = {start: 0}
    parent = {start: None}

    expanded_cost = {}
    open_cost = {start: 0}

    nodes_generated = 1
    nodes_expanded = 0
    max_frontier_size = 1

    evaluations = 1

    expansion_order = []

    while frontier:

        current_f, _, current_cost, current = heapq.heappop(frontier)

        # Ignore outdated entries.
        if current_cost != best_cost.get(current):
            continue

        # Ignore a state already expanded with an equal
        # or lower path cost.
        if current_cost >= expanded_cost.get(
            current, float("inf")
        ):
            continue

        open_cost.pop(current, None)

        expanded_cost[current] = current_cost

        nodes_expanded += 1
        expansion_order.append(current)

        # Goal test.
        if current == goal:
            break

        neighbors = get_neighbors(grid, current)

        for neighbor, step_cost in neighbors:

            new_cost = current_cost + step_cost

            if new_cost < best_cost.get(
                neighbor, float("inf")
            ):

                best_cost[neighbor] = new_cost

                parent[neighbor] = current

                # Calculate heuristic once for each state.
                if neighbor not in heuristic_values:

                    heuristic_values[neighbor] = heuristic(
                        neighbor, goal
                    )

                    evaluations += 1

                # A* priority: f(n) = g(n) + h(n)
                estimated_total_cost = (
                    new_cost + heuristic_values[neighbor]
                )

                heapq.heappush(
                    frontier,
                    (
                        estimated_total_cost,
                        next(tie_breaker),
                        new_cost,
                        neighbor
                    )
                )

                open_cost[neighbor] = new_cost

                nodes_generated += 1

        if len(open_cost) > max_frontier_size:
            max_frontier_size = len(open_cost)

    running_time = perf_counter() - start_time

    # Reconstruct the path if the Goal was reached.
    if goal not in parent:

        path = None
        path_cost = None

    else:

        path = []

        current = goal

        while current is not None:

            path.append(current)

            current = parent[current]

        path.reverse()

        path_cost = best_cost[goal]

    return make_result(
        algorithm="A* Search",
        path=path,
        path_cost=path_cost,
        running_time=running_time,
        nodes_generated=nodes_generated,
        nodes_expanded=nodes_expanded,
        max_frontier_size=max_frontier_size,
        expansion_order=expansion_order,
        evaluations=evaluations,
        details={
            "heuristic": heuristic.__name__,
            "priority": "g(n) + h(n)"
        }
    )
