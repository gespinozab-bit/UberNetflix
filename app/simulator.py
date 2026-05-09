import random
from typing import Any

from metrics import (
    netflix_active_users,
    netflix_availability_percent,
    netflix_failure_rate_percent,
    netflix_failures_total,
    netflix_load_time_seconds,
    uber_availability_percent,
    uber_events_per_second,
    uber_events_total,
    uber_saturation_percent,
    uber_trip_latency_seconds,
)


VALID_SYSTEMS = {"uber", "netflix"}

current_system = "uber"


def select_system(system: str) -> dict[str, str]:
    normalized_system = system.lower()

    if normalized_system not in VALID_SYSTEMS:
        raise ValueError('El sistema debe ser "uber" o "netflix".')

    global current_system
    current_system = normalized_system

    return {
        "message": "Sistema seleccionado correctamente.",
        "current_system": current_system,
    }


def get_current_system() -> str:
    return current_system


def simulate_current_system() -> dict[str, Any]:
    if current_system == "uber":
        return _simulate_uber()

    return _simulate_netflix()


def _simulate_uber() -> dict[str, Any]:
    events = random.randint(40, 260)
    events_per_second = round(random.uniform(15.0, 120.0), 2)
    trip_latency = round(random.lognormvariate(0.15, 0.55), 3)
    availability = round(random.uniform(97.5, 99.99), 2)
    saturation = round(random.uniform(35.0, 92.0), 2)

    uber_events_total.inc(events)
    uber_events_per_second.set(events_per_second)
    uber_trip_latency_seconds.observe(trip_latency)
    uber_availability_percent.set(availability)
    uber_saturation_percent.set(saturation)

    return {
        "system": "uber",
        "event": "ride_market_snapshot",
        "metrics": {
            "uber_events_total_increment": events,
            "uber_events_per_second": events_per_second,
            "uber_trip_latency_seconds": trip_latency,
            "uber_availability_percent": availability,
            "uber_saturation_percent": saturation,
        },
    }


def _simulate_netflix() -> dict[str, Any]:
    active_users = random.randint(80_000, 2_500_000)
    load_time = round(random.lognormvariate(-0.05, 0.45), 3)
    failures = random.randint(0, 25)
    failure_rate = round(random.uniform(0.01, 3.5), 2)
    availability = round(100 - failure_rate * random.uniform(0.15, 0.75), 2)

    netflix_active_users.set(active_users)
    netflix_load_time_seconds.observe(load_time)
    netflix_failures_total.inc(failures)
    netflix_failure_rate_percent.set(failure_rate)
    netflix_availability_percent.set(availability)

    return {
        "system": "netflix",
        "event": "streaming_platform_snapshot",
        "metrics": {
            "netflix_active_users": active_users,
            "netflix_load_time_seconds": load_time,
            "netflix_failures_total_increment": failures,
            "netflix_failure_rate_percent": failure_rate,
            "netflix_availability_percent": availability,
        },
    }
