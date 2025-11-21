"""Process monitoring utilities using psutil."""

from typing import Any

import psutil


def get_process_info() -> list[dict[str, Any]]:
    """Get information about all running processes.

    Returns:
        List of dictionaries containing process information.
        Skips processes that no longer exist or are not accessible.
    """
    process_list = []

    for proc in psutil.process_iter(
        [
            "pid",
            "name",
            "username",
            "status",
            "cpu_percent",
            "memory_percent",
            "create_time",
            "cmdline",
        ]
    ):
        try:
            proc_info = proc.info
            process_list.append(proc_info)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    return process_list


def get_top_processes(sort_by: str = "cpu", limit: int = 10) -> list[dict[str, Any]]:
    """Get top N processes sorted by CPU or memory usage.

    Args:
        sort_by: Criterion to sort by ('cpu' or 'memory').
        limit: Number of top processes to return.
    Returns:
        List of dictionaries containing top process information.
    """
    valid_sort_keys = {"cpu": "cpu_percent", "memory": "memory_percent"}
    if sort_by not in valid_sort_keys:
        raise ValueError(
            f"Invalid sort_by value: {sort_by}. Must be 'cpu' or 'memory'."
        )

    sort_key = valid_sort_keys[sort_by]
    process_list = get_process_info()
    sorted_processes = sorted(
        process_list, key=lambda x: x.get(sort_key, 0), reverse=True
    )

    return sorted_processes[:limit]
