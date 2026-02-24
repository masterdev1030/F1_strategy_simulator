from config.constants import FUEL_KG_PER_LAP, MAX_FUEL_LOAD, FUEL_EFFECT_PER_KG


class FuelStrategy:
    def __init__(self, circuit):
        self.circuit = circuit

    def calculate_starting_fuel(self, total_laps) -> float:
        needed = FUEL_KG_PER_LAP * total_laps
        return min(needed, MAX_FUEL_LOAD)

    def fuel_adjusted_time(self, base_time, fuel_load) -> float:
        return base_time + fuel_load * FUEL_EFFECT_PER_KG

    def laps_possible(self, fuel_load) -> int:
        return int(fuel_load / FUEL_KG_PER_LAP)
