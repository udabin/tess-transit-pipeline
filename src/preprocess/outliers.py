# sigma-clip
## src/preprocess/outliers.py

from __future__ import annotations
from lightkurve import LightCurve

def sigma_clip(lc: LightCurve, sigma: float = 5.0) -> LightCurve:
    return lc.remove_outliers(sigma=sigma)