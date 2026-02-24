import logging
import os
import random
from dataclasses import dataclass, field

from config.constants import (
    DRS_ACTIVATION_GAP,
    FUEL_KG_PER_LAP,
    MAX_FUEL_LOAD,
    PIT_ENTRY_EXIT_LOSS,
)
from config.settings import SimulationConfig
from core.event_manager import EventManager
from core.lap_simulation import LapSimulator
from core.race_state import DriverRaceState, RaceState
from core.safety_car import SafetyCarController
from models.car import Car
from models.circuit import Circuit
from models.driver import Driver
from models.team import Team
from models.tire import Tire, TireCompound
from physics.overtaking import attempt_overtake
from physics.tire_degradation import TireDegradationModel
from strategy.pit_strategy import PitStrategyManager
from telemetry.data_recorder import TelemetryRecorder
from utils.file_handler import load_json
from weather.weather_engine import WeatherEngine

log = logging.getLogger("f1sim")


@dataclass
class RaceResult:
    circuit: Circuit
    classification: list
    total_laps: int
    safety_car_laps: list
    weather_changes: list
    fastest_lap: dict


class RaceEngine:
    def __init__(self, circuit: Circuit, config: SimulationConfig, weather_mode="dry"):
        self.circuit = circuit
        self.config = config
        self.rng = random.Random(config.random_seed) if config.random_seed else random.Random()

        self.lap_simulator = LapSimulator(circuit, self.rng)
        self.event_manager = EventManager(config, self.rng)
        self.sc_controller = SafetyCarController(config, self.rng)
        self.pit_manager = PitStrategyManager(circuit, self.rng)
        self.telemetry = TelemetryRecorder()
        self.tire_model = TireDegradationModel(circuit)
        self.weather_engine = WeatherEngine(weather_mode, self.rng)

        total_laps = config.num_laps_override or circuit.total_laps
        driver_states = self._build_grid()
        self.race_state = RaceState(driver_states, total_laps, self.weather_engine.current)

    def run(self) -> RaceResult:
        log.info(f"Race start: {self.circuit.name} - {self.race_state.total_laps} laps")

        while not self.race_state.is_finished:
            self.race_state.lap += 1
            self._simulate_lap()

        fastest = self._find_fastest_lap()
        winner = min(self.race_state.active_drivers, key=lambda d: d.total_time)
        log.info(f"Race complete. Winner: {winner.driver.name}")

        sorted_drivers = sorted(self.race_state.drivers, key=lambda d: (d.retired, d.position))
        return RaceResult(
            circuit=self.circuit,
            classification=sorted_drivers,
            total_laps=self.race_state.total_laps,
            safety_car_laps=self.race_state.safety_car_laps,
            weather_changes=self.race_state.weather_log,
            fastest_lap=fastest,
        )

    def _simulate_lap(self):
        rs = self.race_state
        lap = rs.lap

        if self.config.enable_weather_changes:
            rs.weather = self.weather_engine.update(lap, rs.total_laps)

        for ds in rs.active_drivers:
            if self.pit_manager.should_pit(ds, rs):
                new_compound = self.pit_manager.get_pit_compound(ds, rs)
                self._do_pit_stop(ds, new_compound)

            lap_time, sectors = self.lap_simulator.calculate_lap_time(
                ds, rs.weather, safety_car=rs.safety_car, vsc=rs.vsc
            )

            ds.total_time += lap_time + ds.penalties
            ds.penalties = 0.0
            ds.lap_times.append(lap_time)
            ds.sector_times.append(sectors)
            ds.stint_laps += 1

            wear = self.tire_model.calculate_wear(
                ds.current_tire, ds.stint_laps, rs.weather
            )
            ds.current_tire.wear = min(1.0, ds.current_tire.wear + wear)
            ds.current_tire.age += 1

            from physics.fuel_effect import FuelModel
            ds.fuel_load = FuelModel().consume_lap(ds.fuel_load)

            self.telemetry.record_lap(
                ds.driver.name, lap, lap_time, sectors,
                ds.current_tire.compound, ds.fuel_load, ds.position
            )

        # overtaking
        if not rs.safety_car:
            for ds in sorted(rs.active_drivers, key=lambda d: d.position):
                ahead = rs.get_driver_ahead(ds)
                if ahead is None:
                    continue
                gap = ds.total_time - ahead.total_time
                if 0 < gap < 2.0:
                    if attempt_overtake(ds, ahead, self.circuit, self.rng):
                        ds.position, ahead.position = ahead.position, ds.position
                        log.info(f"LAP {lap}: {ds.driver.name} overtakes {ahead.driver.name}")

        events = self.event_manager.check_for_events(rs)

        sc_type = self.sc_controller.should_deploy(events, rs)
        if sc_type != "none":
            self.sc_controller.deploy(sc_type, rs)
        self.sc_controller.update(rs)

        rs.update_positions()
        rs.update_gaps()

        # DRS availability
        for ds in rs.active_drivers:
            ahead = rs.get_driver_ahead(ds)
            if ahead and not rs.safety_car and not rs.vsc:
                gap = ds.total_time - ahead.total_time
                ds.drs_available = 0 < gap < DRS_ACTIVATION_GAP
            else:
                ds.drs_available = False

    def _build_grid(self):
        data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "teams")
        grid_path = os.path.join(data_dir, "grid_2024.json")
        grid_data = load_json(grid_path)

        states = []
        position = 1
        fuel_load = min(FUEL_KG_PER_LAP * self.circuit.total_laps, MAX_FUEL_LOAD)

        for team_data in grid_data:
            car = Car(
                power_unit=team_data["car"]["power_unit"],
                aero_efficiency=team_data["car"]["aero_efficiency"],
                reliability=team_data["car"]["reliability"],
                drag=team_data["car"]["drag"],
            )
            drivers_list = []
            for d in team_data["drivers"]:
                driver = Driver(
                    name=d["name"],
                    team_name=team_data["name"],
                    number=d["number"],
                    skill=d["skill"],
                    consistency=d["consistency"],
                    aggression=d["aggression"],
                )
                drivers_list.append(driver)

            team = Team(
                name=team_data["name"],
                car=car,
                pit_crew_time=team_data.get("pit_crew_time", 2.5),
                drivers=drivers_list,
            )

            for driver in drivers_list:
                compound = TireCompound.SOFT if position % 2 == 1 else TireCompound.MEDIUM
                tire = Tire(compound=compound)

                ds = DriverRaceState(
                    driver=driver,
                    team=team,
                    position=position,
                    current_tire=tire,
                    fuel_load=fuel_load,
                )
                states.append(ds)
                position += 1

        return states

    def _do_pit_stop(self, driver_state, new_compound):
        old_compound = driver_state.current_tire.compound.value
        pit_time = PIT_ENTRY_EXIT_LOSS + driver_state.team.pit_crew_time
        driver_state.total_time += pit_time
        driver_state.current_tire = Tire(compound=new_compound)
        driver_state.stint_laps = 0
        driver_state.pit_stops.append({
            "lap": self.race_state.lap,
            "compound_from": old_compound,
            "compound_to": new_compound.value,
            "time_lost": pit_time,
        })
        log.info(
            f"LAP {self.race_state.lap}: {driver_state.driver.name} pits for "
            f"{new_compound.name} ({pit_time:.1f}s lost)"
        )

    def _find_fastest_lap(self):
        best = {"driver": None, "lap": 0, "time": float("inf")}
        for ds in self.race_state.drivers:
            for i, lt in enumerate(ds.lap_times):
                if lt < best["time"]:
                    best = {"driver": ds.driver.name, "lap": i + 1, "time": lt}
        return best
