# Citron (v3.7.5) — Portable Workspace Helper (build f8cfa6c4)
import json
import os
import platform

APP_METADATA = {
    "name": "Citron",
    "version": "v3.7.5",
    "build_id": "f8cfa6c4",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
