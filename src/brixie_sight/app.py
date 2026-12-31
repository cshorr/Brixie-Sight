from fastapi import FastAPI
from brixie_sight.system_info import get_system_info
import psutil
from fastapi.responses import FileResponse
from pathlib import Path
from brixie_sight.devices import DEVICES

app = FastAPI(
    title="Brixie Sight",
    description="Home lab system and network monitoring",
    version="0.1.0",
)
STATIC_DIR = Path(__file__).parent / "static"

@app.get("/dashboard", include_in_schema=False)
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")

@app.get("/")
def home():
    return {
        "application": "Brixie Sight",
        "status": "operational",
    }


@app.get("/api/v1/system")
def system_status():
    info = get_system_info()

    info["cpu_percent"] = psutil.cpu_percent(interval=0.5)
    info["memory_percent"] = psutil.virtual_memory().percent
    info["disk_percent"] = psutil.disk_usage("/").percent

    return info

@app.get("/api/v1/devices")
def get_devices():
    return DEVICES


@app.get("/health")
def health():
    return {"status": "healthy"}
