from dataclasses import dataclass
from enum import Enum

from config.constants import TIRE_DATA


class TireCompound(Enum):
    SOFT = "soft"
    MEDIUM = "medium"
    HARD = "hard"
    INTERMEDIATE = "intermediate"
    WET = "wet"


@dataclass
class Tire:
    compound: TireCompound
    age: int = 0
    wear: float = 0.0

    def grip_level(self) -> float:
        base_grip = TIRE_DATA[self.compound.value]["base_grip"]
        grip = base_grip * (1 - self.wear)
        return max(grip, 0.4)

    def is_dead(self) -> bool:
        return self.wear > 0.9

    def copy(self):
        return Tire(compound=self.compound, age=0, wear=0.0)
