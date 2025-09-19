# BoxLeastSquares/Lightkurve BLS 스캔
## src/detect/bls_search.py

from __future__ import annotations
from typing import Dict
import numpy as numpy
from lightkurve.periodogram import BoxLeastSquaresPeriodogram
from lightkurve import LightCurve

def run_bls(
    lc: LightCurve,
    period_min: float,
    period_max: float,
    duration_fraction_min: float,
    duration_fraction_max: float,
    oversample: int = 7,
) -> Dict:
    """Lightkurve BLS 실행 후 최고 피크 결과 반환"""
    # 필요시 더 정교한 time masking/weights 추가 가능
    duration = np.linspace(
        duration_fraction_min * period_min,
        duration_fraction_max * period_max,
        20
    )
    pg: BoxLeastSquaresPeriodogram = lc.to_periodogram(
        method="bls",
        minimum_period=period_min,
        maximum_period=period_max,
        duration=duration,
        oversample_factor=oversample
    )
    best = pg.get_best_period()
    res = {
        "best_period": float(best.value),
        "period_at_max_power": float(pg.period_at_max_power.value),
        "duration_at_max_power": float(pg.duration_at_max_power.value),
        "power": pg.power.value.tolist(),
        "period": pg.period.value.tolist(),
        "bls_obj": pg, #플롯/후처리용 원본도 반환
    }
    return res