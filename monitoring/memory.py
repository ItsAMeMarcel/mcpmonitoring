"""Memory monitoring utilities using psutil."""

from typing import Any

import psutil


def get_memory_info() -> dict[str, Any]:
    """Get virtual memory information.

    Returns:
        Dictionary containing memory metrics in bytes and percentages
    """
    mem = psutil.virtual_memory()

    return {
        "total_mem": mem.total,
        "available_mem": mem.available,
        "used_mem": mem.used,
        "percent_used_mem": mem.percent,
        "cached_mem": mem.cached,
        "buffers_mem": mem.buffers,
        "shared_mem": mem.shared,
        "inactive_mem": mem.inactive,
        "active_mem": mem.active,
        "free_mem": mem.free,
    }


def get_swap_memory_info() -> dict[str, Any]:
    """Get swap memory information.

    Returns:
        Dictionary containing swap metrics in bytes and I/O counters
    """
    swap = psutil.swap_memory()

    return {
        "total_swap": swap.total,
        "used_swap": swap.used,
        "free_swap": swap.free,
        "percent_used_swap": swap.percent,
        "sin": swap.sin,
        "sout": swap.sout,
    }
