from config.constants import TIRE_DATA, FUEL_EFFECT_PER_KG, FUEL_KG_PER_LAP


class OvercutAnalyzer:
    def __init__(self, circuit):
        self.circuit = circuit

    def can_overcut(self, driver_state, target_state, race_state) -> bool:
        if self.circuit.overtaking_difficulty < 0.4:
            return False

        tire = driver_state.current_tire
        if tire.wear > 0.6:
            return False

        if target_state.stint_laps > 2:
            return False

        window = self.estimate_overcut_window(driver_state, laps_to_stay=3)
        return window > 0.5

    def estimate_overcut_window(self, driver_state, laps_to_stay=3) -> float:
        tire = driver_state.current_tire
        compound_data = TIRE_DATA[tire.compound.value]
        deg_rate = compound_data["degradation_rate"]

        # time lost from tire deg over the extra laps
        deg_cost = deg_rate * laps_to_stay * self.circuit.base_lap_time * 0.5

        # time gained from burning off fuel (lighter car)
        fuel_benefit = FUEL_KG_PER_LAP * laps_to_stay * FUEL_EFFECT_PER_KG

        # track position value — harder to overtake = bigger overcut benefit
        position_factor = self.circuit.overtaking_difficulty * 1.5

        return (fuel_benefit + position_factor) - deg_cost
