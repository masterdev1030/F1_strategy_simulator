from models.weather_condition import WeatherCondition
from weather.rain_model import RainModel
from weather.temperature_model import TemperatureModel


_PRESETS = {
    "dry": dict(track_temp=45.0, air_temp=28.0, rain_intensity=0.0, humidity=0.4, wind_speed=5.0),
    "wet": dict(track_temp=30.0, air_temp=18.0, rain_intensity=0.6, humidity=0.85, wind_speed=12.0),
    "dynamic": dict(track_temp=45.0, air_temp=28.0, rain_intensity=0.0, humidity=0.55, wind_speed=6.0),
}


class WeatherEngine:

    def __init__(self, mode, rng):
        self.mode = mode
        self.rng = rng

        preset = _PRESETS.get(mode, _PRESETS["dry"])
        self._current = WeatherCondition(**preset)

        self.rain_model = RainModel(rng)
        self.temp_model = TemperatureModel(preset["track_temp"], preset["air_temp"])

    def update(self, current_lap, total_laps) -> WeatherCondition:
        if self.mode in ("dry", "wet"):
            return self._current

        # dynamic weather
        new_rain = self.rain_model.update(
            self._current.rain_intensity, current_lap, total_laps
        )

        # chance of rain starting from nothing
        if self._current.rain_intensity == 0.0:
            if self.rng.random() < self.rain_model.chance_of_rain_start(
                self._current.rain_intensity, self._current.humidity
            ):
                new_rain = 0.05 + self.rng.random() * 0.1

        track_temp, air_temp = self.temp_model.update(
            new_rain, current_lap, total_laps, self.rng
        )

        self._current = WeatherCondition(
            track_temp=track_temp,
            air_temp=air_temp,
            rain_intensity=round(new_rain, 3),
            humidity=self._current.humidity + self.rng.gauss(0, 0.005),
            wind_speed=max(0, self._current.wind_speed + self.rng.gauss(0, 0.3)),
        )
        return self._current

    @property
    def current(self) -> WeatherCondition:
        return self._current
