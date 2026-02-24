from config.constants import DRS_TIME_GAIN


DRS_ACTIVATION_GAP = 1.0


class DRSModel:

    def __init__(self):
        self.time_gain_base = DRS_TIME_GAIN
        self.activation_gap = DRS_ACTIVATION_GAP

    def is_available(self, driver_state, race_state) -> bool:
        if getattr(race_state, 'safety_car', False) or getattr(race_state, 'vsc', False):
            return False
        if getattr(race_state, 'current_lap', 0) < 3:
            return False
        if driver_state.gap_to_leader is None:
            return False
        # need to be within activation gap of car ahead
        gap_ahead = getattr(driver_state, 'gap_to_car_ahead', None)
        if gap_ahead is None or gap_ahead > self.activation_gap:
            return False
        return True

    def time_gain(self, sector, car) -> float:
        if not sector.has_drs:
            return 0.0
        # lower drag cars benefit less — they're already quick on straights
        return self.time_gain_base * (0.7 + car.drag * 0.6)


def drs_time_gain(sector, car) -> float:
    return DRSModel().time_gain(sector, car)
