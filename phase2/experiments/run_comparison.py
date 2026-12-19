import csv
import json
import sys
from pathlib import Path
from statistics import mean

from phase2.common.grid import create_grid, START, GOAL
from phase2.common.heuristics import (
    manhattan_distance,
    euclidean_distance
)

from phase2.algorithms.informed.greedy_best_first import (
    greedy_best_first_search
)

from phase2.algorithms.informed.astar import a_star_search


# Load the original Phase 1 algorithms without modifying them.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
PHASE1_DIR = PROJECT_ROOT / "phase1_archive"

sys.path.insert(0, str(PHASE1_DIR))

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.ids import ids


OUTPUT_DIR = PROJECT_ROOT / "phase2" / "results"

MAP_SEED = 42

STOCHASTIC_RUNS_FILE = OUTPUT_DIR / "stochastic_runs.csv"

SUMMARY_FILE = OUTPUT_DIR / "comparison_summary.csv"
PATHS_FILE = OUTPUT_DIR / "comparison_paths.json"


def validate_path(grid, result):

    path = result["path"]

    if path is None:
        assert result["path_cost"] is None
        return

    assert path[0] == START
    assert path[-1] == GOAL

    for row, col in path:

        assert 0 <= row < len(grid)
        assert 0 <= col < len(grid[0])
        assert grid[row][col] != -1

    for i in range(len(path) - 1):

        r1, c1 = path[i]
        r2, c2 = path[i + 1]

        assert abs(r1 - r2) + abs(c1 - c2) == 1

    actual_cost = sum(
        grid[row][col] for row, col in path[1:]
    )

    assert actual_cost == result["path_cost"]


def average_metric(results, key):

    values = [
        result[key]
        for result in results
        if result.get(key) is not None
    ]

    if not values:
        return None

    return round(mean(values), 6)


def make_row(
    algorithm,
    variant,
    runs,
    success_rate,
    costs,
    moves,
    metrics,
    source_runs
):

    return {
        "Algorithm": algorithm,
        "Variant": variant,
        "Source Runs": source_runs,
        "Success Rate (%)": round(success_rate, 2),
        "Best Cost": min(costs) if costs else None,
        "Average Cost": round(mean(costs), 2) if costs else None,
        "Worst Cost": max(costs) if costs else None,
        "Average Moves": round(mean(moves), 2) if moves else None,
        "Average Nodes Generated": metrics.get("nodes_generated"),
        "Average Nodes Expanded": metrics.get("nodes_expanded"),
        "Average Max Frontier": metrics.get("max_frontier_size"),
        "Average Evaluations": metrics.get("evaluations"),
        "Average Iterations": metrics.get("iterations"),
        "Average Population Size": metrics.get("population_size"),
        "Average Runtime (s)": metrics.get("running_time")
    }


def add_single_result(
    rows,
    paths,
    grid,
    algorithm_name,
    variant,
    result
):

    validate_path(grid, result)

    path = result["path"]
    success = path is not None

    costs = [result["path_cost"]] if success else []
    moves = [len(path) - 1] if success else []

    metrics = {
        "nodes_generated": result.get("nodes_generated"),
        "nodes_expanded": result.get("nodes_expanded"),
        "max_frontier_size": result.get("max_frontier_size"),
        "evaluations": result.get("evaluations"),
        "iterations": result.get("iterations"),
        "population_size": result.get("population_size"),
        "running_time": result.get("running_time")
    }

    row = make_row(
        algorithm=algorithm_name,
        variant=variant,
        runs=[result],
        success_rate=100 if success else 0,
        costs=costs,
        moves=moves,
        metrics=metrics,
        source_runs=1
    )

    rows.append(row)

    paths.append({
        "algorithm": algorithm_name,
        "variant": variant,
        "success": success,
        "path_cost": result["path_cost"],
        "path": path
    })


def add_stochastic_results(rows, paths):

    if not STOCHASTIC_RUNS_FILE.exists():
        raise FileNotFoundError(
            "stochastic_runs.csv was not found. "
            "Run phase2.experiments.run_stochastic first."
        )

    grouped = {}

    with open(
        STOCHASTIC_RUNS_FILE,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        for record in reader:

            name = record["Algorithm"]

            grouped.setdefault(name, []).append(record)

    for name, records in grouped.items():

        successful = [
            record for record in records
            if record["Success"].lower() == "true"
        ]

        costs = [
            float(record["Path Cost"])
            for record in successful
            if record["Path Cost"]
        ]

        moves = [
            float(record["Moves"])
            for record in successful
            if record["Moves"]
        ]

        def average_csv_metric(key):

            values = [
                float(record[key])
                for record in records
                if record[key] not in ("", None, "N/A")
            ]

            if not values:
                return None

            return round(mean(values), 6)

        total_runs = len(records)
        success_rate = len(successful) / total_runs * 100

        metrics = {
            "nodes_generated": average_csv_metric("Nodes Generated"),
            "nodes_expanded": average_csv_metric("Nodes Expanded"),
            "max_frontier_size": average_csv_metric("Max Frontier"),
            "evaluations": average_csv_metric("Evaluations"),
            "iterations": average_csv_metric("Iterations"),
            "population_size": average_csv_metric("Population Size"),
            "running_time": average_csv_metric("Runtime")
        }

        row = make_row(
            algorithm=name,
            variant="10 stochastic runs",
            runs=records,
            success_rate=success_rate,
            costs=costs,
            moves=moves,
            metrics=metrics,
            source_runs=total_runs
        )

        rows.append(row)

        best_path = None
        best_cost = None

        if successful:

            best_record = min(
                successful,
                key=lambda record: float(record["Path Cost"])
            )

            best_path = json.loads(
                best_record["Solution Path"]
            )

            best_cost = float(best_record["Path Cost"])

        paths.append({
            "algorithm": name,
            "variant": "Best successful run",
            "success": best_path is not None,
            "path_cost": best_cost,
            "path": best_path
        })


def run_comparison():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    grid = create_grid(seed=MAP_SEED)

    original_grid = tuple(
        tuple(row) for row in grid
    )

    rows = []
    paths = []

    print("=" * 75)
    print("ROBOT PATH PLANNING - FINAL COMPARISON")
    print("=" * 75)

    print("Grid:", len(grid), "x", len(grid[0]))
    print("Start:", START)
    print("Goal:", GOAL)
    print("Map Seed:", MAP_SEED)

    # Phase 1 algorithms.
    phase1_algorithms = [
        ("BFS", bfs),
        ("DFS", dfs),
        ("UCS", ucs),
        ("IDS", ids)
    ]

    for name, algorithm in phase1_algorithms:

        print("\nRunning:", name)

        result = algorithm(grid, START, GOAL)

        add_single_result(
            rows, paths, grid,
            name, "default", result
        )

    # Informed Search algorithms.
    heuristics = [
        manhattan_distance,
        euclidean_distance
    ]

    for heuristic in heuristics:

        print("\nRunning Greedy:", heuristic.__name__)

        result = greedy_best_first_search(
            grid, START, GOAL, heuristic
        )

        add_single_result(
            rows, paths, grid,
            "Greedy Best-First Search",
            heuristic.__name__,
            result
        )

        print("Running A*:", heuristic.__name__)

        result = a_star_search(
            grid, START, GOAL, heuristic
        )

        add_single_result(
            rows, paths, grid,
            "A* Search",
            heuristic.__name__,
            result
        )

    # Local Search algorithms use their repeated experiment results.
    print("\nLoading stochastic experiment results...")

    add_stochastic_results(rows, paths)

    # Check that no algorithm changed the shared map.
    assert tuple(tuple(row) for row in grid) == original_grid

    # Save comparison table.
    columns = list(rows[0].keys())

    with open(
        SUMMARY_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=columns
        )

        writer.writeheader()

        for row in rows:

            writer.writerow({
                key: value if value is not None else "N/A"
                for key, value in row.items()
            })

    # Save paths for later visualization.
    with open(
        PATHS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            paths,
            file,
            indent=4
        )

    print("\n" + "=" * 110)
    print("FINAL COMPARISON TABLE")
    print("=" * 110)

    print(
        f"{'Algorithm':<30}"
        f"{'Variant':<22}"
        f"{'Success %':<12}"
        f"{'Best':<10}"
        f"{'Average':<12}"
        f"{'Worst':<10}"
    )

    print("-" * 110)

    for row in rows:

        print(
            f"{row['Algorithm']:<30}"
            f"{row['Variant']:<22}"
            f"{str(row['Success Rate (%)']):<12}"
            f"{str(row['Best Cost']):<10}"
            f"{str(row['Average Cost']):<12}"
            f"{str(row['Worst Cost']):<10}"
        )

    print("=" * 110)

    print("\nComparison saved:", SUMMARY_FILE)
    print("Paths saved:", PATHS_FILE)

    print("\nTotal experiment configurations:", len(rows))
    print("All successful paths validated.")
    print("Shared map remained unchanged.")


if __name__ == "__main__":
    run_comparison()
