class TemperatureModel:

    def __init__(self, base_track_temp, base_air_temp):
        self.base_track = base_track_temp
        self.base_air = base_air_temp

    def update(self, rain_intensity, lap, total_laps, rng) -> tuple:
        progress = lap / total_laps if total_laps > 0 else 0.5

        # temp peaks mid-race, dips at start and end
        time_factor = -2 * (progress - 0.5) ** 2 + 0.5

        rain_cooling = rain_intensity * 15

        track = self.base_track + time_factor * 3 - rain_cooling + rng.gauss(0, 0.5)
        air = self.base_air + rng.gauss(0, 0.2)

        return (round(track, 1), round(air, 1))
