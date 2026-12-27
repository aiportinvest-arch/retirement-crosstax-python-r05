"""15장: 세 갈래를 가르는 엔진 함수(gross_up·cap·terminal_value)를 가상 입력으로 부른다."""
import os
import sys
from pathlib import Path
from types import SimpleNamespace as NS

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch15/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book10_tax" / "engine10"))
import numpy as np  # noqa: E402
import q10  # noqa: E402
from regime_kr10 import KRRegime  # noqa: E402

cells = [c for c in q10.comparisons() if c["q"] == "C14" and c["ed"] == "ko"]
print("C14 한국판 비교", len(cells), "칸 | 기준:", cells[0]["B"].name, "| 가구:", sorted({c["hk"] for c in cells}))

h = NS(K=1, idx_year={0: np.ones(1)})
g = np.array([4_000_000.0])
for pay in (40_000_000, 70_000_000):
    C, refund, rest = KRRegime(["kr_fund_us"], {"pay": pay}).gross_up(h, NS(name="pension"), g, 0)
    print(f"연금저축 총급여 {pay // 10000:,}만: 납입 {C[0]:,.0f} 환급 {refund[0]:,.0f} 남는 돈 {int(round(float(rest[0]))):,}")

isa = KRRegime(["kr_fund_us"], {"pay": 1})
for year, paid in ((0, 0.0), (2, 45e6), (6, 99e6)):
    C, _, over = isa.cap(h, NS(name="isa", extra={}, contrib=np.array([paid])), np.array([30e6]), year)
    print(f"ISA {year}년차 누적 {paid / 1e4:,.0f}만: 3,000만 중 넣는 돈 {C[0] / 1e4:,.0f}만, 넘침 {over[0] / 1e4:,.0f}만")

print("[30년 끝: 평가액 3억, 미실현이익 1.5억, 25년 균등 실현]")
for kind in ("kr_fund_us", "us_direct"):
    acct = NS(value=lambda: np.array([3e8]), unrealized=lambda: np.array([[1.5e8]]), contrib=np.array([1.5e8]))
    house = NS(K=1, acc={"taxable": acct}, cum_cpi=np.ones(1))
    net = KRRegime([kind], {"pay": 7e7, "nps": 1.2e7}).terminal_value(house)[0]
    print(f"  {kind:<11} 세후 {net:,.0f}원 (세금 {3e8 - net:,.0f}원)")
