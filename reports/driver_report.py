from utils.time_formatter import secs_to_lap_time
from statistics import median


def print_driver_report(result, driver_name):
    ds = None
    for d in result.classification:
        if d.driver.name == driver_name:
            ds = d
            break

    if ds is None:
        print(f"Driver '{driver_name}' not found in classification")
        return

    print(f"\n--- {ds.driver.name} (#{ds.driver.number}) - {ds.team.name} ---")
    print(f"Finished: P{ds.position}" if not ds.retired else "Status: DNF")
    print(f"Total Time: {secs_to_lap_time(ds.total_time)}")

    stints = get_stint_breakdown(ds)
    print(f"\nStints ({len(stints)}):")
    for i, stint in enumerate(stints, 1):
        print(f"  Stint {i}: {stint['compound'].upper()} - "
              f"Laps {stint['start_lap']}-{stint['end_lap']} ({stint['laps']} laps)")

    if ds.lap_times:
        clean_times = _filter_pit_laps(ds.lap_times)
        best = min(clean_times) if clean_times else min(ds.lap_times)
        avg = sum(clean_times) / len(clean_times) if clean_times else 0

        print(f"\nBest Lap: {secs_to_lap_time(best)}")
        print(f"Average Lap: {secs_to_lap_time(avg)}")

    if ds.pit_stops:
        print(f"\nPit Stops ({len(ds.pit_stops)}):")
        for stop in ds.pit_stops:
            print(f"  Lap {stop['lap']}: {stop['compound_from'].upper()} -> {stop['compound_to'].upper()}")

    print()


def get_stint_breakdown(driver_state):
    stints = []
    stops = sorted(driver_state.pit_stops, key=lambda s: s["lap"])
    total_laps = len(driver_state.lap_times)

    if not stops:
        compound = driver_state.current_tire.compound.value
        return [{"compound": compound, "laps": total_laps, "start_lap": 1, "end_lap": total_laps}]

    start = 1
    compound = stops[0]["compound_from"]
    for stop in stops:
        end = stop["lap"]
        stints.append({"compound": compound, "laps": end - start + 1, "start_lap": start, "end_lap": end})
        start = end + 1
        compound = stop["compound_to"]

    if start <= total_laps:
        stints.append({"compound": compound, "laps": total_laps - start + 1, "start_lap": start, "end_lap": total_laps})

    return stints


def _filter_pit_laps(lap_times):
    if len(lap_times) < 3:
        return lap_times[:]
    med = median(lap_times)
    return [t for t in lap_times if t < med * 1.3]
