import os
import json

from models.circuit import Circuit, Sector

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "circuits")
TEAMS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "teams")


def load_circuit(name: str) -> Circuit:
    filepath = os.path.join(DATA_DIR, f"{name.lower()}.json")
    with open(filepath, "r") as f:
        data = json.load(f)

    sectors = [
        Sector(
            name=s["name"],
            base_time=s["base_time"],
            corner_count=s["corner_count"],
            has_drs=s.get("has_drs", False),
        )
        for s in data["sectors"]
    ]

    return Circuit(
        name=data["name"],
        country=data["country"],
        total_laps=data["total_laps"],
        sectors=sectors,
        pit_loss_time=data["pit_loss_time"],
        tire_stress=data["tire_stress"],
        overtaking_difficulty=data["overtaking_difficulty"],
    )


def list_available_circuits() -> list:
    if not os.path.isdir(DATA_DIR):
        return []
    return [
        f.replace(".json", "")
        for f in os.listdir(DATA_DIR)
        if f.endswith(".json")
    ]


def load_grid() -> list:
    from models.driver import Driver
    from models.car import Car
    from models.team import Team

    filepath = os.path.join(TEAMS_DIR, "grid_2024.json")
    with open(filepath, "r") as f:
        data = json.load(f)

    teams = []
    for entry in data:
        car = Car(
            power_unit=entry["car"]["power_unit"],
            aero_efficiency=entry["car"]["aero_efficiency"],
            reliability=entry["car"]["reliability"],
            drag=entry["car"]["drag"],
        )
        drivers = [
            Driver(
                name=d["name"],
                team_name=entry["name"],
                number=d["number"],
                skill=d["skill"],
                consistency=d["consistency"],
                aggression=d["aggression"],
            )
            for d in entry["drivers"]
        ]
        team = Team(name=entry["name"], car=car, pit_crew_time=entry.get("pit_crew_time", 2.5), drivers=drivers)
        teams.append(team)

    return teams
