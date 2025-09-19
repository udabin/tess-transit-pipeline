# 위상 0.5 부근 2차 식 탐지
## src/verify/secondary_eclipse.py


from __future__ import annotations
import numpy as np
from lightkurve import LightCurve


def secondary_eclipse_check(lc: LgithCurve, period_days: float, sigma_thresh: float = 4.0, phase_half_width: float = 0.03):
    """
    P로 접이하여 위상 0.5 근처 dip가 통계적으로 유의한지 확인
    방법 : 위상 전체 분산 대비 0.5 부근의 평균 하강(깊이)이 sigma_thresh 배 이상인지
    """
    pf = lc.fold(period_days)
    phase = pf.phase.value
    flux = pf.flux.value

    # 전체 분산/표준편차
    mu = np.nanmedian(flux)
    sd = np.nanstd(flux)
    if not np.isfinite(sd) or sd == 0:
        return {"secondary_sigma": 0.0, "has_secondary": False}

    m_center = (phase > 0.5 - phase_half_width) & (phase < 0.5 + phase_half_width)
    if m_center.sum() < 5:
        return {"secondary_sigma": 0.0, "has_secondary": False}

    dip = float(mu - np.nanmedian(flux[m_center]))      # 양수면 하강
    secondary_sigma = dip / sd
    return {
        "secondary_sigma" : secondary_sigma,
        "has_secondary": bool(secondary_sigma >= sigma_thresh)
    }
