import matplotlib.pyplot as plt

COMPOUND_COLORS = {
    "soft": "#FF3333",
    "medium": "#FFD700",
    "hard": "#CCCCCC",
    "intermediate": "#00CC00",
    "wet": "#3366FF",
}


def plot_tire_life(result):
    drivers = [ds for ds in result.classification if not ds.retired][:5]
    total_laps = result.total_laps

    fig, ax = plt.subplots(figsize=(12, 4))

    for i, ds in enumerate(drivers):
        stints = _get_stints(ds, total_laps)
        for stint in stints:
            color = COMPOUND_COLORS.get(stint["compound"], "#999999")
            ax.barh(i, stint["length"], left=stint["start"] - 1,
                    color=color, edgecolor="black", linewidth=0.5, height=0.6)

    ax.set_yticks(range(len(drivers)))
    ax.set_yticklabels([ds.driver.name for ds in drivers])
    ax.set_xlabel("Lap")
    ax.set_title("Tire Strategy - Top 5")
    ax.invert_yaxis()

    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in COMPOUND_COLORS.values()]
    ax.legend(handles, COMPOUND_COLORS.keys(), loc="lower right", fontsize=8)

    plt.tight_layout()
    plt.show()


def _get_stints(driver_state, total_laps):
    stints = []
    stops = sorted(driver_state.pit_stops, key=lambda s: s["lap"])
    start = 1
    compound = stops[0]["compound_from"] if stops else driver_state.current_tire.compound.value

    for stop in stops:
        stints.append({"compound": compound, "start": start, "length": stop["lap"] - start + 1})
        start = stop["lap"] + 1
        compound = stop["compound_to"]

    stints.append({"compound": compound, "start": start, "length": total_laps - start + 1})
    return stints
