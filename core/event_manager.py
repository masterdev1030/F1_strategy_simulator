import logging

from config.constants import MECHANICAL_FAILURE_CHANCE

log = logging.getLogger("f1sim")


class EventManager:
    def __init__(self, config, rng):
        self.config = config
        self.rng = rng

    def check_for_events(self, race_state):
        events = []
        if not self.config.enable_mechanical_failures:
            return events

        for ds in race_state.active_drivers:
            if self._check_mechanical_failure(ds):
                ds.retired = True
                race_state.retired_drivers.append(ds)
                event = {
                    "type": "mechanical_failure",
                    "lap": race_state.lap,
                    "driver": ds.driver.name,
                    "team": ds.team.name,
                }
                events.append(event)
                log.warning(f"LAP {race_state.lap}: {ds.driver.name} retires (mechanical failure)")

        return events

    def _check_mechanical_failure(self, driver_state):
        reliability = driver_state.team.car.reliability
        chance = MECHANICAL_FAILURE_CHANCE * (2 - reliability)
        return self.rng.random() < chance
