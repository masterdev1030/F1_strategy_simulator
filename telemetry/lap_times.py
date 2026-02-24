import statistics


class LapTimeAnalyzer:

    def __init__(self, recorder):
        self.recorder = recorder

    def fastest_lap(self, driver_name):
        data = self.recorder.get_driver_data(driver_name)
        if not data:
            return None
        return min(data, key=lambda x: x["time"])

    def average_lap_time(self, driver_name, exclude_first=1, exclude_pit_laps=True) -> float:
        data = self.recorder.get_driver_data(driver_name)
        if not data:
            return 0.0

        times = [d["time"] for d in data[exclude_first:]]
        if not times:
            return 0.0

        if exclude_pit_laps and len(times) > 2:
            median = statistics.median(times)
            times = [t for t in times if t < median * 1.5]

        return statistics.mean(times) if times else 0.0

    def top_n_laps(self, driver_name, n=5) -> list:
        data = self.recorder.get_driver_data(driver_name)
        return sorted(data, key=lambda x: x["time"])[:n]

    def consistency_rating(self, driver_name) -> float:
        data = self.recorder.get_driver_data(driver_name)
        if len(data) < 3:
            return 0.0

        times = [d["time"] for d in data[1:]]
        median = statistics.median(times)
        clean = [t for t in times if t < median * 1.5]

        if len(clean) < 2:
            return 0.0
        return statistics.stdev(clean)
