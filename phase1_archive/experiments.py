import csv
import os

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.ids import ids


def run_experiments(grid):
    """Run all search algorithms on the same grid for a fair comparison."""
    algorithms = [
        ("BFS", bfs),
        ("DFS", dfs),
        ("UCS", ucs),
        ("IDS", ids)
    ]

    results = {}

    for name, algorithm in algorithms:

        print("\nRunning:", name)

        result = algorithm(grid)

        results[name] = result

    return results


def print_results(results):

    print("\n" + "=" * 85)
    print("ROBOT PATH PLANNING - RESULTS")
    print("=" * 85)

    print(
        f"{'Algorithm':<12}"
        f"{'Cost':<10}"
        f"{'Moves':<10}"
        f"{'Generated':<14}"
        f"{'Expanded':<14}"
        f"{'Frontier':<12}"
        f"{'Time':<12}"
    )

    print("-" * 85)

    for name, result in results.items():

        path = result["path"]

        if path:
            moves = len(path) - 1
        else:
            moves = "N/A"

        print(
            f"{name:<12}"
            f"{str(result['path_cost']):<10}"
            f"{str(moves):<10}"
            f"{result['nodes_generated']:<14}"
            f"{result['nodes_expanded']:<14}"
            f"{result['max_frontier_size']:<12}"
            f"{result['running_time']:.6f}"
        )

    print("=" * 85)


def save_results(results):
    """Save search metrics and complete solution paths to a CSV file."""
    
    os.makedirs("results", exist_ok=True)

    file_name = "results/comparison.csv"

    columns = [
        "Algorithm",
        "Path Found",
        "Solution Path",
        "Path Cost",
        "Path Length",
        "Nodes Generated",
        "Nodes Expanded",
        "Maximum Frontier Size",
        "Running Time",
        "Depth Limit",
        "Iterations"
    ]

    with open(
        file_name,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=columns
        )

        writer.writeheader()

        for name, result in results.items():

            path = result["path"]

            if path:
                path_text = " -> ".join(
                    str(state) for state in path
                )

                path_length = len(path) - 1

            else:
                path_text = ""
                path_length = ""

            writer.writerow({
                "Algorithm": name,
                "Path Found": path is not None,
                "Solution Path": path_text,
                "Path Cost": result["path_cost"],
                "Path Length": path_length,
                "Nodes Generated": result["nodes_generated"],
                "Nodes Expanded": result["nodes_expanded"],
                "Maximum Frontier Size": result["max_frontier_size"],
                "Running Time": result["running_time"],
                "Depth Limit": result.get("depth_limit", ""),
                "Iterations": result.get("iterations", "")
            })

    print("\nResults saved to:", file_name)