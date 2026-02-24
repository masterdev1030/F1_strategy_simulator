import logging

from config.constants import (
    SAFETY_CAR_PACE_FACTOR,
    VSC_PACE_FACTOR,
    SPEED_SPREAD,
)
from models.tire import TireCompound
from physics.fuel_effect import FuelModel

log = logging.getLogger("f1sim")


class LapSimulator:
    def __init__(self, circuit, rng):
        self.circuit = circuit
        self.rng = rng
        self.fuel_model = FuelModel()

    def calculate_lap_time(self, driver_state, weather, safety_car=False, vsc=False):
        base = self.circuit.base_lap_time

        if safety_car:
            sc_time = base * SAFETY_CAR_PACE_FACTOR
            variation = self.rng.gauss(0, 0.1)
            sector_count = len(self.circuit.sectors)
            per_sector = (sc_time + variation) / sector_count
            sectors = [per_sector] * sector_count
            return sc_time + variation, sectors

        if vsc:
            vsc_time = base * VSC_PACE_FACTOR
            variation = self.rng.gauss(0, 0.15)
            sector_count = len(self.circuit.sectors)
            per_sector = (vsc_time + variation) / sector_count
            sectors = [per_sector] * sector_count
            return vsc_time + variation, sectors

        skill = driver_state.driver.skill
        consistency = driver_state.driver.consistency
        grip = driver_state.current_tire.grip_level()

        sector_times = []
        for sector in self.circuit.sectors:
            t = sector.base_time

            # driver skill
            t *= (1 - (skill - 0.5) * SPEED_SPREAD)

            # tire grip
            t *= (1 + (1 - grip) * 0.8)

            # fuel
            t += self.fuel_model.lap_time_delta(driver_state.fuel_load)

            # weather on wrong tires
            t += self._weather_penalty(driver_state.current_tire, weather) * (t / base)

            # consistency jitter
            jitter_scale = (1 - consistency) * 0.3
            t += self.rng.gauss(0, jitter_scale)

            # baseline noise
            t += self.rng.gauss(0, 0.05)

            sector_times.append(max(t, sector.base_time * 0.9))

        return sum(sector_times), sector_times

    def _weather_penalty(self, tire, weather):
        compound = tire.compound
        dry_compounds = {TireCompound.SOFT, TireCompound.MEDIUM, TireCompound.HARD}

        if weather.rain_intensity > 0.3 and compound in dry_compounds:
            return weather.rain_intensity * 8.0

        if weather.rain_intensity < 0.1 and compound in {TireCompound.WET, TireCompound.INTERMEDIATE}:
            return 1.5

        return 0.0
