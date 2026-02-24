class SectorAnalyzer:

    def __init__(self, recorder):
        self.recorder = recorder

    def best_sectors(self, driver_name) -> list:
        data = self.recorder.get_driver_data(driver_name)
        if not data:
            return []

        num_sectors = len(data[0]["sectors"])
        bests = []
        for i in range(num_sectors):
            sector_times = [d["sectors"][i] for d in data if len(d["sectors"]) > i]
            bests.append(min(sector_times) if sector_times else 0.0)
        return bests

    def theoretical_best(self, driver_name) -> float:
        bests = self.best_sectors(driver_name)
        return sum(bests) if bests else 0.0

    def sector_comparison(self, driver1, driver2) -> dict:
        s1 = self.best_sectors(driver1)
        s2 = self.best_sectors(driver2)

        length = min(len(s1), len(s2))
        delta = [s1[i] - s2[i] for i in range(length)]

        return {
            "driver1_best": s1,
            "driver2_best": s2,
            "delta": delta,
        }
