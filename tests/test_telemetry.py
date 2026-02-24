import unittest
from telemetry.data_recorder import TelemetryRecorder
from telemetry.lap_times import LapTimeAnalyzer


class TestTelemetry(unittest.TestCase):

    def setUp(self):
        self.rec = TelemetryRecorder()
        for i in range(1, 11):
            self.rec.record_lap(
                "VER", i, 80.0 + i * 0.1,
                [26.5, 27.0, 26.5 + i * 0.1], "medium", 100 - i * 1.7, 1
            )
        for i in range(1, 11):
            self.rec.record_lap(
                "HAM", i, 80.5 + i * 0.12,
                [26.7, 27.2, 26.6 + i * 0.12], "soft", 100 - i * 1.7, 2
            )

    def test_record_and_retrieve(self):
        data = self.rec.get_driver_data("VER")
        self.assertEqual(len(data), 10)

    def test_fastest_lap(self):
        analyzer = LapTimeAnalyzer(self.rec)
        fastest = analyzer.fastest_lap("VER")
        self.assertIsNotNone(fastest)
        self.assertEqual(fastest["lap"], 1)

    def test_average_lap_time(self):
        analyzer = LapTimeAnalyzer(self.rec)
        avg = analyzer.average_lap_time("VER")
        self.assertGreater(avg, 80.0)
        self.assertLess(avg, 82.0)

    def test_all_drivers(self):
        drivers = self.rec.get_all_drivers()
        self.assertIn("VER", drivers)
        self.assertIn("HAM", drivers)


if __name__ == '__main__':
    unittest.main()
