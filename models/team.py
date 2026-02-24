from dataclasses import dataclass, field

from models.car import Car


@dataclass
class Team:
    name: str
    car: Car
    pit_crew_time: float
    drivers: list = field(default_factory=list)

    def add_driver(self, driver):
        self.drivers.append(driver)
