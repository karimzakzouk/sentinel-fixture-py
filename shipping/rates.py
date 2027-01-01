ZONE_RATES = {
    "DOMESTIC": 5.0,
    "EXPRESS": 12.0,
}
DEFAULT_RATE = 15.0


def calculate_shipping(weight_kg: float, zone: str) -> float:
    """Calculate shipping cost in USD for a parcel weight and destination zone."""
    if weight_kg <= 0:
        return 0.0
    rate = ZONE_RATES.get(zone, DEFAULT_RATE)
    return round(weight_kg * rate, 2)
