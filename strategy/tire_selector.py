from models.tire import TireCompound


class TireSelector:
    def __init__(self, circuit):
        self.circuit = circuit

    def best_starting_compound(self, total_laps) -> TireCompound:
        if total_laps < 25:
            return TireCompound.SOFT
        if total_laps < 40 or self.circuit.tire_stress < 0.5:
            return TireCompound.MEDIUM
        return TireCompound.HARD

    def optimal_stints(self, total_laps, weather_forecast=None) -> list:
        stress = self.circuit.tire_stress

        if weather_forecast and weather_forecast.is_wet:
            split = int(total_laps * 0.55)
            return [
                (TireCompound.INTERMEDIATE, split),
                (TireCompound.INTERMEDIATE, total_laps - split),
            ]

        if stress > 0.65 or total_laps > 55:
            # two-stop
            first = int(total_laps * 0.30)
            second = int(total_laps * 0.35)
            third = total_laps - first - second
            return [
                (TireCompound.SOFT, first),
                (TireCompound.MEDIUM, second),
                (TireCompound.HARD, third),
            ]

        # one-stop
        first = int(total_laps * 0.6)
        second = total_laps - first
        if stress > 0.45:
            return [
                (TireCompound.MEDIUM, first),
                (TireCompound.HARD, second),
            ]
        return [
            (TireCompound.HARD, first),
            (TireCompound.MEDIUM, second),
        ]
