import unittest
import random
from strategy.pit_strategy import PitStrategyManager
from core.race_state import DriverRaceState, RaceState
from models.driver import Driver
from models.car import Car
from models.team import Team
from models.tire import Tire, TireCompound
from models.weather_condition import WeatherCondition
from tracks.track_loader import load_circuit


class TestPitStrategy(unittest.TestCase):

    def setUp(self):
        self.circuit = load_circuit("monza")
        self.rng = random.Random(42)
        self.manager = PitStrategyManager(self.circuit, self.rng)
        self.weather = WeatherCondition(track_temp=45, air_temp=28)

    def _make_driver_state(self, tire_wear=0.0, stint_laps=0, pit_count=0):
        driver = Driver("Test", "TestTeam", 99, 0.85, 0.85, 0.5)
        car = Car(0.85, 0.85, 0.9, 0.5)
        team = Team("TestTeam", car, 2.5)
        tire = Tire(TireCompound.MEDIUM, age=stint_laps, wear=tire_wear)
        ds = DriverRaceState(
            driver=driver, team=team, position=1,
            current_tire=tire, fuel_load=50.0, stint_laps=stint_laps
        )
        ds.pit_stops = [{}] * pit_count
        return ds

    def test_pit_on_dead_tire(self):
        ds = self._make_driver_state(tire_wear=0.95, stint_laps=30)
        rs = RaceState([ds], 53, self.weather)
        rs.lap = 30
        self.assertTrue(self.manager.should_pit(ds, rs))

    def test_no_pit_near_end_if_already_stopped(self):
        ds = self._make_driver_state(tire_wear=0.3, stint_laps=10, pit_count=1)
        rs = RaceState([ds], 53, self.weather)
        rs.lap = 50
        self.assertFalse(self.manager.should_pit(ds, rs))


if __name__ == '__main__':
    unittest.main()
