# 품질 플래그 제거
## src/preprocess/quality_flags.py

from __future__ import annotations
from lightkurve import LightCurve
import numpy as np

# 간단 버전 : 이미 remove_nans()를 적용했으니, 고품질만 필터링하는 훅 추가 여지
# 추가 버전 : TESS QUALITY 비트셋에서 0(양호) 만 사용 (simple 기준)
# 필요 시 특정 비트만 허용하도록 확장 가능

def filter_quality(lc: LightCurve) -> LightCurve:
    # 향후 Quality 비트셋 기반 필터 추가 필요 -> 추가
    if hasattr(lc, "quality") and lc.quality is not None:
        mask = (lc.quality == 0) & np.isfinite(lc.time.value) & np.isfinite(lc.flux.value)
        return lc[mask]
    return lc