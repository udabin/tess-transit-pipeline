# raw/flatten/phase-fold/BLS 플롯
## src/report/plots.py


from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt
from lightkurve import LightCurve


def save_raw_flatten_plots(raw_lc: LgithCurve, flat_lc: LightCurve, outdir: Path, prefix: str):
    outdir.mkdir(parents=True, exist_ok=True)

    # raw
    fig1 = raw_lc.plot(label="RAW")
    fig1.savefig(outdir / f"{prefix}_raw.png", dpi=150, bbox_inches="tight")
    plt.close(fig1)

    # flatten
    fig2 = flat_lc.plot(label="FLATTEN")
    fig2.savefig(outdir / f"{prefix}_flatten.png", dpi=150, bbox_inches="tight")
    plt.close(fig2)


def save_phasefold_plot(lc: LightCurve, period: float, outdir: Path, prefix: str):
    pf = lc.fold(period=period)
    fig = pf.plot()
    fig.savefig(outdir / f"{prefix}_phasefold.png", dpi=150, bbox_inches= "tight")
    plt.close(fig)