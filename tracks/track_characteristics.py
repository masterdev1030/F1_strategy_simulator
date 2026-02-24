class TrackCharacteristics:

    def __init__(self, circuit):
        self.circuit = circuit

    def tire_wear_rating(self) -> str:
        stress = self.circuit.tire_stress
        if stress < 0.3:
            return "Low"
        elif stress < 0.6:
            return "Medium"
        return "High"

    def overtaking_rating(self) -> str:
        diff = self.circuit.overtaking_difficulty
        if diff < 0.3:
            return "Easy"
        elif diff < 0.6:
            return "Moderate"
        return "Difficult"

    def drs_zone_count(self) -> int:
        return sum(1 for s in self.circuit.sectors if s.has_drs)

    def recommended_strategy(self) -> str:
        stress = self.circuit.tire_stress
        diff = self.circuit.overtaking_difficulty

        if stress >= 0.6:
            return "2-stop likely"
        if stress < 0.4 and diff >= 0.6:
            return "1-stop, protect track position"
        return "1-stop possible, 2-stop if aggressive"

    def summary(self) -> dict:
        return {
            "tire_wear": self.tire_wear_rating(),
            "overtaking": self.overtaking_rating(),
            "drs_zones": self.drs_zone_count(),
            "strategy": self.recommended_strategy(),
        }
