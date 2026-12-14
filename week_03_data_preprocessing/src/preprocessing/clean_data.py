from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "cars.csv")
    cleaned = []
    for r in raw:
        year = max(2000, min(2026, int(r["year"])))
        km = max(0.0, float(r["km_driven"]))
        fuel = r["fuel_type"].strip().title()
        trans = r["transmission"].strip().title()
        tier = r["brand_tier"].strip().title()
        price = max(50000.0, float(r["price"]))

        cleaned.append({
            "car_id": r["car_id"].strip(),
            "make_model": r["make_model"].strip(),
            "year": str(year),
            "km_driven": f"{km:.0f}",
            "fuel_type": fuel,
            "transmission": trans,
            "brand_tier": tier,
            "price": f"{price:.0f}"
        })
    write_csv(BASE / "data" / "processed" / "cars_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/cars_clean.csv")

if __name__ == "__main__":
    clean_data()
