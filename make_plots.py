
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from analysis import (
    process_telemetry,
    select_corner,
    calculate_braking,
    CORNERS,
    TURN_MAP
)


# Create a folder for generated figures
FIGURE_DIR = Path("figures")
FIGURE_DIR.mkdir(exist_ok=True)


def plot_comparison(driver_data, results, turn, lap):
    """Generate braking performance comparison figures."""

    # Determine the associated braking zone
    zone = TURN_MAP[turn]
    zone_name = CORNERS[zone][2]

    # Create four subplots
    fig, ax = plt.subplots(
        2, 2,
        figsize=(13, 9),
        facecolor="white"
    )

    # Figure 1: Speed versus distance
    for name, data in driver_data.items():

        ax[0, 0].plot(
            data["distance"],
            data["speed"],
            label=name,
            linewidth=2
        )

    ax[0, 0].set_title("Speed Profile")
    ax[0, 0].set_xlabel("Distance Along Lap (m)")
    ax[0, 0].set_ylabel("Speed (km/h)")
    ax[0, 0].legend()
    ax[0, 0].grid(alpha=0.3)

    # Figure 2: Brake application versus distance
    for name, data in driver_data.items():

        ax[0, 1].step(
            data["distance"],
            data["braking"],
            where="post",
            label=name,
            linewidth=2
        )

    ax[0, 1].set_title("Brake Application")
    ax[0, 1].set_xlabel("Distance Along Lap (m)")
    ax[0, 1].set_ylabel("Brake State")
    ax[0, 1].set_yticks([0, 1])
    ax[0, 1].set_yticklabels(["Off", "On"])
    ax[0, 1].set_ylim(-0.1, 1.2)
    ax[0, 1].legend()
    ax[0, 1].grid(alpha=0.3)

    # Extract driver names and calculated results
    names = list(results.keys())

    durations = [
        results[name]["braking_duration"]
        for name in names
    ]

    decelerations = [
        results[name]["average_deceleration"]
        for name in names
    ]

    # Figure 3: Braking duration comparison
    bars = ax[1, 0].bar(names, durations)

    ax[1, 0].set_title("Braking Duration")
    ax[1, 0].set_ylabel("Braking Duration (s)")
    ax[1, 0].bar_label(bars, fmt="%.2f", padding=3)
    ax[1, 0].grid(axis="y", alpha=0.3)
    ax[1, 0].margins(y=0.2)

    # Figure 4: Average deceleration comparison
    bars = ax[1, 1].bar(names, decelerations)

    ax[1, 1].set_title("Average Deceleration")
    ax[1, 1].set_ylabel("Deceleration (m/s²)")
    ax[1, 1].bar_label(bars, fmt="%.2f", padding=3)
    ax[1, 1].grid(axis="y", alpha=0.3)
    ax[1, 1].margins(y=0.2)

    # Rotate driver names to improve readability
    for axis in [ax[1, 0], ax[1, 1]]:
        axis.tick_params(axis="x", labelrotation=20)

    # Set white plotting backgrounds
    for axis in ax.flat:
        axis.set_facecolor("white")

    # Add overall figure title
    fig.suptitle(
        f"2024 Bahrain Grand Prix\n"
        f"Lap {lap} | Braking Zone: {zone_name}",
        fontsize=16,
        fontweight="bold"
    )

    fig.tight_layout(rect=[0, 0, 1, 0.93])

    # Save the figure for use in the report
    filename = FIGURE_DIR / (
        f"lap_{lap}_zone_{zone}_comparison.png"
    )

    fig.savefig(
        filename,
        dpi=200,
        bbox_inches="tight",
        facecolor="white"
    )

    print(f"\nFigure saved to: {filename}")

    plt.show()


# Test plotting functions
if __name__ == "__main__":

    lap = 20

    # Load and process the telemetry
    verstappen = process_telemetry(
        pd.read_csv("data/telemetry_1_lap_20.csv")
    )

    leclerc = process_telemetry(
        pd.read_csv("data/telemetry_16_lap_20.csv")
    )

    # Allow the user to select a turn
    while True:

        try:
            turn = int(input("Select turn (1-15): "))

            if turn in TURN_MAP:
                break

            print("Please enter a number from 1 to 15.")

        except ValueError:
            print("Please enter a valid integer.")

    # Store corner telemetry for each driver
    driver_data = {
        "Verstappen": select_corner(verstappen, turn),
        "Leclerc": select_corner(leclerc, turn)
    }

    # Calculate braking performance
    results = {}

    for name, data in driver_data.items():
        results[name] = calculate_braking(data)

    # Generate the comparison plots
    plot_comparison(driver_data, results, turn, lap)
