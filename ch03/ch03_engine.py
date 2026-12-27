"""3장: 값 파일의 분배 칸을 읽고, v3 엔진을 가상 시장에서 분배율만 바꿔 돌린다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch03/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"
sys.path.insert(0, str(ROOT / "engine10"))
import numpy as np  # noqa: E402
import q10v3  # noqa: E402


def load(name):
    rows = json.loads((ROOT / "values10" / f"values10_{name}.json").read_text(encoding="utf-8"))["rows"]
    return {r["cell"]: r for r in rows if r["q"] == "C02" and r["ed"] == "ko"}


base, sens = load("b23v3"), load("b6v3")
print("칸      d      문턱 넘은 경로  물가연동  지방세")
for cell, r in base.items():
    a = sens[f"{cell}__kr_index"]["d_pp_per_year"]
    b = sens[f"{cell}__local_tax"]["d_pp_per_year"]
    print(f"{cell:6s} {r['d_pp_per_year']:6.3f}  {r['flags']['A'] * 100:8.0f}%   {a:7.3f}  {b:7.3f}")

# 가상 시장: 총수익 월 0.7%(그 가운데 시장 배당 0.15%), 물가 월 0.2%
M = q10v3.MONTHS
price = np.full((1, M, 1), 0.0055)
income = np.full((1, M, 1), 0.0015)
cpi = np.full((1, M), 0.002)
comps = [c for c in q10v3.comparisons() if c["q"] == "C02" and c["ed"] == "ko"]
for c in comps:
    va = q10v3.simulate(c["A"], c["hk"], price, income, cpi)[0]
    years_over = q10v3.simulate.last_flags["fin_over_threshold_years"][0]
    vb = q10v3.simulate(c["B"], c["hk"], price, income, cpi)[0]
    d = (np.log(va) - np.log(vb)) / q10v3.YEARS * 100
    print(f"가상 {c['cell']}: d {d:+.3f}%p, 문턱 넘은 해 {int(years_over):2d}년")
