"""FastMCP server for system monitoring.

This module provides MCP tools for monitoring system resources including:
- CPU usage and information
- Memory and swap usage
- Disk usage
- Network I/O and connections
- Temperature sensors
- Running processes
"""

import json
import logging
import sys

from fastmcp import FastMCP

from monitoring import (
    get_cpu_info as get_cpu_data,
)
from monitoring import (
    get_disk_info as get_disk_data,
)
from monitoring import (
    get_memory_info as get_memory_data,
)
from monitoring import (
    get_network_connections_info as get_network_connections_data,
)
from monitoring import (
    get_network_if_addrs_info as get_network_if_addrs_data,
)
from monitoring import (
    get_network_io_info as get_network_io_data,
)
from monitoring import (
    get_process_info as get_process_data,
)
from monitoring import (
    get_sensors_temperatures_info as get_sensors_data,
)
from monitoring import (
    get_swap_memory_info as get_swap_data,
)


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stderr,
)

logger = logging.getLogger(__name__)

mcp = FastMCP("MonitoringMCPServer")


@mcp.tool()
def get_cpu_info(per_cpu: bool = False, interval: float = 1.0) -> str:
    """Get CPU information including usage, frequency, and core counts.

    Args:
        per_cpu: If True, return per-CPU percentages instead of total
        interval: Time interval in seconds to measure CPU usage

    Returns:
        JSON string containing CPU metrics
    """
    data = get_cpu_data(per_cpu=per_cpu, interval=interval)
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_mem_info() -> str:
    """Get virtual memory information.

    Returns:
        JSON string containing memory metrics in bytes and percentages
    """
    data = get_memory_data()
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_swap_mem_info() -> str:
    """Get swap memory information.

    Returns:
        JSON string containing swap metrics in bytes and I/O counters
    """
    data = get_swap_data()
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_disk_info(path: str = "/") -> str:
    """Get disk usage information for a given path.

    Args:
        path: Path to check disk usage for (default: root directory)

    Returns:
        JSON string containing disk usage metrics in bytes and percentages
    """
    data = get_disk_data(path=path)
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_network_io_info() -> str:
    """Get network I/O statistics.

    Returns:
        JSON string containing network I/O counters (bytes, packets, errors, drops)
    """
    data = get_network_io_data()
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_net_connections_info(kind: str = "inet") -> str:
    """Get active network connections.

    Args:
        kind: Connection type filter (inet, inet4, inet6, tcp, udp, unix, all)

    Returns:
        JSON string containing list of connection information
    """
    data = get_network_connections_data(kind=kind)
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_net_if_addrs_info() -> str:
    """Get network interface addresses.

    Returns:
        JSON string containing interface names mapped to address information
    """
    data = get_network_if_addrs_data()
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_sensors_temperatures_info() -> str:
    """Get temperature sensor information.

    Returns:
        JSON string containing sensor names mapped to temperature readings,
        or error message if sensors are not supported on the platform
    """
    data = get_sensors_data()
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


@mcp.tool()
def get_process_infos() -> str:
    """Get information about all running processes.

    Returns:
        JSON string containing list of process information.
        Skips processes that no longer exist or are not accessible.
    """
    data = get_process_data()
    logger.info(json.dumps(data, indent=4))
    return json.dumps(data, indent=4)


if __name__ == "__main__":
    mcp.run(transport="stdio")
