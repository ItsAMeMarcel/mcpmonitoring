"""Network monitoring utilities using psutil."""

from typing import Any

import psutil


def get_network_io_info() -> dict[str, Any]:
    """Get network I/O statistics.

    Returns:
        Dictionary containing network I/O counters (bytes, packets, errors, drops)
    """
    net_io = psutil.net_io_counters()

    return {
        "bytes_sent": net_io.bytes_sent,
        "bytes_recv": net_io.bytes_recv,
        "packets_sent": net_io.packets_sent,
        "packets_recv": net_io.packets_recv,
        "errin": net_io.errin,
        "errout": net_io.errout,
        "dropin": net_io.dropin,
        "dropout": net_io.dropout,
    }


def get_network_connections_info(kind: str = "inet") -> list[dict[str, Any]]:
    """Get active network connections.

    Args:
        kind: Connection type filter (inet, inet4, inet6, tcp, udp, unix, all)

    Returns:
        List of dictionaries containing connection information
    """
    connections = psutil.net_connections(kind=kind)
    conn_list = []

    for conn in connections:
        conn_info = {
            "fd": conn.fd,
            "family": str(conn.family),
            "type": str(conn.type),
            "laddr": f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else None,
            "raddr": f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else None,
            "status": conn.status,
            "pid": conn.pid,
        }
        conn_list.append(conn_info)

    return conn_list


def get_network_if_addrs_info() -> dict[str, list[dict[str, Any]]]:
    """Get network interface addresses.

    Returns:
        Dictionary mapping interface names to lists of address information
    """
    if_addrs = psutil.net_if_addrs()
    if_addrs_dict = {}

    for interface, addrs in if_addrs.items():
        addr_list = []
        for addr in addrs:
            addr_info = {
                "family": str(addr.family),
                "address": addr.address,
                "netmask": addr.netmask,
                "broadcast": addr.broadcast,
                "ptp": addr.ptp,
            }
            addr_list.append(addr_info)
        if_addrs_dict[interface] = addr_list

    return if_addrs_dict
