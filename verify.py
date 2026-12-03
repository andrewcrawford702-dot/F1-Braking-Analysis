
import pandas as pd
import numpy as np

from analysis import (
    process_telemetry,
    select_corner,
    calculate_braking
)


# Test 1: Constant velocity numerical integration
test1 = pd.DataFrame({
    "date": pd.date_range(
        "2024-01-01", periods=3, freq="1s"
    ),
    "speed": [360, 360, 360],
    "brake": [0, 0, 0]
})

processed = process_telemetry(test1)

expected = 200
actual = processed["distance"].iloc[-1]

print("\nTEST 1: Constant Velocity Integration")
print("Expected distance:", expected, "m")
print("Calculated distance:", actual, "m")
print("Passed:", np.isclose(expected, actual))


# Test 2: Constant deceleration during braking
test2 = pd.DataFrame({
    "date": pd.date_range(
        "2024-01-01", periods=4, freq="1s"
    ),
    "speed": [360, 360, 270, 180],
    "brake": [0, 100, 100, 0]
})

processed = process_telemetry(test2)
results = calculate_braking(processed)

expected_results = {
    "braking_duration": 2,
    "braking_distance": 150,
    "initial_speed": 360,
    "final_speed": 180,
    "average_deceleration": 25
}

print("\nTEST 2: Braking Calculations")

for metric, expected in expected_results.items():

    actual = results[metric]

    print(f"\n{metric}")
    print("Expected:", expected)
    print("Calculated:", actual)
    print("Passed:", np.isclose(expected, actual))


# Test 3: No brake application
results = calculate_braking(
    process_telemetry(test1)
)

print("\nTEST 3: No Braking")
print("Expected duration: 0 s")
print("Calculated duration:",
      results["braking_duration"], "s")
print("Passed:", results["braking_duration"] == 0)


# Test 4: Connected corner mapping
telemetry = pd.read_csv(
    "data/telemetry_1_lap_20.csv"
)

processed = process_telemetry(telemetry)

turn1 = select_corner(processed, 1)
turn3 = select_corner(processed, 3)

print("\nTEST 4: Connected Corner Mapping")
print("Expected: Identical telemetry")
print("Passed:", turn1.equals(turn3))


# Test 5: Calculated circuit length
expected = 5412
actual = processed["distance"].iloc[-1]

percent_error = abs(actual - expected) / expected * 100

print("\nTEST 5: Circuit Length")
print("Official length:", expected, "m")
print("Calculated length:", round(actual, 2), "m")
print("Percent difference:", round(percent_error, 2), "%")
print("Within 2%:", percent_error <= 2)
