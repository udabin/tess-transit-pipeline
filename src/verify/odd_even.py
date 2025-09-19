# 홀짝 트랜지트 깊이 비교
## src/verify/odd_even.py

from __future__ import annotations
import numpy as np
from lightkurve import LightCurve


def odd_even_depth_test(lc: LightCurve, period_days: float, phase_half_width: float = 0.03):
    """
    주기 P로 접이 후, P의 2배로 접이(phase in [0,1]) 해서 0과 0.5 부근의 dip을 비교
    phase_half_width: 위상 0/0.5 주변을 평균낼 윈도 반폭
    return : dict(depth_odd, depth_even, rel_diff, is_suspect)
    """
    # 2P로 fold하면 홀짞이 0, 0.5로 분리되는 근사적 방법
    pf = lc.fold(period=2 * period_days)
    phase = pf.phase.value
    flux = pf.flux.value

    def mean_depth(center):
        m = (phase > center - phase_half_width) & (phase < center + phase_half_width)
        if m.sum() < 5:
            return np.nan
        return float(1.0 - np.nanmedian(flux[m]))   # 깊이 : 1 - median(flux)

    d_odd = mean_depth(0.0)
    d_even = mean_depth(0.5)
    rel_diff = np.nan
    is_suspect = False
    if np.isfinite(d_odd) and np.isfinite(d_even) and max(d_odd, d_even) > 0:
        rel_diff = abs(d_odd - d_even) / max(d_odd, d_even)
    return {
        "depth_odd": d_odd,
        "depth_even": d_even,
        "rel_diff": rel_diff,
    }