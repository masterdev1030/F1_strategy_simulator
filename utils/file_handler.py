import json
import csv
import os


def load_json(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)


def save_json(filepath, data):
    ensure_dir(os.path.dirname(filepath))
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


def save_csv(filepath, rows, headers):
    ensure_dir(os.path.dirname(filepath))
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def ensure_dir(path):
    if path:
        os.makedirs(path, exist_ok=True)
