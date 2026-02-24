# F1 Race Strategy Simulator

Simulates Formula 1 races with realistic tire degradation, pit strategy, fuel effects, weather changes, and safety car periods.

## Quick Start

```
pip install -r requirements.txt
python main.py --circuit monza --laps 53
```

## CLI Options

| Flag | Description |
|------|-------------|
| `--circuit` | Circuit name (monza, silverstone, spa) |
| `--laps` | Override lap count |
| `--weather` | dry, wet, or dynamic |
| `--seed` | Random seed for reproducibility |
| `--no-plot` | Skip matplotlib charts |
| `--export` | Export results to CSV |

## Examples

```
python main.py --circuit spa --weather dynamic --seed 42
python main.py --circuit silverstone --laps 20 --export --no-plot
```

## Running Tests

```
python -m unittest discover tests
```

## Project Structure

```
config/      - Settings and constants
core/        - Race engine and state management
models/      - Data models (Driver, Car, Team, Tire, Circuit)
strategy/    - Pit stop strategy logic
physics/     - Tire degradation and fuel models
telemetry/   - Lap data recording and analysis
weather/     - Weather simulation
tracks/      - Circuit data and loading
visualization/ - Matplotlib race charts
reports/     - Race reports and CSV export
utils/       - Helpers (time formatting, file I/O, math)
tests/       - Unit tests
data/        - Circuit and team JSON data
```
