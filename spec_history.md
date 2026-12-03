
# Project Specification History

## November 10, 2026 - Initial Project Specification

- Proposed developing a program to simulate and optimize
  the racing line of a Formula 1 vehicle through a corner.
- Selected OpenF1 as the primary source of historical
  vehicle telemetry.
- Discussed incorporating vehicle speed, acceleration,
  tire grip, and corner geometry.
- Selected the Bahrain Grand Prix as the reference race.

## November 12, 2026 - Track Geometry and Telemetry

- Narrowed the initial analysis to Turn 1 to reduce
  the complexity of the simulation.
- Investigated the accuracy of positional telemetry.
- Explored external circuit geometry from MultiViewer.
- Identified difficulties with coordinate alignment,
  scaling, and reconstructing the racing line.
- Recognized that telemetry limitations could affect
  the accuracy of the proposed simulation.

## November 17, 2026 - Evaluation of Modeling Approach

- Continued investigating the relationship between
  corner geometry, vehicle speed, and acceleration.
- Evaluated the feasibility of reconstructing an
  accurate racing line from historical telemetry.
- Considered simplifying the vehicle dynamics model
  to reduce computational complexity.

## November 19, 2026 - Alternative Project Approaches

- Recognized that racing line optimization was becoming
  too complex relative to the project requirements.
- Investigated simpler applications of Formula 1 telemetry.
- Considered alternative approaches that retained
  numerical methods and engineering analysis.
- Discussed pit stop strategy optimization as one
  potential alternative.

## November 19, 2026 - Scope Reduction

- Prioritized developing a functional and verifiable
  program over completing a complex vehicle simulation.
- Reconsidered the project scope to focus more heavily
  on processing and analyzing measured telemetry.
- Identified track geometry reconstruction and vehicle
  dynamics modeling as major sources of complexity.

## November 19, 2026 - Revised Project Specification

- Selected comparative driver braking performance
  as the final project objective.
- Established the 2024 Bahrain Grand Prix as the
  fixed reference race.
- Specified that users should be able to select
  drivers, race laps, and turns.
- Selected braking duration, braking distance,
  initial and final braking speeds, and average
  deceleration as the primary performance metrics.

## November 19, 2026 - Data Retrieval

- Determined that downloading telemetry for an entire
  race was unnecessary for individual lap comparisons.
- Used lap timestamps and durations to retrieve only
  the required telemetry.
- Implemented local CSV storage to preserve raw data
  and avoid repeated telemetry requests.

## November 19, 2026 - Numerical Methods and Braking Zones

- Selected trapezoidal integration to estimate distance
  traveled from vehicle speed measurements.
- Compared calculated lap distances against the
  nominal circuit length.
- Used speed and brake application plots alongside
  the official Formula 1 circuit map to identify
  approximate braking zones.
- Recognized that connected turns could share a
  common braking event.
- Grouped the 15 turns into eight braking zones.
- Implemented a mapping dictionary after discovering
  that selecting a secondary turn within a connected
  braking zone caused an error.
- Incorporated multiple braking events into the
  braking duration and deceleration calculations.

## November 24, 2026 - Visualization and Program Integration

- Determined that speed profiles alone were insufficient
  to communicate differences in braking performance.
- Combined speed, brake application, braking duration,
  and average deceleration into a four-panel figure.
- Implemented automatic PNG exports at 200 DPI.
- Replaced hardcoded driver and lap selections with
  interactive user inputs.
- Implemented input validation and support for
  multiple drivers.
- Added automatic CSV exports of calculated results.

## November 27, 2026 - Verification

- Recognized that comparing the estimated circuit length
  alone was insufficient to verify all calculations.
- Developed controlled test cases with known analytical
  solutions.
- Verified numerical integration, braking duration,
  braking distance, braking speeds, and deceleration.
- Verified the mapping of connected turns.
- Successfully completed all five verification tests.

### Documentation Note

This document was compiled on December 2, 2026,
from previous project discussions and previos chat logs compiled from ChatGPT.
