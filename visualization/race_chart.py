import matplotlib.pyplot as plt


def plot_position_changes(result):
    drivers = [ds for ds in result.classification if not ds.retired]
    total_laps = result.total_laps

    colors = plt.cm.tab20(range(len(drivers)))

    fig, ax = plt.subplots(figsize=(14, 8))

    for idx, ds in enumerate(drivers):
        cumulative = []
        running = 0.0
        for lt in ds.lap_times:
            running += lt
            cumulative.append(running)

        positions_by_lap = {ds.driver.name: cumulative}
        # we'll collect all and sort below

    all_cumulative = {}
    for ds in drivers:
        running = 0.0
        times = []
        for lt in ds.lap_times:
            running += lt
            times.append(running)
        all_cumulative[ds.driver.name] = times

    min_laps = min(len(t) for t in all_cumulative.values())

    positions = {name: [] for name in all_cumulative}
    for lap in range(min_laps):
        lap_times = [(name, all_cumulative[name][lap]) for name in all_cumulative]
        lap_times.sort(key=lambda x: x[1])
        for pos, (name, _) in enumerate(lap_times, 1):
            positions[name].append(pos)

    for idx, ds in enumerate(drivers):
        name = ds.driver.name
        if name in positions and positions[name]:
            ax.plot(range(1, len(positions[name]) + 1), positions[name],
                    label=name, color=colors[idx], linewidth=1.5)

    ax.set_xlabel("Lap")
    ax.set_ylabel("Position")
    ax.set_title(f"{result.circuit.name} - Position Changes")
    ax.invert_yaxis()
    ax.set_yticks(range(1, len(drivers) + 1))
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5), fontsize=8)
    plt.tight_layout()
    plt.show()
