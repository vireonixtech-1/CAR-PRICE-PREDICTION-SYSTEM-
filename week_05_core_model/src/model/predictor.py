from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))

TIER_BASE = {"Budget": 600000, "Midrange": 1500000, "Luxury": 4500000}
FUEL_MULT = {"Diesel": 1.08, "Petrol": 1.0, "Electric": 1.15, "Cng": 0.95}

def predict_car_price(year: int, km_driven: float, fuel: str, transmission: str, tier: str):
    age = max(0, 2026 - year)
    base = TIER_BASE.get(tier.title(), 1200000)

    # 8% annual compound depreciation + km wear penalty
    deprec_rate = min(0.75, (age * 0.085) + (km_driven / 300000 * 0.20))
    val = base * (1.0 - deprec_rate)

    val *= FUEL_MULT.get(fuel.title(), 1.0)
    if transmission.title() == "Automatic":
        val += 60000 # Automatic transmission premium

    estimated = max(80000, round(val, -3))

    return {
        "predicted_price": estimated,
        "formatted_price": f"INR {estimated:,.0f}",
        "vehicle_age_years": age,
        "valuation_class": tier.title()
    }

def main():
    print("=== Used Car Valuation CLI ===")
    year = int(input("Manufacturing Year (e.g. 2020): ") or 2020)
    km = float(input("Odometer Kilometers (e.g. 45000): ") or 45000)
    fuel = input("Fuel Type (Petrol / Diesel / Electric): ") or "Diesel"
    trans = input("Transmission (Manual / Automatic): ") or "Automatic"
    tier = input("Brand Tier (Budget / Midrange / Luxury): ") or "Midrange"

    res = predict_car_price(year, km, fuel, trans, tier)
    print(f"\nEstimated Market Value: {res['formatted_price']}")
    print(f"Vehicle Age: {res['vehicle_age_years']} years")

if __name__ == "__main__":
    main()
