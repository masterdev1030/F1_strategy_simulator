def print_strategy_comparison(result):
    print(f"\n{'=' * 55}")
    print("  Strategy Comparison")
    print(f"{'=' * 55}\n")

    header = f"{'Driver':<20} {'Stops':>5}  {'Compounds':<25} {'Pit Time':>10}"
    print(header)
    print("-" * len(header))

    for ds in sorted(result.classification, key=lambda d: d.position):
        if ds.retired:
            continue
        stops = len(ds.pit_stops)
        compounds = _get_compounds_used(ds)
        pit_time = stops * ds.team.pit_crew_time + stops * result.circuit.pit_loss_time
        print(f"{ds.driver.name:<20} {stops:>5}  {compounds:<25} {pit_time:>9.1f}s")

    print()
    counts = count_strategy_types(result)
    print("Strategy Distribution:")
    for strat, info in sorted(counts.items()):
        best_pos = info["best_position"]
        print(f"  {strat}: {info['count']} drivers (best finish: P{best_pos})")
    print()


def _get_compounds_used(driver_state):
    compounds = []
    if driver_state.pit_stops:
        compounds.append(driver_state.pit_stops[0]["compound_from"])
        for stop in driver_state.pit_stops:
            compounds.append(stop["compound_to"])
    else:
        compounds.append(driver_state.current_tire.compound.value)
    return " -> ".join(c.upper() for c in compounds)


def count_strategy_types(result):
    counts = {}
    for ds in result.classification:
        if ds.retired:
            continue
        n = len(ds.pit_stops)
        label = f"{n}-stop"
        if label not in counts:
            counts[label] = {"count": 0, "best_position": 99}
        counts[label]["count"] += 1
        counts[label]["best_position"] = min(counts[label]["best_position"], ds.position)
    return counts
