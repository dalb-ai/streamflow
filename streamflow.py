import matplotlib.pyplot as plt
import numpy as np


def load_streamflow(filename):
    """Read the streamflow CSV. Return the dates and a 2D array of flows (cfs), one column per gauge."""
    data_provo = np.genfromtxt(
        filename,
        delimiter=',',
        dtype=str,
        skip_header=1
    )

    dates = data_provo[:, 0]
    flows = data_provo[:, 1:6].astype(float)
    return dates, flows


def plot_streamflow(dates, flows, sites):
    """Plot the flow at each gauge, with the same title, labels, and formatting as the Matplotlib HW."""
    plt.figure(figsize=(12, 6))

    for column, site in enumerate(sites):
        plt.plot(
            dates,
            flows[:, column],
            label=f'Site {site}',
            linewidth=1.5
        )

    plt.title('Provo River Streamflow Rates (June 2021)', fontsize=14)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Flow Rate (cfs)', fontsize=12)
    plt.xticks(dates[::5], rotation=45)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("provo_streamflow.png", dpi=150, bbox_inches="tight")
    plt.show()


def summarize(dates, flows, sites): #AI helped me write this function, it is helping me analyze the data and print out the max, min, and average flow rates. 
    """Print and save summary statistics for each gauge."""
    # Excel check for gauge 10163000: MAX = 131.0 cfs; AVERAGE = 56.95236111111111 cfs
    print(f"{'Gauge':<12}{'Max (cfs)':>12}{'Date of max':>21}{'Min (cfs)':>12}{'Avg (cfs)':>12}")

    with open("streamflow_summary.csv", "w") as summary_file:
        summary_file.write("Gauge,Max (cfs),Date of max,Min (cfs),Avg (cfs)\n")

        for column, site in enumerate(sites):
            gauge_flows = flows[:, column]
            maximum = np.max(gauge_flows)
            minimum = np.min(gauge_flows)
            average = np.mean(gauge_flows)
            max_row = np.argmax(gauge_flows)
            date_of_max = dates[max_row]

            print(
                f"{site:<12}"
                f"{maximum:12.1f}"
                f"{date_of_max:>21}"
                f"{minimum:12.1f}"
                f"{average:12.1f}"
            )
            summary_file.write(
                f"{site},{maximum:.1f},{date_of_max},{minimum:.1f},{average:.1f}\n"
            )


def report_hours_above_threshold(flows, sites, threshold):
    # AI helped add this loop. This helps me count the readings above the threshold and help me convert each 15-minute reading to 0.25 hours for each gauge.
    print(f"\nHours in June above {threshold:g} cfs:")
    print(f"{'Gauge':<12}{'Hours above':>12}")

    for column, site in enumerate(sites):
        readings_above = np.sum(flows[:, column] > threshold)
        hours_above = readings_above * 0.25
        print(f"{site:<12}{hours_above:12.2f}")


# Main program
sites = ["10163000", "10155200", "10155500", "10154200", "10155000"]
dates, flows = load_streamflow("June-2021-Provo-River-Streamflow-Rates (1).csv")
plot_streamflow(dates, flows, sites)
summarize(dates, flows, sites)

threshold = float(input("\nEnter a flow threshold in cfs: "))
report_hours_above_threshold(flows, sites, threshold)
