# YAML 불러오기, 기본값/검증
## src/config/settings.py

from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import yaml


@dataclass
class PipelineConfig:
    sigma_clip_sigma: float
    flatten_window_length: int
    flatten_polyorder: int
    period_min_days: float
    period_max_days: float
    duration_fraction_min: float
    duration_fraction_max: float
    bls_oversample: int
    sde_threshold: float | None = None
    paths: dict = None
    verify: dict | None = None
    report: dict | None = None
    network: dict | None = None


def load_yaml(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_pipeline_config(yaml_path: str | Path = "configs/pipeline.yaml") -> PipelineConfig:
    d = load_yaml(yaml_path)
    return PipelineConfig(**d)