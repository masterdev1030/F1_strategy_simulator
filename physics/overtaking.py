class OvertakingModel:

    def __init__(self, circuit, rng):
        self.circuit = circuit
        self.rng = rng

    def attempt_overtake(self, attacker, defender, weather) -> bool:
        prob = 0.1

        skill_diff = attacker.driver.skill - defender.driver.skill
        prob += skill_diff * 0.05

        prob += attacker.driver.aggression * 0.1

        # tire advantage
        att_grip = attacker.current_tire.grip_level()
        def_grip = defender.current_tire.grip_level()
        if att_grip > def_grip:
            prob += (att_grip - def_grip) * 0.3

        power_diff = attacker.team.car.power_unit - defender.team.car.power_unit
        prob += power_diff * 0.02

        if attacker.drs_available:
            prob += 0.2

        # easier circuits = more overtakes
        prob += (1 - self.circuit.overtaking_difficulty) * 0.15

        # wet conditions = more chaos = more overtakes
        if weather and weather.is_wet:
            prob += 0.08

        prob = max(0.02, min(0.6, prob))
        return self.rng.random() < prob


def attempt_overtake(attacker, defender, circuit, rng) -> bool:
    return OvertakingModel(circuit, rng).attempt_overtake(attacker, defender, None)
