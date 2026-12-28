from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "cars.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} car sale records.")
    prices = [float(r["price"]) for r in rows]
    print(f"Average Pre-Owned Price: INR {sum(prices)/len(prices):,.0f}")
    fuels = {r["fuel_type"] for r in rows}
    print(f"Fuel Types: {', '.join(sorted(fuels))}")

if __name__ == '__main__':
    main()
