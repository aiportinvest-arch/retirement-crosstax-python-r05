"""5장: 규칙 파일의 법 상태 표시를 읽고, KRRegime.year_tax 를 수단 하나씩 부른다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch05/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"
sys.path.insert(0, str(ROOT / "engine10"))
import numpy as np  # noqa: E402
import house10 as H  # noqa: E402
from regime_kr10 import KRRegime  # noqa: E402

R = json.loads((ROOT / "engine10" / "rules" / "rules10_kr.json").read_text(encoding="utf-8"))
print(f"규칙 기준일 {R['asof']}")
for group in ("domestic_listed_funds", "foreign_stock_gain"):
    for key, item in R[group].items():
        print(f"  {key}: 법 상태 {item['law_status']}, 확인 단계 {item['verify']}, {item['article']}")


def tax_of(kind, dist, gain, pay=70_000_000):
    """한 해: 분배 dist(투자자 몫), 실현이익 gain 인 일반 계좌의 세금."""
    reg = KRRegime([kind], {"pay": pay})
    acc = {"taxable": H.Account("taxable", "taxable", 1, 2, 1)}
    house = H.Household(reg, acc, [kind], 1, 1, {"pay": pay})
    house.idx_year[0] = np.ones(1)
    rec = house._r(0)["taxable"]
    rec["dist"][0, 0], rec["lt"][0, 0] = dist, gain
    if kind == "us_direct":
        rec["ftax"][0, 0] = dist / (1 - reg.US_WITHHOLD) * reg.US_WITHHOLD
    return reg.year_tax(house, 0)[0]


print("분배 300만 + 실현이익 1,000만 (총급여 7,000만)")
for kind in ("kr_eq", "kr_bond", "kr_fund_us", "us_direct"):
    dist = 3_000_000 * ((1 - KRRegime.US_WITHHOLD) if kind in ("kr_fund_us", "us_direct") else 1)
    print(f"  {kind:10s}: 국내 세금 {tax_of(kind, dist, 10_000_000) / 1e4:6.1f}만")
print("분배 2,000만 + 실현이익 1,000만")
for kind in ("kr_fund_us", "us_direct"):
    dist = 20_000_000 * (1 - KRRegime.US_WITHHOLD)
    print(f"  {kind:10s}: 국내 세금 {tax_of(kind, dist, 10_000_000) / 1e4:6.1f}만")
