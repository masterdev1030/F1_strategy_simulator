from dataclasses import dataclass
from typing import Optional


@dataclass
class SimulationConfig:
    random_seed: Optional[int] = None
    num_laps_override: Optional[int] = None
    enable_safety_car: bool = True
    enable_weather_changes: bool = False
    enable_mechanical_failures: bool = True
    output_dir: str = "output"
