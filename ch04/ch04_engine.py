"""4장: 봉인된 harvest_gains 를 가상 로트에 부르고, C03 판정 구간 윗끝을 값 파일에서 다시 계산."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch04/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"
sys.path.insert(0, str(ROOT / "engine10"))
import numpy as np  # noqa: E402
import house10 as H  # noqa: E402
from regime_kr10 import KRRegime  # noqa: E402

# 로트 셋: (매입 연도, 시가, 원가) — 금액은 원
lots = [(0, 3_000_000, 1_500_000), (1, 4_000_000, 2_800_000), (2, 5_000_000, 5_400_000)]
acc = H.Account("taxable", "taxable", 1, 6, 1)
for y, value, cost in lots:
    acc.units[0, 0, y], acc.basis[0, 0, y] = value, cost
house = H.Household(KRRegime(["us_direct"], {"pay": 40_000_000}), {"taxable": acc}, ["us_direct"], 1, 5, {"pay": 40_000_000})
H.harvest_gains(house, 3, np.array([house.R.fs_ded]))
done = house.rec[3]["taxable"]
print(f"공제 {house.R.fs_ded / 1e4:,.0f}만, 실현이익 {(done['st'] + done['lt']).sum() / 1e4:,.0f}만")
for y in range(4):
    u, b = acc.units[0, 0, y], acc.basis[0, 0, y]
    print(f"  {y}년 로트: 시가 {u / 1e4:6,.0f}만  원가 {b / 1e4:6,.0f}만  이익 {(u - b) / 1e4:6,.0f}만")
print(f"시가 합 {acc.value()[0] / 1e4:,.0f}만 (수확 전 1,200만)")

for name in ("b23v3", "b6v3"):
    rows = json.loads((ROOT / "values10" / f"values10_{name}.json").read_text(encoding="utf-8"))["rows"]
    cells = [r for r in rows if r["q"] == "C03" and r["ed"] == "ko"]
    top = max(cells, key=lambda r: r["d_pp_per_year"] + r["c_family"] * r["s_pp"])
    print(f"{name}: 칸 {len(cells)}개, c = {cells[0]['c_family']:.2f}, 판정 코드 {sorted({r['code'] for r in cells})}")
    if name == "b23v3":
        for r in cells:
            hi = r["d_pp_per_year"] + r["c_family"] * r["s_pp"]
            print(f"  {r['cell']}: d {r['d_pp_per_year']:+.3f}  윗끝 {hi:.3f}  여유 {0.10 - hi:.3f}  30년 {r['geomean_terminal_ratio_pct']:+.1f}%")
    else:
        hi = top["d_pp_per_year"] + top["c_family"] * top["s_pp"]
        print(f"  가장 빠듯한 칸 {top['cell']}: 윗끝 {hi:.3f}, 여유 {0.10 - hi:.3f}")
