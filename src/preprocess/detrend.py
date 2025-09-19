# flatten/spline/SG
## src/preprocess/detrend.py

from __future__ import annotations
from lightkurve import LightCurve


def flatten_lc(lc: LightCurve, window_length: int = 401, polyorder: int = 2) -> LightCurve:
    # Lightkurve flatten: 장주기 트렌드 제거, 트랜지트 깊이 보존 주의
    return lc.flatten(window_length=window_length, polyorder=polyorder)