class AeroModel:

    def __init__(self):
        pass

    def dirty_air_effect(self, gap_to_car_ahead) -> float:
        if gap_to_car_ahead is None or gap_to_car_ahead > 3.0:
            return 0.0
        return max(0.0, 0.6 * (1 - gap_to_car_ahead / 3.0))

    def slipstream_effect(self, gap_to_car_ahead) -> float:
        if gap_to_car_ahead is None:
            return 0.0
        if gap_to_car_ahead < 0.5 or gap_to_car_ahead > 2.0:
            return 0.0
        return max(0.0, 0.15 * (1 - abs(gap_to_car_ahead - 1.0) / 1.0))


def dirty_air_effect(gap) -> float:
    return AeroModel().dirty_air_effect(gap)


def slipstream_effect(gap) -> float:
    return AeroModel().slipstream_effect(gap)
