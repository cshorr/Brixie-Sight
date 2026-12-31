import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "windows_collector")
)

from collector import get_gpu_info, get_windows_info


def test_windows_info():
    info = get_windows_info()

    assert info["hostname"]
    assert info["operating_system"] == "Windows"
    assert 0 <= info["cpu_percent"] <= 100
    assert 0 <= info["memory_percent"] <= 100


def test_gpu_info():
    gpu = get_gpu_info()

    assert gpu is not None
    assert gpu["name"]
    assert gpu["temperature_c"] >= 0
    assert gpu["memory_total_mb"] > 0