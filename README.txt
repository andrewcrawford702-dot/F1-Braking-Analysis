
# Formula 1 Driver Braking Performance Analysis

## Project Overview

This project compares the braking performance of Formula 1
drivers using historical telemetry from the 2024 Bahrain
Grand Prix.

The program allows users to select multiple drivers, a race
lap, and a turn for comparison. Vehicle telemetry is processed
using numerical integration to estimate distance traveled
and calculate braking performance metrics.

The objective is to investigate how braking characteristics
differ between drivers and whether these differences remain
consistent across different braking zones.

## Installation

Python 3.13 was used during project development.

The following Python packages are required:

- requests
- pandas
- numpy
- matplotlib

Install the required packages by running:

```bash
python -m pip install -r requirements.txt
```

## Running the Program

Open a terminal in the project directory and run:

```bash
python main.py
```

The program will prompt the user to enter:

1. Two or more driver numbers separated by commas.
2. A race lap between 2 and 57.
3. A turn number between 1 and 15.

### Example Inputs

- Drivers: 1,4,16,55
- Lap: 20
- Turn: 1

These inputs compare Max Verstappen, Lando Norris,
Charles Leclerc, and Carlos Sainz through the braking
zone associated with Turns 1-3.

## Program Outputs

The program calculates the following braking metrics:

- Braking duration (s)
- Braking distance (m)
- Initial braking speed (km/h)
- Final braking speed (km/h)
- Average deceleration (m/s²)
- Average deceleration (g)
- Minimum speed (km/h)
- Braking start location (m)
- Braking end location (m)

The calculated results are displayed in the terminal
and saved as CSV files in the `data/` directory.

The program also generates a four-panel comparison
figure containing:

- Speed versus distance
- Brake application versus distance
- Braking duration comparison
- Average deceleration comparison

Figures are automatically saved as PNG files at 200 DPI
in the `figures/` directory.

Results and figures with the same lap and braking zone
will be overwritten when another comparison is performed.

## File Structure

| File | Description |
|---|---|
| `main.py` | Primary program and user interface |
| `fetch_data.py` | Retrieves and saves historical OpenF1 data |
| `analysis.py` | Processes telemetry and calculates braking metrics |
| `make_plots.py` | Generates and saves comparison figures |
| `verify.py` | Performs numerical verification tests |
| `requirements.txt` | Required Python packages |
| `spec_history.md` | Project specification history |
| `data/` | Downloaded telemetry and calculated results |
| `figures/` | Generated comparison figures |

## Braking Zones

The Bahrain International Circuit contains 15 turns.
Connected turns were grouped into eight approximate
braking zones based on the circuit layout and reference
telemetry from lap 20.

Selecting any turn within a group returns the results
for its associated braking zone.

| Turns | Distance Range (m) |
|---|---:|
| 1-3 | 400-850 |
| 4 | 1200-1600 |
| 5-7 | 1650-1950 |
| 8 | 2000-2350 |
| 9-10 | 2400-2850 |
| 11-12 | 3100-3550 |
| 13 | 3800-4200 |
| 14-15 | 4550-5050 |

These distance boundaries were manually estimated from
speed and brake application telemetry. They do not
represent exact geometric corner boundaries.

The official Formula 1 circuit map was used as a reference
for identifying turn numbers and connected corner complexes.

## Numerical Methods

Vehicle speed is converted from km/h to m/s.
The trapezoidal rule is used to estimate distance
traveled between consecutive telemetry measurements.

Brake application is treated as a binary condition that
remains constant until the next telemetry measurement.

Braking duration and braking distance are calculated
by summing the time and distance intervals during
which the brakes are applied.

Average deceleration is calculated by dividing the
total reduction in velocity during braking by the
total braking duration.

## Verification

Run the verification script using:

```bash
python verify.py
```

The verification script evaluates:

- Constant velocity numerical integration
- Braking duration and distance calculations
- Initial and final braking speeds
- Average deceleration
- Conditions with no brake application
- Connected corner mapping
- Estimated circuit length

All five verification tests passed during development.

The calculated lap distance for Verstappen on lap 20
was 5,335.32 m, which differed from the official
circuit length of 5,412 m by approximately 1.42%.

The verification script requires the saved telemetry
file `data/telemetry_1_lap_20.csv`.

## Data Sources and Provenance

Historical race telemetry was retrieved on
December 2, 2026, from the OpenF1 API.

- [OpenF1 API](https://api.openf1.org/v1)
- [OpenF1 API Documentation](https://openf1.org/docs/)
- [Formula 1 - Bahrain International Circuit Map](https://www.formula1.com/en/information/bahrain-bahrain-international-circuit-sakhir.2CaIdaOTCgQ3Yfnb37NmSS)

The following OpenF1 endpoints were used:

| Endpoint | Retrieved Data |
|---|---|
| sessions | Race session information |
| drivers | Driver numbers, names, and teams |
| laps | Lap numbers, timestamps, and durations |
| car_data | Vehicle speed, brake application, and other telemetry |

The official Formula 1 circuit map was used to identify
turn numbering, interpret connected corners, and reference
the nominal circuit length of 5,412 m.

The numerical braking-zone boundaries were determined
from telemetry rather than taken directly from the
circuit map.

Previously downloaded car telemetry is reused when
available. An internet connection is required to retrieve
race session information, driver information, and any
missing telemetry.

## Limitations

- Telemetry is sampled approximately every 0.27 seconds.
- Brake application is binary rather than measured brake
  pressure.
- Braking-zone boundaries are approximate.
- Vehicle distance is estimated through numerical integration.
- Different racing lines may result in different distances
  traveled by individual drivers.
- Connected corners are analyzed as combined braking zones.
- Tire condition, fuel load, traffic, and vehicle performance
  differences are not explicitly accounted for.
- Some driver and lap combinations may contain incomplete
  telemetry or braking events outside the predefined windows.
- Shorter braking duration does not necessarily indicate
  better overall driving performance.

## Course Information

University of Colorado Boulder

MCEN 1030 - Engineering Computing

Fall 2026
