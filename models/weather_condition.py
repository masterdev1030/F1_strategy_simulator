from dataclasses import dataclass


@dataclass
class WeatherCondition:
    track_temp: float
    air_temp: float
    rain_intensity: float = 0.0
    humidity: float = 0.5
    wind_speed: float = 0.0

    @property
    def is_wet(self) -> bool:
        return self.rain_intensity > 0.2

    @property
    def is_heavy_rain(self) -> bool:
        return self.rain_intensity > 0.6

    @property
    def grip_multiplier(self) -> float:
        return 1.0 - (self.rain_intensity * 0.4)
