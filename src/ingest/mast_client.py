# astroquery.mast/Lightkurve 검색, 다운로드
## src/ingest/mast_client.py

from __future__ import annotations
from typing import Optional, List
import time
from lightkurve import search_lightcurve
from astroquery.mast import Observations # TIMEOUT 제어용


def _with_retry(fn, retries: int, backoff: float):
    for i in range(retries):
        try:
            return fn()
        except Exception as e:
            if i == retries - 1 :
                raise
            time.sleep(backoff * (2 ** i))      # 지수 백오프


def _search_one(tic: int, sectors: Optional[List[int]], author: Optional[str]):
    # author="SPOC"가 더 안정적일 때가 많지만 없으면 전체로
    return search_lightcurve(f"TIC {tic}", mission="TESS", sector=sectors, author=author)


# search_tess_lcfiles
def search_tess_lightcurves(tic: int, sectors: Optional[List[int]] = None,
                            timeout_sec: int = 1200, retries: int = 3, backoff_sec: float = 5.0):
    """
    Lightkurve로 TESS LightCurveFile 검색
    author="SPOC"를 우선 시도하고 없다면 전체에서 검색
    MAST 질의 타임아웃/재시도/섹터 쪼개기 로버스트 검색
    """
    # 1) TIMEOUT 상향
    Observations.TIMEOUT = timeout_sec

    # 2) 먼저 전체 섹터 한 번에 시도
    def _try_all():
        q = _search_one(tic, sectors, author="SPOC")
        if len(q) == 0:
            q = _search_one(tic, sectors, author=None)
        return q
    try:
        q = _with_retry(_try_all, retries=retries, backoff=backoff_sec)
        if len(q) > 0:
            return q
    except Exception:
        # 계속 진행해 섹터별 쪼개기 시도
        pass

    # 3) 섹터가 여러개인 경우, 하나씩 쪼개서 합치기
    collected = None
    if sectors:
        for s in sectors:
            def _try_one():
                q1 = _search_one(tic, [s], author="SPOC")
                if len(q1) == 0:
                    q1 = _search_one(tic, [s], author=None)
                return q1
            q1 = _with_retry(_try_one, retries=retries, backoff=backoff_sec)
            if collected is None:
                collected = q1
            else:
                collected = collected.append(q1)
    else:
        # 섹터 지정이 없을 때는 마지막으로 non-author 전체 재시도
        def _try_no_sector():
            return _search_once(tic, None, author=None)
        collected = _with_retry(_try_no_sector, retries=retries, backoff=backoff_sec)

    return collected


    # q = search_lightcurve(f"TIC {tic}", mission="TESS", sector=sectors, author="SPOC")
    # if len(q) == 0:
    #     q = search_lightcurve(f"TIC {tic}", mission="TESS", sector=sectors)
    # return q


# download_lcfiles
def download_lightcurves(tic: int, sectors: Optional[List[int]] = None,
                            timeout_sec: int = 1200, retries: int = 3, backoff_sec: float = 5.0):
    """검색 결과를 모두 다운로드하여 LightCurveFileCollection 반환"""
    sr = search_tess_lightcurves(tic, sectors, timeout_sec, retries, backoff_sec)
    return sr.download_all()


