# `python -m src.cli detect --tic TICID` 식 원클릭 엔트리
## end to end orchastration
## src/cli.py


from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd

from src.utils.logging import get_logger
from src.utils.io import ensure_dir
from src.config.settings import load_pipeline_config

from src.ingest.download import load_pdcsap_lightcurves
from src.preprocess.quality_flags import filter_quality
from src.preprocess.detrend import flatten_lc
from src.preprocess.outliers import sigma_clip
from src.preprocess.merge_sectors import stitch_lightcurves
from src.detect.bls_search import run_bls
from src.detect.periodogram import save_bls_periodogram
from src.report.plots import save_raw_flatten_plots, save_phasefold_plot


logger = get_logger()


def cmd_detect(tic: int, sectors: list[int] | None):
    cfg = load_pipeline_config("configs/pipeline.yaml")

    paths = cfg.paths
    fig_dir = ensure_dir(paths["reports_figures"])
    proc_dir = ensure_dir(paths["data_processed"])

    # 1) ingest
    logger.info(f"Downloading PDCSAP lightcurves: TIC {tic}, sectors={sectors}")
    lcs = load_pdcsap_lightcurves(tic, sectors)

    # 2) preprocess
    logger.info(f"Preprocessing (quality -> flatten -> sigma-clip -> stitch)")
    lcs_q = [filter_quality(lc) for lc in lcs]
    lcs_f = [flatten_lc(lc, cfg.flatten_window_length, cfg.flatten_polyorder) for lc in lcs_q]
    lcs_c = [sigma_clip(lc, cfg.sigma_clip_sigma) for lc in lcs_f]
    lc_all = stitch_lightcurves(lcs_c)

    # 3) detect (BLS)
    logger.info("Running BLS search")
    bls_res = run_bls(
        lc_all,
        cfg.period_min_days,
        cfg.period_max_days,
        cfg.duration_fraction_min,
        cfg.duration_fraction_max,
        cfg.bls_oversample,
    )
    best_period = bls_res["best_period"]
    logger.info(f"Best period ~ {best_period:.5f} days")

    # 4) save figures
    prefix = f"TIC{tic}"
    save_raw_flatten_plots(
        raw_lc=lcs_q[0], # 대표 섹터 하나의 raw 와
        flat_lc=lcs_c[0], # flatten 비교 저장 (간단 버전)
        outdir = Path(fig_dir),
        prefix=prefix
    )
    save_bls_periodogram(bls_res["bls_obj"], Path(fig_dir) / f"{prefix}_bls.png")
    save_phasefold_plot(lc_all, best_period, Path(fig_dir), prefix)

    # 5) save summary
    df = pd.DataFrame([{
        "tic": tic,
        "best_period_days": best_period,
        "duration_at_max_power_days": bls_res["duration_at_max_power"],
        "period_at_max_power_days": bls_res["period_at_max_power"],
    }])
    out_csv = Path(proc_dir) / f"{prefix}_bls_summary.csv"
    df.to_csv(out_csv, index=False)
    logger.info(f"Saved summary -> {out_csv}")


def parse_args():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")

    det = sub.add_parser("detect", help="Run ingest -> preprocess -> BLS -> plots")
    det.add_argument("--tic", type=int, required=True)
    det.add_argument("--sectors", type=str, default=None,
                        help="Comma-separated sector list, e.g., 1,2,3")

    return ap.parse_args()


def main():
    args = parse_args()
    if args.cmd == "detect":
        sectors = None
        if args.sectors:
            sectors = [int(s.strip()) for s in args.sectors.split(",") if s.strip()]
        cmd_detect(args.tic, sectors)
    else:
        print("Use: python -m src.cli detect --tic <TIC_ID> [--sectors 1,2]")


if __name__ == "__main__":
    main()