class RainModel:

    def __init__(self, rng):
        self.rng = rng
        self._trend = 0.0

    def update(self, current_rain, lap, total_laps) -> float:
        self._trend += self.rng.gauss(0, 0.02)
        self._trend = max(-0.05, min(0.05, self._trend))

        new_rain = current_rain + self._trend + self.rng.gauss(0, 0.01)

        # slight bias toward rain mid-race
        progress = lap / total_laps if total_laps > 0 else 0.5
        mid_race_bias = 0.002 * (1 - abs(progress - 0.5) * 2)
        new_rain += mid_race_bias

        return max(0.0, min(1.0, new_rain))

    def chance_of_rain_start(self, current_rain, humidity) -> float:
        if current_rain > 0.01:
            return 0.0
        return humidity * 0.005
