## src/verify/metrics.py


from __future__ import annotations
import numpy as np

def compute_sde(power: np.ndarray, exclude_k: int = 5) -> float:
    """
    간단 SDE : 최고 피크 그너를 제외한 평균/표준편차로 정규화
    exclude_k : 최대값 인덱스 주변 +/- k 샘플 제외
    """
    p = np.asarray(power)
    k = int(exclude_k)
    i_max = int(np.argmax(p))
    mask = np.ones_like(p, dtype=bool)
    lo = max(0, i_max - k)
    hi = min(len(p), i_max + k + 1)
    mask[lo:hi] = False
    mu = p[mask].mean() if mask.sum() > 0 else p.mean()
    sd = p[mask].std(ddof=1) if mask.sum() > 1 else p.std(ddof=1)
    if sd == 0:
        return 0.0
    return float((p[i_max] - mu) / sd)