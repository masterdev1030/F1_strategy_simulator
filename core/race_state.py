from dataclasses import dataclass, field

from models.driver import Driver
from models.team import Team
from models.tire import Tire


@dataclass
class DriverRaceState:
    driver: Driver
    team: Team
    position: int
    current_tire: Tire
    fuel_load: float
    total_time: float = 0.0
    lap_times: list = field(default_factory=list)
    sector_times: list = field(default_factory=list)
    pit_stops: list = field(default_factory=list)
    retired: bool = False
    gap_to_leader: float = 0.0
    drs_available: bool = False
    stint_laps: int = 0
    penalties: float = 0.0


class RaceState:
    def __init__(self, driver_states, total_laps, weather):
        self.lap = 0
        self.total_laps = total_laps
        self.drivers = driver_states
        self.safety_car = False
        self.vsc = False
        self.weather = weather
        self.retired_drivers = []
        self.safety_car_laps = []
        self.weather_log = []

    @property
    def is_finished(self):
        return self.lap >= self.total_laps

    @property
    def active_drivers(self):
        return [d for d in self.drivers if not d.retired]

    def get_driver_ahead(self, driver_state):
        target_pos = driver_state.position - 1
        if target_pos < 1:
            return None
        for d in self.drivers:
            if d.position == target_pos and not d.retired:
                return d
        return None

    def update_positions(self):
        active = [d for d in self.drivers if not d.retired]
        active.sort(key=lambda d: d.total_time)
        for i, d in enumerate(active):
            d.position = i + 1

    def update_gaps(self):
        active = self.active_drivers
        if not active:
            return
        leader_time = min(d.total_time for d in active)
        for d in active:
            d.gap_to_leader = d.total_time - leader_time
