
import pandas as pd
import numpy as np


# Approximate braking zone boundaries in meters
# Determined using lap 20 telemetry and the Bahrain circuit map
CORNERS = {
    1: (400, 850, "Turns 1-3"),
    4: (1200, 1600, "Turn 4"),
    6: (1650, 1950, "Turns 5-7"),
    8: (2000, 2350, "Turn 8"),
    10: (2400, 2850, "Turns 9-10"),
    11: (3100, 3550, "Turns 11-12"),
    13: (3800, 4200, "Turn 13"),
    14: (4550, 5050, "Turns 14-15")
}


# Map individual turns to their associated braking zones
TURN_MAP = {
    1: 1,
    2: 1,
    3: 1,
    4: 4,
    5: 6,
    6: 6,
    7: 6,
    8: 8,
    9: 10,
    10: 10,
    11: 11,
    12: 11,
    13: 13,
    14: 14,
    15: 14
}


def process_telemetry(telemetry):
    """Process raw telemetry and calculate distance traveled."""

    # Copy the original data
    data = telemetry.copy()

    # Convert timestamps into datetime objects
    data["date"] = pd.to_datetime(
        data["date"], format="mixed", utc=True
    )

    # Sort measurements chronologically
    data = data.sort_values("date").reset_index(drop=True)

    # Calculate elapsed time in seconds
    data["time"] = (
        data["date"] - data["date"].iloc[0]
    ).dt.total_seconds()

    # Convert speed from km/h to m/s
    data["velocity"] = data["speed"] / 3.6

    # Calculate time between measurements
    data["dt"] = data["time"].diff().fillna(0)

    # Calculate average velocity between measurements
    data["v_avg"] = (
        data["velocity"] + data["velocity"].shift(1)
    ) / 2

    # Calculate incremental distance using trapezoidal integration
    data["ds"] = (data["v_avg"] * data["dt"]).fillna(0)

    # Calculate cumulative distance traveled
    data["distance"] = data["ds"].cumsum()

    # Convert brake telemetry into binary values
    data["braking"] = (data["brake"] > 0).astype(int)

    return data


def select_corner(data, turn_number):
    """Extract telemetry for any selected turn from 1 to 15."""

    # Check whether the selected turn is valid
    if turn_number not in TURN_MAP:
        raise ValueError("Please select a turn between 1 and 15.")

    # Determine the associated braking zone
    zone = TURN_MAP[turn_number]

    # Retrieve the boundaries and name of the braking zone
    start, end, name = CORNERS[zone]

    # Extract measurements within the distance boundaries
    corner_data = data[
        (data["distance"] >= start) &
        (data["distance"] <= end)
    ].copy()

    return corner_data.reset_index(drop=True)


def calculate_braking(data):
    """Calculate braking performance within a braking zone."""

    # Check that enough telemetry measurements exist
    if len(data) < 2:
        raise ValueError("Insufficient corner telemetry.")

    # Check that the entire braking event is inside the window
    if data["braking"].iloc[0] or data["braking"].iloc[-1]:
        raise ValueError(
            "Braking event crosses the window boundary."
        )

    # Assume the brake state remains constant until the next sample
    braking = data["braking"].shift(1, fill_value=0) == 1

    # Handle corners where no braking occurs
    if not braking.any():
        return {
            "braking_duration": 0,
            "braking_distance": 0,
            "initial_speed": np.nan,
            "final_speed": np.nan,
            "average_deceleration": np.nan,
            "deceleration_g": np.nan,
            "minimum_speed": data["speed"].min(),
            "braking_start": np.nan,
            "braking_end": np.nan
        }

    # Calculate total time and distance spent braking
    duration = data.loc[braking, "dt"].sum()
    distance = data.loc[braking, "ds"].sum()

    # Identify the beginning of each braking event
    starts = data.index[
        (data["braking"] == 1) &
        (data["braking"].shift(1, fill_value=0) == 0)
    ]

    # Identify the end of each braking event
    ends = data.index[
        (data["braking"] == 0) &
        (data["braking"].shift(1, fill_value=0) == 1)
    ]

    # Find first brake application and final brake release
    start = starts[0]
    end = ends[-1]

    # Initial and final braking speeds in km/h
    initial_speed = data.loc[start, "speed"]
    final_speed = data.loc[end, "speed"]

    # Calculate total velocity reduction during braking
    velocity_change = 0

    for event_start, event_end in zip(starts, ends):
        velocity_change += (
            data.loc[event_start, "velocity"] -
            data.loc[event_end, "velocity"]
        )

    # Calculate average deceleration in m/s^2
    deceleration = velocity_change / duration

    # Return all calculated braking metrics
    return {
        "braking_duration": duration,
        "braking_distance": distance,
        "initial_speed": initial_speed,
        "final_speed": final_speed,
        "average_deceleration": deceleration,
        "deceleration_g": deceleration / 9.81,
        "minimum_speed": data["speed"].min(),
        "braking_start": data.loc[start, "distance"],
        "braking_end": data.loc[end, "distance"]
    }


# Test the analysis functions
if __name__ == "__main__":

    # Load previously downloaded telemetry
    verstappen = pd.read_csv(
        "data/telemetry_1_lap_20.csv"
    )

    leclerc = pd.read_csv(
        "data/telemetry_16_lap_20.csv"
    )

    # Process telemetry for both drivers
    verstappen = process_telemetry(verstappen)
    leclerc = process_telemetry(leclerc)

    # Display the calculated lap distances
    print("\nCalculated lap distances:")

    print(
        "Verstappen:",
        round(verstappen["distance"].iloc[-1], 2),
        "m"
    )

    print(
        "Leclerc:",
        round(leclerc["distance"].iloc[-1], 2),
        "m"
    )

    # Display available braking zones
    print("\nAvailable braking zones:")

    for number, (start, end, name) in CORNERS.items():
        print(f"{name}: {start}-{end} m")

    # Allow the user to select any turn from 1 to 15
    while True:

        try:
            selected_turn = int(
                input("\nSelect turn (1-15): ")
            )

            if selected_turn in TURN_MAP:
                break

            print("Please enter a number between 1 and 15.")

        except ValueError:
            print("Please enter a valid integer.")

    # Determine the associated braking zone
    zone = TURN_MAP[selected_turn]

    # Extract telemetry for the selected turn
    ver_corner = select_corner(verstappen, selected_turn)
    lec_corner = select_corner(leclerc, selected_turn)

    # Calculate braking performance for both drivers
    ver_results = calculate_braking(ver_corner)
    lec_results = calculate_braking(lec_corner)

    # Combine results into a comparison table
    results = pd.DataFrame({
        "Verstappen": ver_results,
        "Leclerc": lec_results
    })

    # Add descriptive labels and units
    results.index = [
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

    # Display the comparison
    print("\n2024 Bahrain Grand Prix - Lap 20")
    print(f"Selected turn: {selected_turn}")
    print(f"Associated braking zone: {CORNERS[zone][2]}")
    print()

    print(results.round(3).to_string())
