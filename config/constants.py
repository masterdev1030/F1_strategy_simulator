import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"

def _load_json(path):
    with open(path) as f:
        return json.load(f)

TIRE_DATA = _load_json(DATA_DIR / "tires" / "compounds.json")

MIN_PIT_STOPS = 1
FUEL_KG_PER_LAP = 1.74
MAX_FUEL_LOAD = 110.0
FUEL_EFFECT_PER_KG = 0.035
DRS_TIME_GAIN = 0.3
DRS_ACTIVATION_GAP = 1.0
SAFETY_CAR_PACE_FACTOR = 1.4
VSC_PACE_FACTOR = 1.15
PIT_ENTRY_EXIT_LOSS = 20.0
MECHANICAL_FAILURE_CHANCE = 0.002
SAFETY_CAR_CHANCE_PER_LAP = 0.03
SPEED_SPREAD = 0.15
