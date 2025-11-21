"""Tests for disk monitoring module."""

from collections import namedtuple

import pytest

from monitoring.disk import get_disk_info


@pytest.fixture
def mock_disk_usage():
    """Mock disk usage data."""
    DiskUsage = namedtuple("DiskUsage", ["total", "used", "free", "percent"])
    return DiskUsage(
        total=500_000_000_000,
        used=250_000_000_000,
        free=250_000_000_000,
        percent=50.0,
    )


class TestGetDiskInfo:
    """Tests for get_disk_info function."""

    def test_get_disk_info_returns_dict(self, mocker, mock_disk_usage):
        """Test that get_disk_info returns a dictionary with expected keys."""
        mocker.patch("monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage)

        result = get_disk_info()

        assert isinstance(result, dict)
        assert "path" in result
        assert "total_disk" in result
        assert "used_disk" in result
        assert "free_disk" in result
        assert "percent_used_disk" in result

    def test_get_disk_info_default_path(self, mocker, mock_disk_usage):
        """Test that get_disk_info uses '/' as default path."""
        mock_disk_usage_func = mocker.patch(
            "monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage
        )

        result = get_disk_info()

        mock_disk_usage_func.assert_called_once_with("/")
        assert result["path"] == "/"

    def test_get_disk_info_custom_path(self, mocker, mock_disk_usage):
        """Test get_disk_info with a custom path."""
        mock_disk_usage_func = mocker.patch(
            "monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage
        )

        result = get_disk_info(path="/home")

        mock_disk_usage_func.assert_called_once_with("/home")
        assert result["path"] == "/home"

    def test_get_disk_info_values(self, mocker, mock_disk_usage):
        """Test that disk usage values are correctly extracted."""
        mocker.patch("monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage)

        result = get_disk_info()

        assert result["total_disk"] == 500_000_000_000
        assert result["used_disk"] == 250_000_000_000
        assert result["free_disk"] == 250_000_000_000
        assert result["percent_used_disk"] == 50.0

    def test_get_disk_info_all_fields_present(self, mocker, mock_disk_usage):
        """Test that all expected fields are present in the result."""
        mocker.patch("monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage)

        result = get_disk_info()

        expected_keys = {
            "path",
            "total_disk",
            "used_disk",
            "free_disk",
            "percent_used_disk",
        }
        assert set(result.keys()) == expected_keys

    def test_get_disk_info_windows_path(self, mocker, mock_disk_usage):
        """Test get_disk_info with a Windows-style path."""
        mock_disk_usage_func = mocker.patch(
            "monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage
        )

        result = get_disk_info(path="C:\\")

        mock_disk_usage_func.assert_called_once_with("C:\\")
        assert result["path"] == "C:\\"

    def test_get_disk_info_linux_path(self, mocker, mock_disk_usage):
        """Test get_disk_info with a Linux-style path."""
        mock_disk_usage_func = mocker.patch(
            "monitoring.disk.psutil.disk_usage", return_value=mock_disk_usage
        )

        result = get_disk_info(path="/var/log")

        mock_disk_usage_func.assert_called_once_with("/var/log")
        assert result["path"] == "/var/log"
