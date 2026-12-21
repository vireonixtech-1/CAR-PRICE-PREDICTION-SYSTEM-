from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv

BASE = Path(__file__).resolve().parents[2]

def main():
    rows = read_csv(BASE / "data" / "processed" / "cars_clean.csv")
    prices = [float(r["price"]) for r in rows]
    kms = [float(r["km_driven"]) for r in rows]

    print("=== AUTOMOBILE RESALE MARKET ANALYSIS ===")
    print(f"Vehicles Evaluated: {len(rows)}")
    print(f"Mean Resale Price : INR {sum(prices)/len(prices):,.0f}")
    print(f"Mean Distance     : {sum(kms)/len(kms):,.0f} km")
    print(f"Highest Valuation : INR {max(prices):,.0f}")

if __name__ == "__main__":
    main()
