from utils.time_formatter import secs_to_lap_time, format_gap


def print_race_classification(result):
    circuit_name = result.circuit.name
    print(f"\n{'=' * 60}")
    print(f"  {circuit_name} Grand Prix - Race Result")
    print(f"{'=' * 60}\n")

    header = f"{'Pos':>4}  {'No':>3}  {'Driver':<20} {'Team':<18} {'Time/Gap':>12}  {'Stops':>5}  {'Status':<6}"
    print(header)
    print("-" * len(header))

    finishers = [ds for ds in result.classification if not ds.retired]
    retired = [ds for ds in result.classification if ds.retired]
    leader_time = finishers[0].total_time if finishers else 0

    for ds in finishers:
        if ds.position == 1:
            time_str = secs_to_lap_time(ds.total_time)
        else:
            time_str = format_gap(ds.total_time - leader_time)

        stops = len(ds.pit_stops)
        print(f"{ds.position:>4}  {ds.driver.number:>3}  {ds.driver.name:<20} "
              f"{ds.team.name:<18} {time_str:>12}  {stops:>5}  {'OK':<6}")

    for ds in retired:
        stops = len(ds.pit_stops)
        print(f"{'DNF':>4}  {ds.driver.number:>3}  {ds.driver.name:<20} "
              f"{ds.team.name:<18} {'':>12}  {stops:>5}  {'DNF':<6}")

    print()
    if result.fastest_lap:
        fl = result.fastest_lap
        print(f"  Fastest Lap: {fl['driver']} - {secs_to_lap_time(fl['time'])} (Lap {fl['lap']})")

    if result.safety_car_laps:
        periods = _group_consecutive(result.safety_car_laps)
        for start, end in periods:
            if start == end:
                print(f"  Safety Car: Lap {start}")
            else:
                print(f"  Safety Car: Laps {start}-{end}")
    print()


def _group_consecutive(laps):
    if not laps:
        return []
    groups = []
    start = laps[0]
    prev = laps[0]
    for lap in laps[1:]:
        if lap == prev + 1:
            prev = lap
        else:
            groups.append((start, prev))
            start = lap
            prev = lap
    groups.append((start, prev))
    return groups


def print_summary_line(result):
    finishers = [ds for ds in result.classification if not ds.retired]
    retired_count = sum(1 for ds in result.classification if ds.retired)
    winner = finishers[0].driver.name if finishers else "N/A"
    fl = result.fastest_lap
    fl_str = f"{fl['driver']} {secs_to_lap_time(fl['time'])}" if fl else "N/A"
    print(f"Winner: {winner} | Fastest Lap: {fl_str} | {retired_count} DNFs")
