# Household Resource & Energy Efficiency Simulation

An event-driven Python simulation that generates, validates, and analyses household environmental sensor telemetry to evaluate energy and water conservation patterns and inform behavioural sustainability interventions.

## Overview
Urban households face significant resource inefficiencies from unoccupied standby ("phantom") power loads and peak-hour consumption spikes. This project models 7 days (168 hours) of hourly household sensor data—including occupancy states, ambient temperature, relative humidity, electricity usage (kWh), and water consumption (litres)—while enforcing automated data-integrity checks against corrupted telemetry feeds.

## Key Features
* **Event-Driven Sensor Telemetry (`simulation.py`):** Simulates hourly household environmental and resource metrics across occupied, unoccupied, and peak-demand windows.
* **Telemetry Integrity Validation:** Automatically flags out-of-range or corrupted sensor readings (`CORRUPT_FLAGGED`) before downstream analytics.
* **Efficiency Diagnostics:** Quantifies total energy/water demand, peak-hour load share, and unoccupied standby energy waste.
* **Visual Analytics (`visualize.py`):** Produces high-resolution hourly consumption profiles highlighting morning (06:00–09:00) and evening (18:00–22:00) demand peaks.

## Project Structure
* `simulation.py` - Sensor telemetry generator, integrity validator, and efficiency summary
* `visualize.py` - Hourly energy and water consumption visualization script
* `requirements.txt` - Python package dependencies
* `README.md` - Project documentation

## Quick Start
1. **Clone the repository:** `git clone https://github.com/AwuraSafo/household-resource-efficiency-simulation.git`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Run the simulation:** `python simulation.py`
4. **Generate analytical charts:** `python visualize.py`

## Sample Output
Running `simulation.py` outputs a 7-day conservation summary and exports `sensor_telemetry.csv`:
* **Validated Sensor Records:** 168 / 168
* **Total Energy Consumed:** 83.41 kWh
* **Total Water Consumed:** 2,306.15 Litres
* **Unoccupied Standby Load:** 9.77 kWh (11.7% of total energy)
* **Peak-Hour Energy Share:** 56.14 kWh (67.3% of total energy)
* ### Hourly Energy & Water Demand Profile
![Household Energy and Water Consumption Profile](resource_efficiency_analysis.png)


## Author
**Awura Ama Safo**  


