import csv
import os


def export_results(result, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    _export_classification(result, output_dir)
    _export_lap_times(result, output_dir)
    print(f"Results exported to {output_dir}/")


def _export_classification(result, output_dir):
    filepath = os.path.join(output_dir, "race_classification.csv")
    leader_time = 0
    finishers = [ds for ds in result.classification if not ds.retired]
    if finishers:
        leader_time = finishers[0].total_time

    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Pos", "Number", "Driver", "Team", "TotalTime", "Gap", "Stops", "Status"])

        for ds in result.classification:
            status = "DNF" if ds.retired else "Finished"
            gap = 0.0 if ds.position == 1 else ds.total_time - leader_time
            writer.writerow([
                ds.position,
                ds.driver.number,
                ds.driver.name,
                ds.team.name,
                f"{ds.total_time:.3f}",
                f"{gap:.3f}",
                len(ds.pit_stops),
                status,
            ])


def _export_lap_times(result, output_dir):
    filepath = os.path.join(output_dir, "lap_times.csv")

    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Driver", "Lap", "Time", "Tire", "Fuel", "Position"])

        for ds in result.classification:
            compound = ds.current_tire.compound.value
            stops = sorted(ds.pit_stops, key=lambda s: s["lap"])
            stop_idx = 0
            current_compound = stops[0]["compound_from"] if stops else compound

            for lap_num, time in enumerate(ds.lap_times, 1):
                if stop_idx < len(stops) and lap_num > stops[stop_idx]["lap"]:
                    current_compound = stops[stop_idx]["compound_to"]
                    stop_idx += 1

                writer.writerow([
                    ds.driver.name,
                    lap_num,
                    f"{time:.3f}",
                    current_compound,
                    "",
                    "",
                ])
