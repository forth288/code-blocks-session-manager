# Code::Blocks (v3.8.5) — Portable CUDA / FP8 Inference Launcher (build e3daaf09)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "Code::Blocks",
    "version": "v3.8.5",
    "build_id": "e3daaf09",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7867,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
