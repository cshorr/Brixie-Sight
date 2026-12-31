import platform
import psutil
import json
from datetime import datetime


def get_windows_info():
    return {
        "hostname": platform.node(),
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": psutil.virtual_memory().percent,
        "memory_total_gb": round(
            psutil.virtual_memory().total / (1024 ** 3), 2
        ),
        "timestamp": datetime.now().isoformat(),
    }


if __name__ == "__main__":
    print(json.dumps(get_windows_info(), indent=4))