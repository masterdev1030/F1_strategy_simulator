class SpeedEstimator:

    BASE_SPEED = 280  # km/h average reference

    def __init__(self, circuit):
        self.circuit = circuit

    def estimate_speed(self, sector_time, sector) -> float:
        if sector_time <= 0:
            return 0.0
        return self.BASE_SPEED * (sector.base_time / sector_time)

    def min_max_speed(self, recorder, driver_name) -> dict:
        data = recorder.get_driver_data(driver_name)
        if not data:
            return {}

        sectors = self.circuit.sectors
        result = {}
        for i, sector in enumerate(sectors):
            speeds = []
            for lap in data:
                if len(lap["sectors"]) > i:
                    speeds.append(self.estimate_speed(lap["sectors"][i], sector))
            if speeds:
                result[f"sector_{i + 1}"] = {
                    "min": round(min(speeds), 1),
                    "max": round(max(speeds), 1),
                }
        return result

    def speed_trap(self, recorder, driver_name, sector_idx=0) -> float:
        data = recorder.get_driver_data(driver_name)
        if not data:
            return 0.0

        sector = self.circuit.sectors[sector_idx]
        speeds = [
            self.estimate_speed(lap["sectors"][sector_idx], sector)
            for lap in data
            if len(lap["sectors"]) > sector_idx
        ]
        return max(speeds) if speeds else 0.0
