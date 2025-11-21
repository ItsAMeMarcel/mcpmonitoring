"""Tests for CPU monitoring module."""

from collections import namedtuple

import pytest

from monitoring.cpu import get_cpu_info


@pytest.fixture
def mock_cpu_freq():
    """Mock CPU frequency data."""
    CPUFreq = namedtuple("CPUFreq", ["current", "min", "max"])
    return CPUFreq(current=2400.0, min=800.0, max=3600.0)


class TestGetCPUInfo:
    """Tests for get_cpu_info function."""

    def test_get_cpu_info_returns_dict(self, mocker, mock_cpu_freq):
        """Test that get_cpu_info returns a dictionary with expected keys."""
        # Mock all psutil calls
        mocker.patch("monitoring.cpu.psutil.cpu_percent", return_value=45.5)
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=mock_cpu_freq)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch("monitoring.cpu.psutil.getloadavg", return_value=(1.5, 1.3, 1.1))

        result = get_cpu_info()

        assert isinstance(result, dict)
        assert "cpu_percent" in result
        assert "cpu_frequency" in result
        assert "load_average" in result
        assert "cpu_count_physical" in result
        assert "cpu_count_logical" in result

    def test_get_cpu_info_with_per_cpu(self, mocker, mock_cpu_freq):
        """Test get_cpu_info with per_cpu=True."""
        per_cpu_values = [10.0, 20.0, 30.0, 40.0]
        mocker.patch("monitoring.cpu.psutil.cpu_percent", return_value=per_cpu_values)
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=mock_cpu_freq)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch("monitoring.cpu.psutil.getloadavg", return_value=(1.5, 1.3, 1.1))

        result = get_cpu_info(per_cpu=True)

        assert result["cpu_percent"] == per_cpu_values

    def test_get_cpu_info_custom_interval(self, mocker, mock_cpu_freq):
        """Test get_cpu_info with custom interval."""
        mock_cpu_percent = mocker.patch(
            "monitoring.cpu.psutil.cpu_percent", return_value=45.5
        )
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=mock_cpu_freq)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch("monitoring.cpu.psutil.getloadavg", return_value=(1.5, 1.3, 1.1))

        get_cpu_info(interval=2.0)

        # Verify cpu_percent was called with the custom interval
        mock_cpu_percent.assert_called_once_with(interval=2.0, percpu=False)

    def test_get_cpu_info_cpu_frequency_values(self, mocker, mock_cpu_freq):
        """Test that CPU frequency values are correctly extracted."""
        mocker.patch("monitoring.cpu.psutil.cpu_percent", return_value=45.5)
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=mock_cpu_freq)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch("monitoring.cpu.psutil.getloadavg", return_value=(1.5, 1.3, 1.1))

        result = get_cpu_info()

        assert result["cpu_frequency"]["current"] == 2400.0
        assert result["cpu_frequency"]["min"] == 800.0
        assert result["cpu_frequency"]["max"] == 3600.0

    def test_get_cpu_info_no_frequency_available(self, mocker):
        """Test when CPU frequency information is not available."""
        mocker.patch("monitoring.cpu.psutil.cpu_percent", return_value=45.5)
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=None)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch("monitoring.cpu.psutil.getloadavg", return_value=(1.5, 1.3, 1.1))

        result = get_cpu_info()

        assert result["cpu_frequency"]["current"] is None
        assert result["cpu_frequency"]["min"] is None
        assert result["cpu_frequency"]["max"] is None

    def test_get_cpu_info_load_average_not_supported(self, mocker, mock_cpu_freq):
        """Test when load average is not supported (e.g., Windows)."""
        mocker.patch("monitoring.cpu.psutil.cpu_percent", return_value=45.5)
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=mock_cpu_freq)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch(
            "monitoring.cpu.psutil.getloadavg",
            side_effect=AttributeError("Not supported"),
        )

        result = get_cpu_info()

        assert result["load_average"] is None

    def test_get_cpu_info_core_counts(self, mocker, mock_cpu_freq):
        """Test that physical and logical core counts are correct."""
        mocker.patch("monitoring.cpu.psutil.cpu_percent", return_value=45.5)
        mocker.patch("monitoring.cpu.psutil.cpu_freq", return_value=mock_cpu_freq)
        mocker.patch("monitoring.cpu.psutil.cpu_count", side_effect=[4, 8])
        mocker.patch("monitoring.cpu.psutil.getloadavg", return_value=(1.5, 1.3, 1.1))

        result = get_cpu_info()

        assert result["cpu_count_physical"] == 4
        assert result["cpu_count_logical"] == 8
