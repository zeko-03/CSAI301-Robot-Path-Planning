import heapq
from itertools import count
from time import perf_counter

from phase2.common.grid import get_neighbors
from phase2.common.metrics import make_result


def greedy_best_first_search(grid, start, goal, heuristic):
    """Run Greedy Best-First Search using heuristic values as priorities."""

    start_time = perf_counter()

    tie_breaker = count()

    frontier = []

    heuristic_values = {
        start: heuristic(start, goal)
    }

    heapq.heappush(
        frontier,
        (heuristic_values[start], next(tie_breaker), 0, start)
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

        current_h, _, current_cost, current = heapq.heappop(frontier)

        # Ignore outdated entries in the priority queue.
        if current_cost != best_cost.get(current):
            continue

        # Ignore a state already expanded with an equal or lower cost.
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

                # Calculate the heuristic once for each state.
                if neighbor not in heuristic_values:

                    heuristic_values[neighbor] = heuristic(
                        neighbor, goal
                    )

                    evaluations += 1

                heapq.heappush(
                    frontier,
                    (
                        heuristic_values[neighbor],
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
        algorithm="Greedy Best-First Search",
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
            "priority": "h(n)"
        }
    )
