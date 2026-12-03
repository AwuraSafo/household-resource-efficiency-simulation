import csv
import random
from datetime import datetime, timedelta


def generate_sensor_data(hours=168, seed=42):
    """Simulate 7 days (168 hours) of household environmental sensor telemetry."""
    random.seed(seed)
    start_time = datetime(2024, 9, 1, 0, 0)
    records = []

    for hour_offset in range(hours):
        timestamp = start_time + timedelta(hours=hour_offset)
        hour_of_day = timestamp.hour

        # Simulate ambient temperature & occupancy patterns
        is_peak_hour = (6 <= hour_of_day <= 9) or (18 <= hour_of_day <= 22)
        occupancy = 1 if (is_peak_hour or random.random() < 0.45) else 0

        ambient_temp_c = round(25.0 + 4.5 * (1 if 11 <= hour_of_day <= 16 else 0) + random.uniform(-0.8, 0.8), 2)
        humidity_pct = round(random.uniform(58.0, 82.0), 1)

        # Baseline vs. peak energy (kWh) and water (litres) consumption
        if occupancy == 1:
            energy_kwh = round(random.uniform(0.65, 1.45) if is_peak_hour else random.uniform(0.35, 0.80), 3)
            water_litres = round(random.uniform(18.0, 48.0) if is_peak_hour else random.uniform(5.0, 20.0), 2)
        else:
            # Phantom/standby load when household is unoccupied
            energy_kwh = round(random.uniform(0.12, 0.25), 3)
            water_litres = 0.0

        # Data integrity check to safeguard against sensor corruption
        status = "VALID"
        if ambient_temp_c < 0 or energy_kwh < 0 or water_litres < 0:
            status = "CORRUPT_FLAGGED"

        records.append({
            "timestamp": timestamp.strftime("%Y-%m-%d %H:%M"),
            "hour": hour_of_day,
            "occupancy": occupancy,
            "ambient_temp_c": ambient_temp_c,
            "humidity_pct": humidity_pct,
            "energy_kwh": energy_kwh,
            "water_litres": water_litres,
            "status": status,
        })

    return records


def save_to_csv(records, filename="sensor_telemetry.csv"):
    """Export validated telemetry records to CSV."""
    fieldnames = [
        "timestamp", "hour", "occupancy", "ambient_temp_c",
        "humidity_pct", "energy_kwh", "water_litres", "status"
    ]
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


def evaluate_efficiency(records):
    """Analyze standby waste and peak-hour consumption to guide conservation interventions."""
    valid_records = [r for r in records if r["status"] == "VALID"]
    total_energy = sum(r["energy_kwh"] for r in valid_records)
    total_water = sum(r["water_litres"] for r in valid_records)

    standby_energy = sum(r["energy_kwh"] for r in valid_records if r["occupancy"] == 0)
    peak_energy = sum(r["energy_kwh"] for r in valid_records if (6 <= r["hour"] <= 9) or (18 <= r["hour"] <= 22))

    standby_share = (standby_energy / total_energy) * 100
    peak_share = (peak_energy / total_energy) * 100

    print("=== Household Resource & Energy Efficiency Summary (7-Day Simulation) ===")
    print(f"Validated Sensor Records : {len(valid_records)} / {len(records)}")
    print(f"Total Energy Consumed    : {total_energy:.2f} kWh")
    print(f"Total Water Consumed     : {total_water:.2f} Litres")
    print(f"Unoccupied Standby Load  : {standby_energy:.2f} kWh ({standby_share:.1f}% of total energy)")
    print(f"Peak-Hour Energy Share   : {peak_energy:.2f} kWh ({peak_share:.1f}% of total energy)")


if __name__ == "__main__":
    telemetry = generate_sensor_data(hours=168)
    save_to_csv(telemetry)
    evaluate_efficiency(telemetry)
