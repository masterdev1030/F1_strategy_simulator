from config.constants import TIRE_DATA


class UndercutAnalyzer:
    def __init__(self, circuit):
        self.circuit = circuit

    def can_undercut(self, driver_state, target_state, race_state) -> bool:
        gap = target_state.total_time - driver_state.total_time
        if gap < 0 or gap > 3.0:
            return False

        target_wear = target_state.current_tire.wear
        if target_wear < 0.4:
            return False

        pit_loss = self.circuit.pit_loss_time
        fresh_gain = self.estimate_undercut_gain(
            target_wear, driver_state.current_tire.compound, self.circuit
        )
        return fresh_gain > pit_loss * 0.3

    def estimate_undercut_gain(self, old_tire_wear, new_compound, circuit) -> float:
        new_grip = TIRE_DATA[new_compound.value]["base_grip"]
        worn_grip = new_grip * (1 - old_tire_wear)
        grip_delta = new_grip - worn_grip

        # ~0.3s per 0.1 grip advantage, over 2-3 laps
        per_lap_gain = grip_delta * 3.0
        return per_lap_gain * 2.5
