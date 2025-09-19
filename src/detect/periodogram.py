# BLS 파워, SDE 계산, 시각화
## src/detect/periodogram.py


from __future__ import annotations
from pathlib import Path
import matplotlib.pyplot as plt
from lightkurve.periodogram import BoxLeastSquaresPeriodogram


def save_bls_periodogram(pg: BoxLeastSquaresPeriodogram, outpath: Path):
    fig = pg.plot()
    fig.savefig(outpath, dpi=150, bbox_inches="tight")
    plt.close(fig)