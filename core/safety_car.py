import logging

from config.constants import SAFETY_CAR_CHANCE_PER_LAP

log = logging.getLogger("f1sim")


class SafetyCarController:
    def __init__(self, config, rng):
        self.config = config
        self.rng = rng
        self._sc_laps_remaining = 0
        self._cooldown = 0

    def should_deploy(self, events, race_state):
        if race_state.safety_car or race_state.vsc:
            return "none"
        if self._cooldown > 0:
            return "none"
        if not self.config.enable_safety_car:
            return "none"

        # late-race safety cars are less likely
        race_progress = race_state.lap / race_state.total_laps
        if race_progress > 0.95:
            return "none"

        chance = SAFETY_CAR_CHANCE_PER_LAP
        if any(e["type"] == "mechanical_failure" for e in events):
            chance += 0.15

        if self.rng.random() < chance:
            return self.rng.choice(["full", "vsc"])

        return "none"

    def update(self, race_state):
        if race_state.safety_car or race_state.vsc:
            self._sc_laps_remaining -= 1
            if self._sc_laps_remaining <= 0:
                log.info(f"LAP {race_state.lap}: Safety car / VSC ending")
                race_state.safety_car = False
                race_state.vsc = False
                self._cooldown = 5
            return

        if self._cooldown > 0:
            self._cooldown -= 1

    def deploy(self, sc_type, race_state):
        if sc_type == "full":
            race_state.safety_car = True
            self._sc_laps_remaining = self.rng.randint(2, 5)
            race_state.safety_car_laps.append(race_state.lap)
            log.info(f"LAP {race_state.lap}: SAFETY CAR deployed for {self._sc_laps_remaining} laps")
            self._bunch_up_field(race_state)
        elif sc_type == "vsc":
            race_state.vsc = True
            self._sc_laps_remaining = self.rng.randint(1, 3)
            race_state.safety_car_laps.append(race_state.lap)
            log.info(f"LAP {race_state.lap}: VIRTUAL SAFETY CAR for {self._sc_laps_remaining} laps")

    def _bunch_up_field(self, race_state):
        active = sorted(race_state.active_drivers, key=lambda d: d.total_time)
        if len(active) < 2:
            return
        leader_time = active[0].total_time
        for i, d in enumerate(active):
            gap = self.rng.uniform(0.5, 1.5) * i
            d.total_time = leader_time + gap
