import unittest
from config.settings import SimulationConfig
from core.race_engine import RaceEngine
from tracks.track_loader import load_circuit


class TestRaceEngine(unittest.TestCase):

    def setUp(self):
        self.circuit = load_circuit("monza")
        self.config = SimulationConfig(
            random_seed=42, num_laps_override=5,
            enable_safety_car=False, enable_mechanical_failures=False
        )

    def test_race_completes(self):
        engine = RaceEngine(self.circuit, self.config)
        result = engine.run()
        self.assertEqual(result.total_laps, 5)
        self.assertTrue(len(result.classification) > 0)

    def test_positions_are_unique(self):
        engine = RaceEngine(self.circuit, self.config)
        result = engine.run()
        positions = [d.position for d in result.classification if not d.retired]
        self.assertEqual(len(positions), len(set(positions)))

    def test_has_fastest_lap(self):
        engine = RaceEngine(self.circuit, self.config)
        result = engine.run()
        self.assertIn("driver", result.fastest_lap)
        self.assertIn("time", result.fastest_lap)

    def test_deterministic_with_seed(self):
        cfg = SimulationConfig(
            random_seed=123, num_laps_override=3,
            enable_safety_car=False, enable_mechanical_failures=False
        )
        engine1 = RaceEngine(self.circuit, cfg)
        engine2 = RaceEngine(self.circuit, SimulationConfig(
            random_seed=123, num_laps_override=3,
            enable_safety_car=False, enable_mechanical_failures=False
        ))
        r1 = engine1.run()
        r2 = engine2.run()
        self.assertEqual(
            r1.classification[0].driver.name,
            r2.classification[0].driver.name
        )


if __name__ == '__main__':
    unittest.main()
