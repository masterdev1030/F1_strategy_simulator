import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

COMPOUND_COLORS = {
    "soft": "#FF3333",
    "medium": "#FFD700",
    "hard": "#CCCCCC",
    "intermediate": "#00CC00",
    "wet": "#3366FF",
}


def plot_strategy_summary(result):
    drivers = sorted(
        [ds for ds in result.classification if not ds.retired],
        key=lambda d: d.position
    )
    total_laps = result.total_laps

    fig, ax = plt.subplots(figsize=(14, max(6, len(drivers) * 0.4)))

    for i, ds in enumerate(drivers):
        stints = _build_stints(ds, total_laps)
        for stint in stints:
            color = COMPOUND_COLORS.get(stint["compound"], "#999999")
            ax.barh(i, stint["length"], left=stint["start"] - 1,
                    color=color, edgecolor="black", linewidth=0.5, height=0.7)

    ax.set_yticks(range(len(drivers)))
    ax.set_yticklabels([f"P{ds.position} {ds.driver.name}" for ds in drivers])
    ax.set_xlabel("Lap")
    ax.set_title("Race Strategy Overview")
    ax.invert_yaxis()

    patches = [mpatches.Patch(color=c, label=name) for name, c in COMPOUND_COLORS.items()]
    ax.legend(handles=patches, loc="lower right", fontsize=8)

    plt.tight_layout()
    plt.show()


def _build_stints(driver_state, total_laps):
    stints = []
    stops = sorted(driver_state.pit_stops, key=lambda s: s["lap"])
    start = 1

    if stops:
        compound = stops[0]["compound_from"]
    else:
        compound = driver_state.current_tire.compound.value

    for stop in stops:
        length = stop["lap"] - start + 1
        if length > 0:
            stints.append({"compound": compound, "start": start, "length": length})
        start = stop["lap"] + 1
        compound = stop["compound_to"]

    remaining = total_laps - start + 1
    if remaining > 0:
        stints.append({"compound": compound, "start": start, "length": remaining})

    return stints
