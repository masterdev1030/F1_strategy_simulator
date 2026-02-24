import matplotlib.pyplot as plt
from statistics import median


def plot_lap_times(result):
    drivers = [ds for ds in result.classification if not ds.retired][:5]

    fig, ax = plt.subplots(figsize=(14, 7))
    colors = plt.cm.tab10(range(len(drivers)))
    markers = ['o', 's', '^', 'D', 'v']

    for idx, ds in enumerate(drivers):
        times = ds.lap_times
        if not times:
            continue

        med = median(times)
        threshold = med * 1.3

        laps = []
        filtered = []
        for i, t in enumerate(times, 1):
            if t < threshold:
                laps.append(i)
                filtered.append(t)

        ax.scatter(laps, filtered, label=ds.driver.name,
                   color=colors[idx], marker=markers[idx % len(markers)],
                   s=15, alpha=0.7)

    ax.set_xlabel("Lap")
    ax.set_ylabel("Lap Time (s)")
    ax.set_title(f"{result.circuit.name} - Lap Times")
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
