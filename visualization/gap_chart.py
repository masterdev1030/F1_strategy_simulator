import matplotlib.pyplot as plt


def plot_gap_to_leader(result):
    drivers = [ds for ds in result.classification if not ds.retired][:10]

    all_cumulative = {}
    for ds in drivers:
        running = 0.0
        times = []
        for lt in ds.lap_times:
            running += lt
            times.append(running)
        all_cumulative[ds.driver.name] = times

    if not all_cumulative:
        return

    min_laps = min(len(t) for t in all_cumulative.values())

    leader_times = []
    for lap in range(min_laps):
        leader_times.append(min(all_cumulative[name][lap] for name in all_cumulative))

    fig, ax = plt.subplots(figsize=(14, 7))
    colors = plt.cm.tab10(range(len(drivers)))

    for idx, ds in enumerate(drivers):
        name = ds.driver.name
        gaps = [all_cumulative[name][lap] - leader_times[lap] for lap in range(min_laps)]
        ax.plot(range(1, min_laps + 1), gaps, label=name, color=colors[idx], linewidth=1.2)

    ax.set_xlabel("Lap")
    ax.set_ylabel("Gap to Leader (s)")
    ax.set_title(f"{result.circuit.name} - Gap to Leader")
    ax.legend(loc="upper left", fontsize=8)
    ax.set_xlim(1, min_laps)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
