# 후보 테이블+플롯 -> PDF/HTML
# PDF 리포트 생성
## src/report/build_report.py


from __future__ import annotations
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm