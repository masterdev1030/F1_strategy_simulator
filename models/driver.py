from dataclasses import dataclass


@dataclass
class Driver:
    name: str
    team_name: str
    number: int
    skill: float
    consistency: float
    aggression: float
