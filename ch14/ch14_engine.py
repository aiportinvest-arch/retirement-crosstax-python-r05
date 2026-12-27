"""14장: 봉인판을 감싼 KRRegimeV3.year_tax 를 가상 가구에 직접 불러 손계산과 맞춰 본다."""
import os
import sys
from pathlib import Path
from types import SimpleNamespace

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch14/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book10_tax" / "engine10"))
import numpy as np  # noqa: E402
import regime_kr10v3 as K3  # noqa: E402
import fixed10v3  # noqa: E402


def house(dist, ftax, pay_year=0):
    z = np.zeros((1, 1))
    rec = {"dist": np.array([[dist]]), "ftax": np.array([[ftax]]), "st": z, "lt": z}
    return SimpleNamespace(K=1, acc={"taxable": None}, rec={pay_year: {"taxable": rec}}, idx_year={0: np.ones(1)})


def run(mode, dist, ftax):
    K3.FTC_MODE = mode
    r = K3.KRRegimeV3(["kr_fund_us"], {"pay": 40_000_000, "nps": 10_000_000})
    tax = float(r.year_tax(house(dist, ftax), 0)[0])
    carry = getattr(r, "_ftc_carry", None)
    return tax, None if carry is None else float(carry[0])


print("[세전 배당 100만 원: 펀드가 15만 원 내고 85만 원 지급]")
for mode in ("approx", "none"):
    tax, carry = run(mode, 850_000.0, 150_000.0)
    print(f"  {mode:<6} 투자자 세금 {tax:>10,.0f}원 | 이월 {'-' if carry is None else format(carry, ',.0f')}")

print("[세전 배당 4,000만 원: 2,000만 원 문턱을 넘는 해]")
for mode in ("approx", "none"):
    tax, carry = run(mode, 34_000_000.0, 6_000_000.0)
    print(f"  {mode:<6} 투자자 세금 {tax:>12,.0f}원 | 이월 {'-' if carry is None else format(carry, ',.0f')}")

print("[배당 조정계수]")
base = np.array([1e7, 3e7, 7e7, 1.2e8, 2e8, 4e8, 8e8, 2e9])
print("  " + " ".join(f"{c:.2f}" for c in K3._coef(base)))
rows = fixed10v3.c13_card1()["rows"]
print("흐름표 행 수:", len(rows), "| 숫자 예시가 있는 행:", sum(r["numbers"].startswith("배당") for r in rows))
