"""6장: 값 파일에서 혜택 계좌 비교(C05 한국판)를 읽어 판정 구간을 다시 만든다."""
import json
import math
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch06/out/ 출력을 읽는다")
    sys.exit(2)
VAL = Path(root) / "book10_tax" / "values10"


def rows(name):
    data = json.loads((VAL / name).read_text(encoding="utf-8"))
    return [r for r in data["rows"] if r["ed"] == "ko" and r["q"] == "C05"]


print("칸 | d | 판정 구간 | 30년 비율 | 판정")
for r in rows("values10_b23v3.json"):
    d, s, c = r["d_pp_per_year"], r["s_pp"], r["c_family"]
    lo, hi = d - c * s, d + c * s
    mine = "맞다" if abs(d) - c * s >= 0.10 else "구분 불가"
    ratio = (math.exp(30 * d / 100) - 1) * 100
    print(f"{r['cell']:10s} {d:.3f} [{lo:+.3f}, {hi:+.3f}] "
          f"{ratio:+.1f}% {mine}")
    assert r["label"].startswith(mine)
    assert abs(ratio - r["geomean_terminal_ratio_pct"]) < 0.05
    f = r["flags"]
    print(f"           금융소득 2,000만 넘은 경로: 혜택 {f['A']:.0%} "
          f"일반 {f['B']:.0%}")

print("민감도 d(연 %p): 기준 → 환급 소비 / 문턱 물가 연동 / 지방세")
sens = {r["cell"]: r["d_pp_per_year"] for r in rows("values10_b6v3.json")}
for r in rows("values10_b23v3.json"):
    cell = r["cell"]
    print(f"{cell:10s} {r['d_pp_per_year']:.3f} → "
          f"{sens[cell + '__refund_consumed']:+.3f} / "
          f"{sens[cell + '__kr_index']:+.3f} / "
          f"{sens[cell + '__local_tax']:+.3f}")
