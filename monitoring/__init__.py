"""System monitoring package using psutil.

This package provides clean interfaces for gathering system metrics
without coupling to any specific framework (like FastMCP).
"""

from monitoring.cpu import get_cpu_info
from monitoring.disk import get_disk_info
from monitoring.memory import get_memory_info, get_swap_memory_info
from monitoring.network import (
    get_network_connections_info,
    get_network_if_addrs_info,
    get_network_io_info,
)
from monitoring.process import get_process_info
from monitoring.sensors import get_sensors_temperatures_info


__all__ = [
    "get_cpu_info",
    "get_disk_info",
    "get_memory_info",
    "get_network_connections_info",
    "get_network_if_addrs_info",
    "get_network_io_info",
    "get_process_info",
    "get_sensors_temperatures_info",
    "get_swap_memory_info",
]
