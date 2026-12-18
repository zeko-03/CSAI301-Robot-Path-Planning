from grid import create_grid

from experiments import (
    run_experiments,
    print_results,
    save_results
)

from visualization.draw_grid import draw_grid


def main():

    grid = create_grid()

    results = run_experiments(grid)

    print_results(results)

    save_results(results)

    for name, result in results.items():

        file_name = name.lower() + "_result.png"

        draw_grid(
            grid,
            result,
            name + " - Robot Path Planning",
            file_name
        )


if __name__ == "__main__":
    """Run all four search algorithms and save their results and visualizations."""
    
    main()