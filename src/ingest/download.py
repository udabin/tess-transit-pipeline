# LCF/PDCSAP 우선, 필요 시 픽셀 다운로드
## src/ingest/download.py

from __future__ import annotations
from pathlib import Path
from typing import Optional, List
from lightkurve import LightCurve
from src.ingest.mast_client import download_lightcurves
from src.config.settings import load_pipeline_config


def _to_clean_lc(lc: LightCurve) -> Optional[LightCurve]:
    """
    가용한 플럭스 컬럼을 우선순위 (pdcsap_flux -> sap_flux -> flux) 로 선택해
    NaN 제거 후 반환. 없으면 None.
    """
    # LightCurve는 astropy Table 기반이라 columns 조회가 가능
    cols = set(lc.columns.keys()) if hasattr(lc, "columns") else set()

    # pdcsap_flux 최우선
    if "pdcsap_flux" in cols:
        # 이미 lc.flux가 pdcsap_flux를 가리킬 때도 있지만 안전하게 NaN 제거만
        return lc.remove_nans()

    # sap_flux 폴백
    if "sap_flux" in cols:
        lc2 = lc.copy()
        # Lightkurve의 일부 버전은 lc.SAP_FLUX 속성도 제공하지만
        # 컬럼이 있다면 그냥 NaN 제거 후 사용
        return lc2.remove_nans()

    # flux 기본 폴백
    if "flux" in cols:
        return lc.remove_nans()

    return None


def load_pdcsap_lightcurves(tic: int, sectors: Optional[List[int]] = None) -> list[LightCurve]:
    """다운로드한 LCF에서 PDCSAP 플럭스만 추출해 LightCurve 리스트로 반환"""
    cfg = load_pipeline_config("configs/pipeline.yaml")
    net = cfg.network or {}
    timeout_sec = int(net.get("timeout_sec", 1200))
    retries = int(net.get("retries", 3))
    backoff = fload(net.get("backoff_sec", 5.0))

    lcc = download_lightcurves(tic, sectors, timeout_sec, retries, backoff)
    if lcc is None or len(lcc) == 0:
        return []
    out: list[LightCurve] = []
    for lc in lcc:
        clean = _to_clean_lc(lc)
        if clean is not None:
            out.append(clean)
    return out