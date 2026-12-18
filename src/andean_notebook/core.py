"""Andean grains and tubers: water, altitude-adjusted time, yield (core)."""
import math

# water_ml per g, base cook min, cooked yield factor, protein g/100g, recommended soak h
ITEMS = {
    "quinoa": (1.8, 15, 2.8, 14.1, 0),
    "canihua": (1.8, 18, 2.7, 13.5, 0),
    "amaranth": (2.2, 20, 2.6, 13.6, 2),
    "native_potato": (3.0, 25, 0.95, 2.0, 0),
    "oca": (3.0, 20, 0.95, 1.0, 0),
    "mashua": (3.0, 18, 0.95, 1.5, 0),
}
DEMO = {"ingredient": "quinoa", "amount_g": 200, "altitude_m": 2500, "soak_hours": 0}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    ingredient = str(data.get("ingredient", ""))
    amount = float(data.get("amount_g", 0))
    altitude = float(data.get("altitude_m", 0))
    soak = float(data.get("soak_hours", 0))
    if ingredient not in ITEMS:
        raise ValueError("unknown ingredient: " + ingredient)
    if amount <= 0 or amount > 10000:
        raise ValueError("amount_g must be in (0, 10000]")
    if altitude < 0 or altitude > 5000:
        raise ValueError("altitude_m must be in [0, 5000]")
    if soak < 0 or soak > 48:
        raise ValueError("soak_hours must be in [0, 48]")
    water_per_g, base_cook, yield_factor, protein100, soak_rec = ITEMS[ingredient]
    boiling = round(100 - altitude / 285, 1)          # ~1 C lower per 285 m
    cook = round(base_cook * (1 + altitude / 10000), 1)
    cooked = round(amount * yield_factor, 1)
    warnings = []
    if ingredient in ("quinoa", "canihua"):
        warnings.append("rinse_saponin")
    if ingredient == "native_potato":
        warnings.append("green_potato")
    if ingredient == "oca":
        warnings.append("oca_sun")
    if ingredient == "mashua":
        warnings.append("mashua_pungent")
    if altitude > 1500:
        warnings.append("altitude")
    if soak < soak_rec:
        warnings.append("short_soak")
    return {"ingredient": ingredient, "amount_g": amount,
            "water_ml": round(amount * water_per_g, 1), "cook_min": cook,
            "boiling_c": boiling, "cooked_g": cooked,
            "portions": max(1, math.floor(cooked / 150)),
            "protein_g": round(amount * protein100 / 100, 1),
            "recommended_soak_hours": soak_rec, "warnings": warnings}
