"""Tests for memory monitoring module."""

from collections import namedtuple

import pytest

from monitoring.memory import get_memory_info, get_swap_memory_info


@pytest.fixture
def mock_virtual_memory():
    """Mock virtual memory data."""
    VirtualMemory = namedtuple(
        "VirtualMemory",
        [
            "total",
            "available",
            "used",
            "percent",
            "cached",
            "buffers",
            "shared",
            "inactive",
            "active",
            "free",
        ],
    )
    return VirtualMemory(
        total=16_000_000_000,
        available=8_000_000_000,
        used=7_000_000_000,
        percent=50.0,
        cached=3_000_000_000,
        buffers=500_000_000,
        shared=200_000_000,
        inactive=2_000_000_000,
        active=5_000_000_000,
        free=1_000_000_000,
    )


@pytest.fixture
def mock_swap_memory():
    """Mock swap memory data."""
    SwapMemory = namedtuple(
        "SwapMemory", ["total", "used", "free", "percent", "sin", "sout"]
    )
    return SwapMemory(
        total=4_000_000_000,
        used=1_000_000_000,
        free=3_000_000_000,
        percent=25.0,
        sin=100_000,
        sout=200_000,
    )


class TestGetMemoryInfo:
    """Tests for get_memory_info function."""

    def test_get_memory_info_returns_dict(self, mocker, mock_virtual_memory):
        """Test that get_memory_info returns a dictionary with expected keys."""
        mocker.patch(
            "monitoring.memory.psutil.virtual_memory", return_value=mock_virtual_memory
        )

        result = get_memory_info()

        assert isinstance(result, dict)
        assert "total_mem" in result
        assert "available_mem" in result
        assert "used_mem" in result
        assert "percent_used_mem" in result
        assert "cached_mem" in result
        assert "buffers_mem" in result
        assert "shared_mem" in result
        assert "inactive_mem" in result
        assert "active_mem" in result
        assert "free_mem" in result

    def test_get_memory_info_values(self, mocker, mock_virtual_memory):
        """Test that memory values are correctly extracted."""
        mocker.patch(
            "monitoring.memory.psutil.virtual_memory", return_value=mock_virtual_memory
        )

        result = get_memory_info()

        assert result["total_mem"] == 16_000_000_000
        assert result["available_mem"] == 8_000_000_000
        assert result["used_mem"] == 7_000_000_000
        assert result["percent_used_mem"] == 50.0
        assert result["cached_mem"] == 3_000_000_000
        assert result["buffers_mem"] == 500_000_000

    def test_get_memory_info_all_fields_present(self, mocker, mock_virtual_memory):
        """Test that all expected fields are present in the result."""
        mocker.patch(
            "monitoring.memory.psutil.virtual_memory", return_value=mock_virtual_memory
        )

        result = get_memory_info()

        expected_keys = {
            "total_mem",
            "available_mem",
            "used_mem",
            "percent_used_mem",
            "cached_mem",
            "buffers_mem",
            "shared_mem",
            "inactive_mem",
            "active_mem",
            "free_mem",
        }
        assert set(result.keys()) == expected_keys


class TestGetSwapMemoryInfo:
    """Tests for get_swap_memory_info function."""

    def test_get_swap_memory_info_returns_dict(self, mocker, mock_swap_memory):
        """Test that get_swap_memory_info returns a dictionary with expected keys."""
        mocker.patch(
            "monitoring.memory.psutil.swap_memory", return_value=mock_swap_memory
        )

        result = get_swap_memory_info()

        assert isinstance(result, dict)
        assert "total_swap" in result
        assert "used_swap" in result
        assert "free_swap" in result
        assert "percent_used_swap" in result
        assert "sin" in result
        assert "sout" in result

    def test_get_swap_memory_info_values(self, mocker, mock_swap_memory):
        """Test that swap memory values are correctly extracted."""
        mocker.patch(
            "monitoring.memory.psutil.swap_memory", return_value=mock_swap_memory
        )

        result = get_swap_memory_info()

        assert result["total_swap"] == 4_000_000_000
        assert result["used_swap"] == 1_000_000_000
        assert result["free_swap"] == 3_000_000_000
        assert result["percent_used_swap"] == 25.0
        assert result["sin"] == 100_000
        assert result["sout"] == 200_000

    def test_get_swap_memory_info_all_fields_present(self, mocker, mock_swap_memory):
        """Test that all expected fields are present in the result."""
        mocker.patch(
            "monitoring.memory.psutil.swap_memory", return_value=mock_swap_memory
        )

        result = get_swap_memory_info()

        expected_keys = {
            "total_swap",
            "used_swap",
            "free_swap",
            "percent_used_swap",
            "sin",
            "sout",
        }
        assert set(result.keys()) == expected_keys
