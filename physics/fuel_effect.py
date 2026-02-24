from config.constants import FUEL_KG_PER_LAP, FUEL_EFFECT_PER_KG


class FuelModel:

    def __init__(self):
        self.fuel_per_lap = FUEL_KG_PER_LAP
        self.fuel_effect_per_kg = FUEL_EFFECT_PER_KG

    def lap_time_delta(self, fuel_load) -> float:
        return fuel_load * self.fuel_effect_per_kg

    def consume_lap(self, current_fuel) -> float:
        return max(0.0, current_fuel - self.fuel_per_lap)

    def fuel_weight_at_lap(self, starting_fuel, lap) -> float:
        return max(0.0, starting_fuel - self.fuel_per_lap * lap)
