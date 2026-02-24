class TelemetryRecorder:

    def __init__(self):
        self.laps = {}

    def record_lap(self, driver_name, lap_num, lap_time, sector_times,
                   tire_compound, fuel, position):
        if driver_name not in self.laps:
            self.laps[driver_name] = []
        self.laps[driver_name].append({
            "lap": lap_num,
            "time": lap_time,
            "sectors": sector_times,
            "tire": tire_compound,
            "fuel": round(fuel, 1),
            "position": position,
        })

    def get_driver_data(self, driver_name) -> list:
        return self.laps.get(driver_name, [])

    def get_all_drivers(self) -> list:
        return list(self.laps.keys())

    def get_lap_count(self) -> int:
        if not self.laps:
            return 0
        return max(len(v) for v in self.laps.values())
