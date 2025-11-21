"""Sensor monitoring utilities using psutil."""

from typing import Any

import psutil


def get_sensors_temperatures_info() -> dict[str, Any] | dict[str, list[dict[str, Any]]]:
    """Get temperature sensor information.

    Returns:
        Dictionary mapping sensor names to lists of temperature readings,
        or error dict if sensors are not supported on the platform
    """
    try:
        temps = psutil.sensors_temperatures()
    except AttributeError:
        return {"error": "Sensors temperatures not supported on this platform."}

    temps_dict = {}
    for name, entries in temps.items():
        entry_list = []
        for entry in entries:
            entry_info = {
                "current": entry.current,
                "high": entry.high,
                "critical": entry.critical,
                "label": entry.label,
            }
            entry_list.append(entry_info)
        temps_dict[name] = entry_list

    return temps_dict
