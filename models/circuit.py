from dataclasses import dataclass


@dataclass
class Sector:
    name: str
    base_time: float
    corner_count: int
    has_drs: bool = False


@dataclass
class Circuit:
    name: str
    country: str
    total_laps: int
    sectors: list
    pit_loss_time: float
    tire_stress: float
    overtaking_difficulty: float

    @property
    def base_lap_time(self) -> float:
        return sum(s.base_time for s in self.sectors)

    def drs_zones(self) -> list:
        return [s for s in self.sectors if s.has_drs]
