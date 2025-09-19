# NASA Exoplanet Archive 교차검증
# 외계행성 아카이브 교차검증
## src/verify/crossmatch_exoarch.py

from __future__ import annotations
from typing import Optional
import pandas as pd

try:
    from astroquery.nasa_exoplanet_archive import NasaExoplanetArchive
except Exception:
    NasaExoplanetArchive = None


def crossmatch_exoplanet_archive(tic_id: int) -> Optional[pd.DataFrame]:
    """
    NASA Exoplanet Archive 에서 TIC 일치 항목 검색 (가능하면)
    네트워크 불가/패키지 미설치 시 None 반환
    """
    if NasaExoplanetArchive is None:
        return None
    try:
        # pscomppars 테이블은 호스트/행성 파라미터를 포괄적으로 포함
        df = NasaExoplanetArchive.query_criteria(table="pscomppars", wehre=f"tic_id={tic_id}").to_pandas()
        return df if not df.empty else None
    except Exception:
        return None