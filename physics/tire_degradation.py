from config.constants import TIRE_DATA


class TireDegradationModel:

    def __init__(self, circuit):
        self.circuit = circuit
        self.tire_data = TIRE_DATA

    def calculate_wear(self, tire, laps_on_tire, weather) -> float:
        compound_data = self.tire_data[tire.compound.value]
        deg_rate = compound_data["degradation_rate"]
        cliff_lap = compound_data["cliff_lap"]

        # per-lap incremental wear
        wear = deg_rate * (1 + self.circuit.tire_stress * 0.5)

        if weather.is_wet and tire.compound.value in ("soft", "medium", "hard"):
            wear *= 2.5
        elif not weather.is_wet and tire.compound.value in ("intermediate", "wet"):
            wear *= 1.8

        # past the cliff, each additional lap wears much faster
        if laps_on_tire > cliff_lap:
            wear += (laps_on_tire - cliff_lap) * 0.02

        return max(0.0, min(0.15, wear))

    def calculate_grip(self, tire, weather) -> float:
        grip = tire.grip_level()
        grip *= weather.grip_multiplier

        if not weather.is_wet and tire.compound.value in ("intermediate", "wet"):
            grip *= 0.85

        if weather.is_wet and tire.compound.value in ("soft", "medium", "hard"):
            grip *= 0.55

        return max(0.0, min(1.0, grip))
