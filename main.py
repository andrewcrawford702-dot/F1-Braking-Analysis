
import pandas as pd

from fetch_data import (
    get_session,
    get_drivers,
    get_telemetry,
    DATA_DIR
)

from analysis import (
    process_telemetry,
    select_corner,
    calculate_braking,
    CORNERS,
    TURN_MAP
)

from make_plots import plot_comparison


def main():

    print("=" * 60)
    print("FORMULA 1 DRIVER BRAKING PERFORMANCE ANALYSIS")
    print("2024 Bahrain Grand Prix")
    print("=" * 60)

    # Retrieve race session and driver information
    session_key = get_session()
    drivers = get_drivers(session_key)

    # Display available drivers
    print("\nAvailable Drivers:\n")

    print(drivers[
        ["driver_number", "full_name", "team_name"]
    ].to_string(index=False))

    # Create a dictionary of driver numbers and names
    driver_names = dict(zip(
        drivers["driver_number"],
        drivers["full_name"]
    ))

    # Allow the user to select multiple drivers
    while True:

        try:
            selected_drivers = [
                int(number.strip())
                for number in input(
                    "\nEnter driver numbers separated by commas: "
                ).split(",")
            ]

            if len(set(selected_drivers)) < 2:
                print("Please select at least two different drivers.")
                continue

            if not all(
                number in driver_names
                for number in selected_drivers
            ):
                print("One or more driver numbers are invalid.")
                continue

            # Remove duplicate selections
            selected_drivers = list(
                dict.fromkeys(selected_drivers)
            )

            break

        except ValueError:
            print("Please enter valid driver numbers.")

    # Allow the user to select a race lap
    while True:

        try:
            lap = int(input("\nSelect lap (2-57): "))

            if 2 <= lap <= 57:
                break

            print("Please enter a lap between 2 and 57.")

        except ValueError:
            print("Please enter a valid integer.")

    # Display available braking zones
    print("\nAvailable Braking Zones:\n")

    for start, end, name in CORNERS.values():
        print(name)

    # Allow the user to select any turn
    while True:

        try:
            turn = int(input("\nSelect turn (1-15): "))

            if turn in TURN_MAP:
                break

            print("Please enter a turn between 1 and 15.")

        except ValueError:
            print("Please enter a valid integer.")

    # Dictionaries to store telemetry and calculated results
    driver_data = {}
    results = {}

    # Process each selected driver
    for number in selected_drivers:

        name = driver_names[number]

        print(f"\nProcessing {name}...")

        # Determine whether telemetry was previously downloaded
        filename = DATA_DIR / (
            f"telemetry_{number}_lap_{lap}.csv"
        )

        try:

            # Use local data when available
            if filename.exists():

                print("Loading saved telemetry.")
                telemetry = pd.read_csv(filename)

            else:

                print("Downloading telemetry from OpenF1.")

                telemetry = get_telemetry(
                    session_key,
                    number,
                    lap
                )

            # Process telemetry and isolate braking zone
            processed = process_telemetry(telemetry)

            corner_data = select_corner(processed, turn)

            # Calculate braking metrics
            braking_results = calculate_braking(corner_data)

            driver_data[name] = corner_data
            results[name] = braking_results

        except Exception as error:

            print(f"Unable to analyze {name}: {error}")

    # Ensure enough valid drivers remain for comparison
    if len(results) < 2:

        print("\nInsufficient valid driver data for comparison.")
        return

    # Determine associated braking zone
    zone = TURN_MAP[turn]
    zone_name = CORNERS[zone][2]

    # Create comparison table
    comparison = pd.DataFrame(results)

    comparison.index = [
        "Braking duration (s)",
        "Braking distance (m)",
        "Initial braking speed (km/h)",
        "Final braking speed (km/h)",
        "Average deceleration (m/s^2)",
        "Average deceleration (g)",
        "Minimum speed (km/h)",
        "Braking start location (m)",
        "Braking end location (m)"
    ]

    # Display final results
    print("\n" + "=" * 60)
    print("BRAKING PERFORMANCE RESULTS")
    print(f"Lap: {lap}")
    print(f"Selected Turn: {turn}")
    print(f"Braking Zone: {zone_name}")
    print("=" * 60)

    print(comparison.round(3).to_string())

    # Save calculated results to a CSV file
    results_file = DATA_DIR / (
        f"results_lap_{lap}_zone_{zone}.csv"
    )

    comparison.to_csv(results_file)

    print(f"\nResults saved to: {results_file}")

    # Generate and save comparison plots
    plot_comparison(
        driver_data,
        results,
        turn,
        lap
    )


if __name__ == "__main__":
    main()
