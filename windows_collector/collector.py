import json
import platform
import re
import subprocess
import urllib.request
from datetime import datetime

import psutil

API_URL = "http://localhost:8000/api/v1/telemetry/big-pc"


def get_gpu_info():
    try:
        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,temperature.gpu,utilization.gpu,memory.used,memory.total,power.draw",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        values = [v.strip() for v in result.stdout.strip().split(",")]

        return {
            "name": values[0],
            "temperature_c": float(values[1]),
            "utilization_percent": float(values[2]),
            "memory_used_mb": float(values[3]),
            "memory_total_mb": float(values[4]),
            "power_watts": float(values[5]),
        }

    except (FileNotFoundError, subprocess.CalledProcessError, ValueError, IndexError):
        return None


def get_cpu_temperatures():
    try:
        url = "http://127.0.0.1:8085/data.json"

        with urllib.request.urlopen(url, timeout=3) as response:
            data = json.loads(response.read().decode("utf-8"))

        computer = data["Children"][0]
        hardware = computer["Children"]

        cpu = next(item for item in hardware if "14700KF" in item["Text"])

        temperatures = next(
            item for item in cpu["Children"] if item["Text"] == "Temperatures"
        )["Children"]

        sensors = {
            item["Text"]: float(item["Value"].replace(" °C", ""))
            for item in temperatures
            if item.get("Value")
        }

        p_cores = [
            value
            for name, value in sensors.items()
            if re.fullmatch(r"P-Core #\d+", name)
        ]

        e_cores = [
            value
            for name, value in sensors.items()
            if re.fullmatch(r"E-Core #\d+", name)
        ]

        return {
            "package_c": sensors["CPU Package"],
            "core_max_c": sensors["Core Max"],
            "core_average_c": sensors["Core Average"],
            "p_core_average_c": round(sum(p_cores) / len(p_cores), 1),
            "e_core_average_c": round(sum(e_cores) / len(e_cores), 1),
        }

    except (
        KeyError,
        StopIteration,
        ValueError,
        TypeError,
        urllib.error.URLError,
    ) as error:
        print(f"CPU temperature collection failed: {error}")
        return None


def get_windows_info():
    memory = psutil.virtual_memory()

    return {
        "hostname": platform.node(),
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": memory.percent,
        "memory_total_gb": round(memory.total / (1024**3), 2),
        "cpu_temperatures": get_cpu_temperatures(),
        "gpu": get_gpu_info(),
        "timestamp": datetime.now().isoformat(),
    }


def send_telemetry(data):
    payload = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(request, timeout=5) as response:
        return response.read().decode("utf-8")


if __name__ == "__main__":
    import time

    print("Brixie Windows Collector started. Press Ctrl+C to stop.")

    try:
        while True:
            info = get_windows_info()

            try:
                result = send_telemetry(info)
                print(
                    f"CPU: {info['cpu_percent']}% | "
                    f"RAM: {info['memory_percent']}% | "
                    f"GPU: {info['gpu']['temperature_c']}°C | "
                    f"{result}"
                )
            except (urllib.error.URLError, TimeoutError, OSError) as error:
                print(f"Transmission failed: {error}")

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nBrixie collector stopped.")
