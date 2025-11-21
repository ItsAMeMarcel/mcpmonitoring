"""Disk monitoring utilities using psutil."""

from typing import Any

import psutil


def get_disk_info(path: str = "/") -> dict[str, Any]:
    """Get disk usage information for a given path.

    Args:
        path: Path to check disk usage for (default: root directory)

    Returns:
        Dictionary containing disk usage metrics in bytes and percentages
    """
    disk_usage = psutil.disk_usage(path)

    return {
        "path": path,
        "total_disk": disk_usage.total,
        "used_disk": disk_usage.used,
        "free_disk": disk_usage.free,
        "percent_used_disk": disk_usage.percent,
    }
