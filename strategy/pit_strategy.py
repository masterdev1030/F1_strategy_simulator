from models.tire import TireCompound
from config.constants import TIRE_DATA, MIN_PIT_STOPS


class PitStrategyManager:
    def __init__(self, circuit, rng):
        self.circuit = circuit
        self.rng = rng
        self.min_stops = MIN_PIT_STOPS

    def should_pit(self, driver_state, race_state) -> bool:
        tire = driver_state.current_tire
        laps_remaining = race_state.total_laps - race_state.lap

        if tire.is_dead():
            return True

        if laps_remaining < 5 and len(driver_state.pit_stops) >= 1:
            return False

        mandatory_window = max(5, race_state.total_laps // 4)
        if len(driver_state.pit_stops) < self.min_stops and laps_remaining < mandatory_window:
            return True

        compound_data = TIRE_DATA[tire.compound.value]
        cliff_lap = compound_data["cliff_lap"]
        if tire.age >= cliff_lap - 2:
            return True

        weather = race_state.weather
        on_dry = tire.compound in (TireCompound.SOFT, TireCompound.MEDIUM, TireCompound.HARD)
        on_wet = tire.compound in (TireCompound.INTERMEDIATE, TireCompound.WET)

        if weather.is_wet and on_dry:
            return True
        if not weather.is_wet and on_wet:
            return True

        return False

    def get_pit_compound(self, driver_state, race_state) -> TireCompound:
        laps_remaining = race_state.total_laps - race_state.lap
        weather = race_state.weather
        current = driver_state.current_tire.compound

        if weather.rain_intensity > 0.3:
            if weather.is_heavy_rain:
                return TireCompound.WET
            return TireCompound.INTERMEDIATE

        if laps_remaining < 15:
            pick = TireCompound.SOFT
        elif laps_remaining < 30:
            pick = TireCompound.MEDIUM
        else:
            pick = TireCompound.HARD

        # avoid same compound if there's a better option
        if pick == current and pick != TireCompound.MEDIUM:
            pick = TireCompound.MEDIUM

        return pick
