# 섹터 병합, 정렬
## src/preprocess/merge_sectors.py

from __future__ import annotations
from typing import List
from lightkurve import LightCurve

def stitch_lightcurves(lcs: List[LightCurve]) -> LightCurve:
    """
    여러 섹터의 LightCurve를 시간축 기준으로 이어붙이고 마지막에 정규화
    """
    if not lcs:
        raise ValueError("stitch_lightcurves: 입력 LightCurve 리스트가 비어 있습니다.")

    base = lcs[0]
    
    if len(lcs) == 1:
        # 섹터가 하나면 그대로 반환 (필요시 정규화)
        return base.normalize()
    
    for lc in lcs[1:]:
        base = base.append(lc) # LightCurve.append는 새로운 LightCurve를 반환
    
    return base.normalize() # 섹터 간 스케일 차이 완충