from models.tire import TireCompound


def validate_compound(name: str) -> bool:
    try:
        TireCompound(name.lower())
        return True
    except ValueError:
        return False


def validate_circuit_data(data: dict) -> bool:
    required = ["name", "country", "total_laps", "sectors", "pit_loss_time"]
    return all(k in data for k in required)


def validate_driver_data(data: dict) -> bool:
    required = ["name", "number", "skill", "consistency", "aggression"]
    if not all(k in data for k in required):
        return False
    for field in ["skill", "consistency", "aggression"]:
        if not 0 <= data[field] <= 1:
            return False
    return True
