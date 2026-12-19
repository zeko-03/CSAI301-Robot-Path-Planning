"""Main entry point for the Phase 2 experiments."""

from phase2.experiments.run_stochastic import run_stochastic_experiments
from phase2.experiments.run_comparison import run_comparison
from phase2.experiments.run_minimax import run_minimax_experiment

from phase2.visualization.draw_grid import draw_all_paths
from phase2.visualization.draw_minimax import draw_minimax_principal_variation
from phase2.visualization.plot_results import plot_all_results


def main():

    print("\n===================================")
    print("       ROBOT PATH PLANNING")
    print("===================================")

    print("\n[1/6] Running stochastic experiments...")
    run_stochastic_experiments()

    print("\n[2/6] Running algorithm comparison...")
    run_comparison()

    print("\n[3/6] Running Minimax experiment...")
    run_minimax_experiment()

    print("\n[4/6] Drawing successful algorithm paths...")
    draw_all_paths()

    print("\n[5/6] Drawing Minimax principal variation...")
    draw_minimax_principal_variation()

    print("\n[6/6] Generating comparison plots...")
    plot_all_results()

    print("\n===================================")
    print(" ALL EXPERIMENTS COMPLETED")
    print("===================================")


if __name__ == "__main__":
    main()
