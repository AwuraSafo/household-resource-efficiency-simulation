import pandas as pd
import matplotlib.pyplot as plt
from simulation import generate_sensor_data, save_to_csv


def plot_resource_patterns(csv_file="sensor_telemetry.csv", output_img="resource_efficiency_analysis.png"):
    """Generate hourly energy and water consumption profiles across occupancy states."""
    df = pd.read_csv(csv_file)
    df = df[df["status"] == "VALID"]

    hourly_avg = df.groupby("hour")[["energy_kwh", "water_litres"]].mean().reset_index()

    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

    # Top subplot: Average Hourly Energy Consumption (kWh)
    axes[0].plot(hourly_avg["hour"], hourly_avg["energy_kwh"], marker="o", linewidth=2, color="#1f77b4")
    axes[0].axvspan(6, 9, color="#ffbb78", alpha=0.3, label="Morning Peak (06:00–09:00)")
    axes[0].axvspan(18, 22, color="#ff9896", alpha=0.3, label="Evening Peak (18:00–22:00)")
    axes[0].set_ylabel("Avg Energy (kWh)")
    axes[0].set_title("Simulated Household Hourly Energy & Water Efficiency Profile (7-Day Average)")
    axes[0].grid(True, linestyle="--", alpha=0.5)
    axes[0].legend(loc="upper left")

    # Bottom subplot: Average Hourly Water Consumption (Litres)
    axes[1].bar(hourly_avg["hour"], hourly_avg["water_litres"], color="#2ca02c", alpha=0.8)
    axes[1].set_xlabel("Hour of Day (0–23)")
    axes[1].set_ylabel("Avg Water (Litres)")
    axes[1].set_xticks(range(0, 24))
    axes[1].grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(output_img, dpi=300)
    print(f"Saved analytical chart to {output_img}")


if __name__ == "__main__":
    records = generate_sensor_data(hours=168)
    save_to_csv(records)
    plot_resource_patterns()
