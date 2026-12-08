"""CPCB/data.gov.in adapter for Module 1 ambient-air context.

The data.gov.in resource is titled Real-time AQI. Rows with explicit
concentration units can be standardized; unitless/index rows remain separate
and are never presented as inhalation concentrations.
"""
from __future__ import annotations

import json
import os
import socket
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import streamlit as st

RESOURCE_ID = "3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"
API_URL = f"https://api.data.gov.in/resource/{RESOURCE_ID}"
SNAPSHOT_CACHE_PATH = Path(__file__).with_name("cpcb_station_snapshot.json")
REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-IN,en;q=0.9",
    "Referer": "https://airquality.cpcb.gov.in/",
}

INDIAN_STATES = [
    "Andaman and Nicobar Islands", "Andhra Pradesh", "Arunachal Pradesh",
    "Assam", "Bihar", "Chandigarh", "Chhattisgarh", "Dadra and Nagar Haveli",
    "Daman and Diu", "Delhi", "Goa", "Gujarat", "Haryana", "Himachal Pradesh",
    "Jammu and Kashmir", "Jharkhand", "Karnataka", "Kerala", "Ladakh",
    "Lakshadweep", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya",
    "Mizoram", "Nagaland", "Odisha", "Puducherry", "Punjab", "Rajasthan",
    "Sikkim", "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh",
    "Uttarakhand", "West Bengal",
]

POLLUTANT_ALIASES = {
    "PM2.5": "PM2.5", "PM 2.5": "PM2.5", "PM10": "PM10",
    "NO2": "NO2", "SO2": "SO2", "CO": "CO", "OZONE": "O3",
    "O3": "O3", "BENZENE": "Benzene",
}
POLLUTANT_REFERENCE_UNITS = {
    "PM2.5": "µg/m³", "PM10": "µg/m³", "NO2": "µg/m³", "SO2": "µg/m³",
    "O3": "µg/m³", "NH3": "µg/m³", "Benzene": "µg/m³", "CO": "mg/m³",
}
UG_M3_UNITS = {"ug/m3", "microgram/m3", "micrograms/m3", "ug/m^3"}
MG_M3_UNITS = {"mg/m3", "milligram/m3", "milligrams/m3", "mg/m^3"}


def get_api_key() -> str:
    try:
        key = st.secrets.get("DATA_GOV_IN_API_KEY", "")
        if not key:
            for section in ("auth", "default"):
                values = st.secrets.get(section, {})
                if hasattr(values, "get"):
                    key = values.get("DATA_GOV_IN_API_KEY", "")
                    if key:
                        break
        return str(key or os.getenv("DATA_GOV_IN_API_KEY", "")).strip()
    except Exception:
        return os.getenv("DATA_GOV_IN_API_KEY", "").strip()


def _unit(raw: object) -> str:
    return (
        str(raw or "").strip().lower().replace("µ", "u")
        .replace("μ", "u").replace("³", "3").replace("²", "^2")
    )


def reference_unit_for(pollutant: object) -> str:
    """Return CPCB's standard parameter unit as a reference, not API metadata."""
    raw_name = str(pollutant or "").strip()
    normalized = POLLUTANT_ALIASES.get(raw_name.upper(), raw_name)
    return POLLUTANT_REFERENCE_UNITS.get(normalized, "Not listed")


def _state_filter_value(state: str) -> str:
    # OGD examples encode multiword state values with underscores.
    return state.strip().replace(" ", "_")


def _read_snapshot(state: str, city: str) -> dict | None:
    try:
        payload = json.loads(SNAPSHOT_CACHE_PATH.read_text(encoding="utf-8"))
        if (payload.get("state", "").casefold() == state.casefold()
                and payload.get("city", "").casefold() == city.casefold()
                and payload.get("records")):
            return payload
    except (OSError, ValueError, TypeError):
        pass
    return None


def _write_snapshot(state: str, city: str, records: list[dict]) -> None:
    if not records:
        return
    try:
        payload = {
            "state": state,
            "city": city,
            "cached_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "records": records,
        }
        temp_path = SNAPSHOT_CACHE_PATH.with_suffix(".tmp")
        temp_path.write_text(json.dumps(payload), encoding="utf-8")
        temp_path.replace(SNAPSHOT_CACHE_PATH)
    except OSError:
        # Read-only deployments can still use the live response/session cache.
        pass


def _is_retryable(exc: Exception) -> bool:
    if isinstance(exc, (TimeoutError, socket.timeout, ConnectionError)):
        return True
    if isinstance(exc, URLError):
        return isinstance(exc.reason, (TimeoutError, socket.timeout, ConnectionError, OSError))
    return type(exc).__name__ in {"ReadTimeout", "ConnectTimeout", "ConnectionError"}


def _matches(value: object, target: str) -> bool:
    return str(value or "").strip().replace("_", " ").casefold() == target.strip().replace("_", " ").casefold()


def _fetch_query(api_key: str, state: str, city: str | None, page_size: int) -> list[dict]:
    """Fetch a state/city-filtered query with a bounded number of pages."""
    records: list[dict] = []
    offset = 0
    while offset < 5000:
        query = {
            "api-key": api_key,
            "format": "json",
            "limit": page_size,
            "offset": offset,
            "filters[state]": _state_filter_value(state),
        }
        if city:
            query["filters[city]"] = city
        request = Request(f"{API_URL}?{urlencode(query)}", headers=REQUEST_HEADERS)
        payload = None
        for attempt in range(4):
            try:
                with urlopen(request, timeout=30) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                break
            except HTTPError:
                raise
            except Exception as exc:
                if not _is_retryable(exc) or attempt == 3:
                    raise
                time.sleep((2, 4, 8)[attempt])
        if payload is None:
            raise TimeoutError("No response received from data.gov.in.")
        page = payload.get("records")
        if page is None:
            raise RuntimeError(payload.get("message", "Invalid data.gov.in response."))
        records.extend(page)
        total = int(payload.get("total", len(page)))
        offset += len(page)
        if not page or offset >= total or len(page) < page_size:
            break
    return records


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_cpcb_records(api_key: str, state: str, city: str, limit: int = 500) -> dict:
    """Fetch only selected-city rows; retry transient faults and use same-city cache."""
    state, city = state.strip(), city.strip()
    if not api_key:
        return {"records": [], "error": "No CPCB API key is configured.", "stale": False}
    if not state or not city:
        return {"records": [], "error": "Select a state and enter a city.", "stale": False}

    page_size = min(max(int(limit), 1), 1000)
    error = ""
    try:
        # Try exact and canonical casing first. The OGD city filter can be
        # case-sensitive even though users naturally type "nagpur".
        city_variants = list(dict.fromkeys((city, city.title())))
        records = []
        for city_variant in city_variants:
            records = _fetch_query(api_key, state, city_variant, page_size)
            if records:
                break
        # If exact filtering still misses, fetch only this state's records and
        # apply a case-insensitive city match locally. This avoids an all-India
        # download while tolerating spelling/case differences in OGD metadata.
        if not records:
            state_records = _fetch_query(api_key, state, None, page_size)
            records = [
                row for row in state_records
                if _matches(row.get("city"), city)
            ]
        if records:
            _write_snapshot(state, city, records)
            return {"records": records, "error": "", "stale": False, "cached_at": ""}
        error = "The CPCB feed returned no records for this state and city."
    except HTTPError as exc:
        error = {
            401: "data.gov.in rejected the configured API key (HTTP 401).",
            403: "data.gov.in denied access (HTTP 403); check API access or rate limits.",
            429: "data.gov.in rate limit reached (HTTP 429). Retry later.",
        }.get(exc.code, f"data.gov.in returned HTTP {exc.code}.")
    except Exception as exc:
        if isinstance(exc, (TimeoutError, socket.timeout)) or type(exc).__name__ in {"ReadTimeout", "ConnectTimeout"}:
            error = "data.gov.in timed out after retries."
        elif isinstance(exc, (ConnectionError, URLError)) or type(exc).__name__ == "ConnectionError":
            error = "Could not connect to api.data.gov.in; check internet/DNS and retry."
        else:
            error = f"CPCB response could not be read ({type(exc).__name__})."

    cached = _read_snapshot(state, city)
    if cached:
        return {
            "records": cached["records"], "error": error, "stale": True,
            "cached_at": cached.get("cached_at", "unknown time"),
        }
    return {"records": [], "error": error, "stale": False, "cached_at": ""}


def station_options(records: list[dict], state: str, city: str) -> list[str]:
    return sorted({
        str(row.get("station", "")).strip()
        for row in records
        if _matches(row.get("state"), state) and _matches(row.get("city"), city)
        and str(row.get("station", "")).strip()
    })


def _timestamp(rows: list[dict]) -> str:
    stamps = [str(row.get("last_update", "")).strip() for row in rows if row.get("last_update")]
    if not stamps:
        return "Timestamp unavailable"
    return sorted(stamps)[-1]


def station_snapshot(records: list[dict], state: str, city: str, station: str) -> dict:
    rows = [
        row for row in records
        if _matches(row.get("state"), state) and _matches(row.get("city"), city)
        and str(row.get("station", "")).strip() == station.strip()
    ]
    if not rows:
        raise LookupError("No CPCB records found for the selected station.")

    concentrations: dict[str, dict] = {}
    index_values: dict[str, float] = {}
    reported_values: dict[str, dict] = {}
    unsupported_units: dict[str, str] = {}
    for row in rows:
        raw_name = str(row.get("pollutant_id", "")).strip()
        pollutant = POLLUTANT_ALIASES.get(raw_name.upper(), raw_name)
        # data.gov.in's live resource currently uses avg_value. Older/API
        # variants may expose pollutant_avg, so support both schemas.
        raw_value = row.get("avg_value")
        if raw_value in (None, "", "NA", "null"):
            raw_value = row.get("pollutant_avg")
        if raw_value in (None, "", "NA", "null"):
            continue
        try:
            value = float(raw_value)
        except (TypeError, ValueError):
            continue
        if value < 0:
            continue
        unit = _unit(row.get("pollutant_unit") or row.get("unit"))
        if unit in UG_M3_UNITS:
            concentrations[pollutant] = {"value_mg_m3": value / 1000.0, "raw_value": value, "raw_unit": "µg/m³"}
        elif unit in MG_M3_UNITS:
            concentrations[pollutant] = {"value_mg_m3": value, "raw_value": value, "raw_unit": "mg/m³"}
        elif unit in {"index", "aqi"} or pollutant.upper() in {"AQI", "OVERALL AQI", "AIR QUALITY INDEX"}:
            index_values[pollutant] = value
        elif unit in {"", "na", "n/a"}:
            # The API's avg_value is useful to display, but carries no unit in
            # this schema. Never guess a concentration unit or populate HQ/CR.
            reported_values[pollutant] = {
                "value": value,
                "raw_unit": "Not supplied",
                "reference_unit": reference_unit_for(pollutant),
            }
        else:
            unsupported_units[pollutant] = str(row.get("pollutant_unit") or row.get("unit"))

    return {
        "station": station,
        "city": city,
        "state": state,
        "updated": _timestamp(rows),
        "source": "CPCB via data.gov.in",
        "concentrations": concentrations,
        "readings": {name: item["value_mg_m3"] for name, item in concentrations.items()},
        "reported_values": reported_values,
        "index_values": index_values,
        "unsupported_units": unsupported_units,
    }


def _aqi_category(value: int) -> str:
    if value <= 50:
        return "Good"
    if value <= 100:
        return "Satisfactory"
    if value <= 200:
        return "Moderate"
    if value <= 300:
        return "Poor"
    if value <= 400:
        return "Very Poor"
    return "Severe"


def city_aqi_summary(records: list[dict], state: str, city: str) -> dict:
    """Return only explicitly supplied AQI values; never infer AQI from averages."""
    station_names = station_options(records, state, city)
    stations = []
    for station in station_names:
        snapshot = station_snapshot(records, state, city, station)
        indexes = snapshot["index_values"]
        direct = next(
            (indexes[name] for name in ("AQI", "OVERALL AQI", "AIR QUALITY INDEX") if name in indexes),
            None,
        )
        pollutant_indexes = {name: value for name, value in indexes.items() if name not in {"AQI", "OVERALL AQI", "AIR QUALITY INDEX"}}
        station_aqi = direct
        stations.append({
            "station": station,
            "aqi": int(round(station_aqi)) if station_aqi is not None else None,
            "category": _aqi_category(int(round(station_aqi))) if station_aqi is not None else "Insufficient data",
            "pollutant_subindices": pollutant_indexes,
            "updated": snapshot["updated"],
        })
    return {
        "city_aqi": None,
        "category": "Not supplied",
        "stations": stations,
        "valid_station_count": sum(item["aqi"] is not None for item in stations),
        "station_count": len(stations),
    }
