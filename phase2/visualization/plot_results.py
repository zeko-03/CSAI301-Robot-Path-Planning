import csv
from pathlib import Path
from statistics import mean

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = PROJECT_ROOT / "phase2" / "results"
FIGURES_DIR = RESULTS_DIR / "visualizations"


SUMMARY_FILE = RESULTS_DIR / "comparison_summary.csv"
STOCHASTIC_FILE = RESULTS_DIR / "stochastic_runs.csv"


def read_csv(file_path):

    if not file_path.exists():
        raise FileNotFoundError(
            f"Required file not found: {file_path}"
        )

    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        return list(csv.DictReader(file))


def get_number(value):

    if value is None or value in ("", "N/A"):
        return None

    return float(value)


def plot_cost_comparison(rows):

    selected = [
        row for row in rows
        if get_number(row["Average Cost"]) is not None
    ]

    labels = [
        row["Algorithm"] + "\n" + row["Variant"]
        for row in selected
    ]

    averages = [
        get_number(row["Average Cost"])
        for row in selected
    ]

    lower_errors = [
        avg - get_number(row["Best Cost"])
        for row, avg in zip(selected, averages)
    ]

    upper_errors = [
        get_number(row["Worst Cost"]) - avg
        for row, avg in zip(selected, averages)
    ]

    fig, ax = plt.subplots(figsize=(12, 8))

    bars = ax.barh(
        labels,
        averages,
        xerr=[lower_errors, upper_errors],
        capsize=4
    )

    ax.bar_label(
        bars,
        fmt="%.1f",
        padding=4
    )

    ax.set_xlabel("Path Cost")
    ax.set_title(
        "Path Cost Comparison - Best, Average, and Worst"
    )

    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)

    plt.tight_layout()

    output = FIGURES_DIR / "path_cost_comparison.png"

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Saved:", output)


def plot_success_rate(rows):

    labels = [
        row["Algorithm"] + "\n" + row["Variant"]
        for row in rows
    ]

    values = [
        get_number(row["Success Rate (%)"])
        for row in rows
    ]

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(labels, values)

    ax.bar_label(
        bars,
        fmt="%.1f%%",
        padding=4
    )

    ax.set_xlabel("Success Rate (%)")
    ax.set_xlim(0, 110)
    ax.set_title("Algorithm Success Rate")

    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)

    plt.tight_layout()

    output = FIGURES_DIR / "success_rate.png"

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Saved:", output)


def plot_runtime(rows):

    selected = []

    for row in rows:

        runtime = get_number(row["Average Runtime (s)"])

        if runtime is not None and runtime > 0:

            selected.append((row, runtime))

    labels = [
        row["Algorithm"] + "\n" + row["Variant"]
        for row, runtime in selected
    ]

    values = [
        runtime for row, runtime in selected
    ]

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(labels, values)

    ax.set_xscale("log")

    ax.set_xlabel("Average Runtime (seconds, logarithmic scale)")
    ax.set_title("Average Runtime Comparison")

    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)

    for bar, value in zip(bars, values):

        ax.text(
            value,
            bar.get_y() + bar.get_height() / 2,
            f" {value:.6f}",
            va="center",
            fontsize=8
        )

    plt.tight_layout()

    output = FIGURES_DIR / "runtime_comparison.png"

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Saved:", output)


def plot_search_effort(rows):

    selected = []

    for row in rows:

        generated = get_number(
            row["Average Nodes Generated"]
        )

        expanded = get_number(
            row["Average Nodes Expanded"]
        )

        if generated is not None or expanded is not None:

            selected.append((row, generated, expanded))

    labels = [
        row["Algorithm"] + "\n" + row["Variant"]
        for row, generated, expanded in selected
    ]

    generated_values = [
        generated if generated is not None else 0
        for row, generated, expanded in selected
    ]

    expanded_values = [
        expanded if expanded is not None else 0
        for row, generated, expanded in selected
    ]

    positions = list(range(len(labels)))
    width = 0.38

    fig, ax = plt.subplots(figsize=(13, 8))

    ax.bar(
        [position - width / 2 for position in positions],
        generated_values,
        width,
        label="Generated"
    )

    ax.bar(
        [position + width / 2 for position in positions],
        expanded_values,
        width,
        label="Expanded"
    )

    ax.set_yscale("log")

    ax.set_xticks(positions)
    ax.set_xticklabels(
        labels,
        rotation=35,
        ha="right"
    )

    ax.set_ylabel("Number of States (logarithmic scale)")
    ax.set_title("Generated and Expanded States")
    ax.legend()

    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    output = FIGURES_DIR / "search_effort.png"

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Saved:", output)


def plot_stochastic_cost_distribution():

    records = read_csv(STOCHASTIC_FILE)

    algorithm_names = [
        "Hill Climbing",
        "Simulated Annealing",
        "Genetic Algorithm"
    ]

    labels = []
    data = []

    for name in algorithm_names:

        costs = [
            float(record["Path Cost"])
            for record in records
            if (
                record["Algorithm"] == name
                and record["Success"].lower() == "true"
                and record["Path Cost"]
            )
        ]

        if costs:

            labels.append(name)
            data.append(costs)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.boxplot(
        data,
        tick_labels=labels,
        showmeans=True
    )

    ax.set_ylabel("Path Cost")
    ax.set_title(
        "Path Cost Distribution - Stochastic Algorithms"
    )

    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    output = FIGURES_DIR / "stochastic_cost_distribution.png"

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Saved:", output)




def plot_evaluations(rows):
    """Compare the average number of evaluations across algorithms."""

    selected = []

    for row in rows:
        evaluations = get_number(row.get("Average Evaluations"))

        if evaluations is not None:
            selected.append((row, evaluations))

    if not selected:
        print("No evaluation data available.")
        return

    labels = [
        f"{row['Algorithm']} - {row['Variant']}"
        for row, value in selected
    ]

    values = [
        value for row, value in selected
    ]

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(labels, values)

    ax.bar_label(bars, fmt="%.0f", padding=4)

    ax.set_xlabel("Average Evaluations")
    ax.set_title("Algorithm Evaluation Count")

    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)

    plt.tight_layout()

    output = FIGURES_DIR / "evaluation_comparison.png"

    plt.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("Saved:", output)


def plot_all_results():

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    rows = read_csv(SUMMARY_FILE)

    print("Generating comparison plots...")

    plot_cost_comparison(rows)
    plot_success_rate(rows)
    plot_runtime(rows)
    plot_search_effort(rows)
    plot_evaluations(rows)
    plot_stochastic_cost_distribution()

    print("\nAll comparison plots generated.")

    return FIGURES_DIR


if __name__ == "__main__":
    plot_all_results()
