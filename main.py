import argparse
import sys

from config.logging_config import setup_logging
from config.settings import SimulationConfig
from core.race_engine import RaceEngine
from reports.race_report import print_race_classification
from tracks.track_loader import load_circuit


def main():
    parser = argparse.ArgumentParser(description="F1 Race Strategy Simulator")
    parser.add_argument("--circuit", default="monza", help="Circuit name (default: monza)")
    parser.add_argument("--laps", type=int, default=None, help="Override number of laps")
    parser.add_argument("--weather", choices=["dry", "wet", "dynamic"], default="dry")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for reproducibility")
    parser.add_argument("--no-plot", action="store_true", help="Skip generating plots")
    parser.add_argument("--export", action="store_true", help="Export results to CSV")
    args = parser.parse_args()

    logger = setup_logging()

    config = SimulationConfig(
        random_seed=args.seed,
        num_laps_override=args.laps,
        enable_weather_changes=(args.weather == "dynamic"),
    )

    circuit = load_circuit(args.circuit)
    weather_mode = args.weather

    engine = RaceEngine(circuit, config, weather_mode=weather_mode)
    result = engine.run()

    print_race_classification(result)

    if args.export:
        from reports.csv_exporter import export_results
        export_results(result, config.output_dir)
        logger.info(f"Results exported to {config.output_dir}/")

    if not args.no_plot:
        try:
            from visualization.race_chart import plot_position_changes
            from visualization.lap_time_plot import plot_lap_times
            plot_position_changes(result)
            plot_lap_times(result)
        except ImportError:
            logger.warning("matplotlib not installed, skipping plots")
        except Exception as e:
            logger.warning(f"Could not generate plots: {e}")


if __name__ == "__main__":
    main()
