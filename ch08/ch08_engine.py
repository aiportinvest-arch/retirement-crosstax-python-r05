"""8장: 은퇴 뒤 세율을 정하는 엔진 함수(v1·v3)를 가상 연금액으로 직접 부른다."""
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch08/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book10_tax" / "engine10"))
import numpy as np  # noqa: E402
import regime_kr10 as K  # noqa: E402
import regime_kr10v3 as V3  # noqa: E402

v1 = K.KRRegime(["kr_fund_us"], {"pay": 40e6, "nps": 10e6})
avg = (5 * 0.05 + 10 * 0.04 + 10 * 0.03) / 25
amounts = np.array([6e6, 12e6, 15e6, 15.1e6, 24e6, 40e6])
for nps in (0.0, 10e6, 20e6):
    base = np.full_like(amounts, nps)
    a = v1._pension_tax(amounts, base)
    b = V3.incremental_tax(base, amounts, 0 * amounts, avg)
    print(f"국민연금 {nps/1e4:,.0f}만 원 — 사적연금: v1 / v3 (만 원, 실효율)")
    for w, x, y in zip(amounts, a, b):
        print(f"  {w/1e4:6,.0f} : {x/1e4:7.1f} ({x/w:5.1%}) / "
              f"{y/1e4:7.1f} ({y/w:5.1%})")

tot = np.array([10e6, 20e6, 30e6, 50e6])
ded = V3.pension_deduction(tot)
print("총연금액 → 연금소득공제(만 원)")
for t, d in zip(tot, ded):
    print(f"  {t/1e4:,.0f} → {d/1e4:,.0f}")
