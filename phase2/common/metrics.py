"""Shared result structure for Phase 2 algorithms."""


def make_result(
    algorithm,
    path,
    path_cost,
    running_time,
    nodes_generated=None,
    nodes_expanded=None,
    max_frontier_size=None,
    expansion_order=None,
    iterations=None,
    evaluations=None,
    population_size=None,
    seed=None,
    details=None
):
    """Build a consistent result dictionary for every algorithm."""

    success = path is not None

    if success:
        moves = len(path) - 1
    else:
        moves = None
        path_cost = None

    if expansion_order is None:
        expansion_order = []

    if details is None:
        details = {}

    return {
        "algorithm": algorithm,
        "success": success,
        "path": path,
        "path_cost": path_cost,
        "moves": moves,
        "nodes_generated": nodes_generated,
        "nodes_expanded": nodes_expanded,
        "max_frontier_size": max_frontier_size,
        "running_time": running_time,
        "expansion_order": expansion_order,
        "iterations": iterations,
        "evaluations": evaluations,
        "population_size": population_size,
        "seed": seed,
        "details": details
    }
