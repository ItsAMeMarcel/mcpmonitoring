"""CPU monitoring utilities using psutil."""

from typing import Any

import psutil


def get_cpu_info(per_cpu: bool = False, interval: float = 1.0) -> dict[str, Any]:
    """Get CPU information including usage, frequency, and core counts.

    Args:
        per_cpu: If True, return per-CPU percentages instead of total
        interval: Time interval in seconds to measure CPU usage

    Returns:
        Dictionary containing CPU metrics
    """
    cpu_percent = psutil.cpu_percent(interval=interval, percpu=per_cpu)
    cpu_frequency = psutil.cpu_freq()
    cpu_count_physical = psutil.cpu_count(logical=False)
    cpu_count_logical = psutil.cpu_count(logical=True)

    try:
        load_average = psutil.getloadavg()
    except AttributeError:
        load_average = None

    return {
        "cpu_percent": cpu_percent,
        "cpu_frequency": {
            "current": cpu_frequency.current if cpu_frequency else None,
            "min": cpu_frequency.min if cpu_frequency else None,
            "max": cpu_frequency.max if cpu_frequency else None,
        },
        "load_average": load_average,
        "cpu_count_physical": cpu_count_physical,
        "cpu_count_logical": cpu_count_logical,
    }
