"""Concentration-unit conversion helpers for CRISP input normalization."""

import math


BASE_CONCENTRATION_UNITS = {
    "soil": "mg/kg",
    "water": "mg/L",
    "air": "mg/m³",
}

CONCENTRATION_UNITS = {
    "soil": {"mg/kg": 1.0, "µg/kg": 0.001, "ppm (mass)": 1.0},
    "water": {"mg/L": 1.0, "µg/L": 0.001, "ppm (dilute water)": 1.0},
    "air": {"mg/m³": 1.0, "µg/m³": 0.001},
}


def concentration_factor(medium: str, unit: str) -> float:
    try:
        return CONCENTRATION_UNITS[medium][unit]
    except KeyError as exc:
        raise ValueError(f"Unsupported concentration unit {unit!r} for {medium!r}.") from exc


def to_base_concentration(value, medium: str, unit: str):
    """Convert a non-negative reported value to CRISP's calculation unit."""
    if value is None:
        return None
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise ValueError("Concentration values must be finite and non-negative.")
    return number * concentration_factor(medium, unit)


def from_base_concentration(value, medium: str, unit: str):
    """Convert CRISP's base unit value back to the selected display unit."""
    if value is None:
        return None
    return float(value) / concentration_factor(medium, unit)
