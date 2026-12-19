import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

from phase2.common.grid import (
    create_grid,
    NORMAL,
    ROUGH,
    OBSTACLE
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = PROJECT_ROOT / "phase2" / "results"
FIGURES_DIR = RESULTS_DIR / "visualizations"

RESULT_FILE = RESULTS_DIR / "minimax_result.json"


def draw_minimax_principal_variation():
    """Visualize the robot and adversary actions selected by Minimax."""

    if not RESULT_FILE.exists():
        raise FileNotFoundError(
            "minimax_result.json not found. Run run_minimax.py first."
        )

    with RESULT_FILE.open("r", encoding="utf-8") as file:
        record = json.load(file)

    experiment = record["experiment"]
    result = record["result"]
    details = result["details"]

    robot_start = tuple(experiment["robot_start"])
    adversary_start = tuple(experiment["adversary_start"])
    goal = tuple(experiment["goal"])

    actions = details.get("principal_variation", [])

    if not actions:
        raise ValueError("Minimax principal variation is empty.")

    grid = create_grid(seed=experiment["map_seed"])

    image = []

    for row in grid:
        image_row = []

        for cell in row:
            if cell == NORMAL:
                image_row.append(0)
            elif cell == ROUGH:
                image_row.append(1)
            else:
                image_row.append(2)

        image.append(image_row)

    colors = [
        "#F3F3F3",
        "#D6A34A",
        "#444444"
    ]

    cmap = ListedColormap(colors)

    norm = BoundaryNorm(
        [-0.5, 0.5, 1.5, 2.5],
        cmap.N
    )

    robot_positions = [robot_start]
    adversary_positions = [adversary_start]

    fig, ax = plt.subplots(figsize=(12, 10))

    ax.imshow(
        image,
        cmap=cmap,
        norm=norm,
        origin="upper"
    )

    # Collect the positions selected by Minimax.
    for action in actions:
        player = action["player"]
        destination = tuple(action["to"])

        if player == "MAX":
            robot_positions.append(destination)
        elif player == "MIN":
            adversary_positions.append(destination)

    # Draw the robot's route.
    ax.plot(
        [position[1] for position in robot_positions],
        [position[0] for position in robot_positions],
        color="#168B55",
        linewidth=2.5,
        linestyle="-",
        marker="o",
        markersize=5,
        label="Robot (MAX)",
        zorder=4
    )

    # Draw the adversary's route.
    ax.plot(
        [position[1] for position in adversary_positions],
        [position[0] for position in adversary_positions],
        color="#2878B5",
        linewidth=2.5,
        linestyle="--",
        marker="^",
        markersize=6,
        label="Adversary (MIN)",
        zorder=4
    )

    # Draw action arrows and their order.
    for index, action in enumerate(actions, start=1):

        start = tuple(action["from"])
        end = tuple(action["to"])

        if action["player"] == "MAX":
            color = "#168B55"
            label = f"R{index}"
        else:
            color = "#2878B5"
            label = f"A{index}"

        ax.annotate(
            "",
            xy=(end[1], end[0]),
            xytext=(start[1], start[0]),
            arrowprops={
                "arrowstyle": "->",
                "color": color,
                "linewidth": 1.8
            },
            zorder=5
        )

        ax.text(
            end[1] + 0.25,
            end[0] - 0.25,
            label,
            color=color,
            fontsize=8,
            fontweight="bold",
            zorder=7
        )

    # Mark the initial positions and goal.
    ax.scatter(
        robot_start[1],
        robot_start[0],
        color="#168B55",
        marker="s",
        s=130,
        edgecolors="black",
        zorder=8
    )

    ax.scatter(
        adversary_start[1],
        adversary_start[0],
        color="#2878B5",
        marker="D",
        s=120,
        edgecolors="black",
        zorder=8
    )

    ax.scatter(
        goal[1],
        goal[0],
        color="red",
        marker="*",
        s=220,
        edgecolors="black",
        zorder=8
    )

    rows = len(grid)
    cols = len(grid[0])

    ax.set_xticks(range(0, cols, 5))
    ax.set_yticks(range(0, rows, 5))

    ax.set_xticks(
        [i - 0.5 for i in range(cols + 1)],
        minor=True
    )

    ax.set_yticks(
        [i - 0.5 for i in range(rows + 1)],
        minor=True
    )

    ax.grid(
        which="minor",
        color="gray",
        linewidth=0.3
    )

    ax.tick_params(
        which="minor",
        bottom=False,
        left=False
    )

    ax.set_xlabel("Column")
    ax.set_ylabel("Row")

    ax.set_title(
        f"Minimax Principal Variation\n"
        f"Depth: {experiment['max_depth']} | "
        f"Outcome: {details['outcome']} | "
        f"Utility: {details['utility']}"
    )

    legend_items = [
        Patch(facecolor="#F3F3F3", label="Normal"),
        Patch(facecolor="#D6A34A", label="Rough Terrain"),
        Patch(facecolor="#444444", label="Obstacle"),
        Line2D(
            [0], [0],
            color="#168B55",
            marker="o",
            label="Robot (MAX)"
        ),
        Line2D(
            [0], [0],
            color="#2878B5",
            linestyle="--",
            marker="^",
            label="Adversary (MIN)"
        ),
        Line2D(
            [0], [0],
            marker="*",
            color="red",
            linestyle="None",
            markersize=10,
            label="Goal"
        )
    ]

    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.07),
        ncol=3
    )

    ax.text(
        0.5,
        -0.14,
        "R = Robot action | A = Adversary action | "
        "Numbers indicate action order",
        transform=ax.transAxes,
        ha="center",
        fontsize=9
    )

    ax.set_aspect("equal")

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    output = FIGURES_DIR / "minimax_principal_variation.png"

    plt.tight_layout()

    plt.savefig(
        output,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("Minimax visualization saved:", output)

    return output


if __name__ == "__main__":
    draw_minimax_principal_variation()
