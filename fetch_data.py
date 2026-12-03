
import requests
import pandas as pd
from pathlib import Path

# OpenF1 API base URL
BASE_URL = "https://api.openf1.org/v1"

# Create a folder to store downloaded data
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def fetch_data(endpoint, params):
    """Retrieve data from OpenF1 and return a DataFrame."""

    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        params=params,
        timeout=60
    )

    # Check whether the API request was successful
    response.raise_for_status()

    # Convert the JSON response into a DataFrame
    return pd.DataFrame(response.json())


def get_session():
    """Retrieve the 2024 Bahrain Grand Prix race session."""

    params = {
        "year": 2024,
        "country_name": "Bahrain",
        "session_name": "Race"
    }

    sessions = fetch_data("sessions", params)

    sessions.to_csv(DATA_DIR / "session.csv", index=False)

    session_key = int(sessions.iloc[0]["session_key"])

    return session_key


def get_drivers(session_key):
    """Retrieve all drivers participating in the race."""

    params = {
        "session_key": session_key
    }

    drivers = fetch_data("drivers", params)

    # Sort drivers by their car number
    drivers = drivers.sort_values("driver_number")

    drivers.to_csv(DATA_DIR / "drivers.csv", index=False)

    return drivers

def get_laps(session_key, driver_number):
    """Retrieve lap information for a selected driver."""

    params = {
        "session_key": session_key,
        "driver_number": driver_number
    }

    laps = fetch_data("laps", params)

    laps = laps.sort_values("lap_number")

    laps.to_csv(
        DATA_DIR / f"laps_{driver_number}.csv",
        index=False
    )

    return laps


def get_telemetry(session_key, driver_number, lap_number):
    """Retrieve car telemetry for a selected driver and lap."""

    # Retrieve the driver's lap information
    laps = get_laps(session_key, driver_number)

    # Find the selected lap
    lap = laps[laps["lap_number"] == lap_number]

    if lap.empty:
        raise ValueError("Selected lap does not exist.")

    # Determine when the lap started and ended
    start_time = pd.to_datetime(lap.iloc[0]["date_start"])
    duration = lap.iloc[0]["lap_duration"]

    if pd.isna(start_time) or pd.isna(duration):
        raise ValueError("Selected lap has incomplete timing data.")

    end_time = start_time + pd.Timedelta(seconds=duration)

    # Request telemetry within the lap's time range
    params = {
        "session_key": session_key,
        "driver_number": driver_number,
        "date>": start_time.isoformat(),
        "date<": end_time.isoformat()
    }

    telemetry = fetch_data("car_data", params)

    # Sort telemetry chronologically
    telemetry = telemetry.sort_values("date")

    # Save telemetry to a CSV file
    telemetry.to_csv(
        DATA_DIR / f"telemetry_{driver_number}_lap_{lap_number}.csv",
        index=False
    )

    return telemetry



if __name__ == "__main__":

    session_key = get_session()

    print("2024 Bahrain Grand Prix")
    print("Session key:", session_key)

    drivers = get_drivers(session_key)

    print("\nAvailable drivers:")

    print(drivers[
        ["driver_number", "full_name", "team_name"]
    ].to_string(index=False))

    # Test with Verstappen and Leclerc on lap 20
    for driver_number in [1, 16]:

        telemetry = get_telemetry(
            session_key,
            driver_number,
            20
        )

        print(f"\nDriver: {driver_number}")
        print("Telemetry measurements:", len(telemetry))

        print(telemetry[
            ["date", "speed", "brake", "throttle"]
        ].head(10).to_string(index=False))
