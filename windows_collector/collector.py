import platform
import psutil
import json
import subprocess
from datetime import datetime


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


def get_windows_info():
    memory = psutil.virtual_memory()

    return {
        "hostname": platform.node(),
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": memory.percent,
        "memory_total_gb": round(memory.total / (1024 ** 3), 2),
        "gpu": get_gpu_info(),
        "timestamp": datetime.now().isoformat(),
    }


if __name__ == "__main__":
    print(json.dumps(get_windows_info(), indent=4))