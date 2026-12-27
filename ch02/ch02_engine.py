"""2장: v1→v3 값 대조, 민감도, 그리고 가상 시장에서 v3 엔진을 직접 돌린다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch02/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"
sys.path.insert(0, str(ROOT / "engine10"))
import numpy as np  # noqa: E402
import q10v3  # noqa: E402
import regime_kr10v3 as V3  # noqa: E402


def load(name):
    rows = json.loads((ROOT / "values10" / f"values10_{name}.json").read_text(encoding="utf-8"))["rows"]
    return {r["cell"]: r for r in rows if r["q"] == "C01" and r["ed"] == "ko"}


v1, v3, sens = load("b23"), load("b23v3"), load("b6v3")
print("칸        1차 d    v3 d    30년   공제없음 d")
for cell, r in v3.items():
    none = sens.get(f"{cell}__ftc_none", {}).get("d_pp_per_year")
    tail = f"{none:8.3f}" if none is not None else "       -"
    print(f"{cell:8s} {v1[cell]['d_pp_per_year']:7.3f} {r['d_pp_per_year']:7.3f} "
          f"{r['geomean_terminal_ratio_pct']:6.1f}% {tail}")

# 가상 시장: 모든 달이 같은 수익(원화 기준), 물가 월 0.2%
M, K = q10v3.MONTHS, 1
const = lambda v: np.full(M, v)  # noqa: E731
ret = {"kr_eq": (0.004, 0.0015), "kr_fund_us": (0.006, 0.0012), "kr_bond": (0.0, 0.003)}
kinds = list(ret)
price = np.stack([const(ret[k][0]) for k in kinds], axis=1)[None, :, :]
income = np.stack([const(ret[k][1]) for k in kinds], axis=1)[None, :, :]
cpi = const(0.002)[None, :]
comps = {c["cell"]: c for c in q10v3.comparisons() if c["q"] == "C01" and c["ed"] == "ko"}
for cell in ("k1_60_40", "k3_60_40"):
    c = comps[cell]
    free = q10v3.simulate(c["B"], c["hk"], price, income, cpi)[0]
    for mode in ("approx", "none"):
        V3.FTC_MODE = mode
        taxed = q10v3.simulate(c["A"], c["hk"], price, income, cpi)[0]
        d = (np.log(taxed) - np.log(free)) / q10v3.YEARS * 100
        label = "공제 있음" if mode == "approx" else "공제 없음"
        print(f"가상 {cell} {label}: 세금 없음 {free / 1e8:.2f}억, 일반 계좌 {taxed / 1e8:.2f}억, d {d:+.3f}%p")
V3.FTC_MODE = "approx"
