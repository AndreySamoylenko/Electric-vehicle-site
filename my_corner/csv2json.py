import csv
import json

# usage
# python csv2json.py

def convert(value):
    """Числа превращает в числа, остальное оставляет строкой."""
    for number_type in (int, float):
        try:
            return number_type(value)
        except ValueError:
            pass
    return value


with open("data.csv", encoding="utf-8-sig", newline="") as f:
    delimiter = ";" if ";" in f.readline() else ","
    f.seek(0)
    rows = [
        {key: convert(value) for key, value in row.items()}
        for row in csv.DictReader(f, delimiter=delimiter)
    ]

with open("../src/data/data.json", "w", encoding="utf-8") as f:
    json.dump({"vehicles": rows}, f, ensure_ascii=False, indent=2)