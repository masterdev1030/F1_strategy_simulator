class GapCalculator:

    def __init__(self, recorder):
        self.recorder = recorder

    def gap_to_leader(self, driver_name, lap) -> float:
        all_drivers = self.recorder.get_all_drivers()
        if not all_drivers:
            return 0.0

        cumulative = {}
        for name in all_drivers:
            data = self.recorder.get_driver_data(name)
            total = sum(d["time"] for d in data[:lap])
            cumulative[name] = total

        leader_time = min(cumulative.values())
        return cumulative.get(driver_name, 0.0) - leader_time

    def gap_evolution(self, driver1, driver2) -> list:
        d1 = self.recorder.get_driver_data(driver1)
        d2 = self.recorder.get_driver_data(driver2)
        laps = min(len(d1), len(d2))

        evolution = []
        cum1, cum2 = 0.0, 0.0
        for i in range(laps):
            cum1 += d1[i]["time"]
            cum2 += d2[i]["time"]
            evolution.append((i + 1, round(cum2 - cum1, 3)))
        return evolution

    def intervals_at_lap(self, all_drivers, lap) -> list:
        times = []
        for name in all_drivers:
            data = self.recorder.get_driver_data(name)
            total = sum(d["time"] for d in data[:lap])
            times.append((name, total))

        times.sort(key=lambda x: x[1])

        intervals = []
        for i, (name, t) in enumerate(times):
            if i == 0:
                intervals.append((name, 0.0))
            else:
                intervals.append((name, round(t - times[i - 1][1], 3)))
        return intervals
