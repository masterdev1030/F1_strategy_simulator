import unittest
from physics.tire_degradation import TireDegradationModel
from models.tire import Tire, TireCompound
from models.weather_condition import WeatherCondition
from tracks.track_loader import load_circuit


class TestTireDegradation(unittest.TestCase):

    def setUp(self):
        self.circuit = load_circuit("monza")
        self.model = TireDegradationModel(self.circuit)
        self.dry = WeatherCondition(track_temp=45, air_temp=28, rain_intensity=0)

    def test_soft_degrades_faster_than_hard(self):
        soft = Tire(TireCompound.SOFT)
        hard = Tire(TireCompound.HARD)
        w_soft = self.model.calculate_wear(soft, 10, self.dry)
        w_hard = self.model.calculate_wear(hard, 10, self.dry)
        self.assertGreater(w_soft, w_hard)

    def test_wear_accelerates_past_cliff(self):
        tire = Tire(TireCompound.MEDIUM)
        w_before_cliff = self.model.calculate_wear(tire, 25, self.dry)
        w_after_cliff = self.model.calculate_wear(tire, 35, self.dry)
        self.assertGreater(w_after_cliff, w_before_cliff)

    def test_grip_decreases_in_rain_on_slicks(self):
        tire = Tire(TireCompound.SOFT)
        rain = WeatherCondition(track_temp=30, air_temp=18, rain_intensity=0.7)
        grip_dry = self.model.calculate_grip(tire, self.dry)
        grip_wet = self.model.calculate_grip(tire, rain)
        self.assertGreater(grip_dry, grip_wet)


if __name__ == '__main__':
    unittest.main()
