import unittest
import random
from weather.weather_engine import WeatherEngine


class TestWeather(unittest.TestCase):

    def test_dry_mode_stays_dry(self):
        rng = random.Random(42)
        engine = WeatherEngine("dry", rng)
        for lap in range(1, 20):
            w = engine.update(lap, 53)
            self.assertAlmostEqual(w.rain_intensity, 0.0)

    def test_wet_mode_stays_wet(self):
        rng = random.Random(42)
        engine = WeatherEngine("wet", rng)
        w = engine.update(1, 53)
        self.assertGreater(w.rain_intensity, 0.3)

    def test_dynamic_mode_changes(self):
        rng = random.Random(99)
        engine = WeatherEngine("dynamic", rng)
        intensities = []
        for lap in range(1, 100):
            w = engine.update(lap, 100)
            intensities.append(w.rain_intensity)
        self.assertGreater(max(intensities) - min(intensities), 0)


if __name__ == '__main__':
    unittest.main()
