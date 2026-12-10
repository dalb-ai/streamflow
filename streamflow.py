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


# Main program
sites = ["10163000", "10155200", "10155500", "10154200", "10155000"]
dates, flows = load_streamflow("June-2021-Provo-River-Streamflow-Rates (1).csv")
plot_streamflow(dates, flows, sites)
