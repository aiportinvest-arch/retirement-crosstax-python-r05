"""20장: c19_nrnc 와 세율표 파일, 증여 예시 k6, 증여·상속 비교 값 e3 를 읽는다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch20/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"])
BOOK = ROOT / "book10_tax"
sys.path.insert(0, str(BOOK / "engine10"))

import fixed10

tax = json.loads((ROOT / "book5" / "data" / "statutes" / "us_tax_2026-01-01.json").read_text(encoding="utf-8"))
eg = tax["estate_gift"]
base = dict(eg["rate_schedule"]["base_tax"])
print("$60,000 구간 바닥 잠정세:", base[60000], "/ $1,000,000:", base[1000000])
print("시민·domicile 기본 공제(2026):", f"${eg['basic_exclusion_amount_2026']['value']:,}")

res = fixed10.c19_nrnc()
for r in res["rows"]:
    print(f"${r['us_situs_stock']:>9,}: 상속세 ${r['estate_tax_before_treaty']:>9,}"
          f" 평균 {r['avg_rate']:.1%} 신고 {r['filing_required']}")
print("계산하지 않은 것:", res["not_computed"].split(",")[0])

print("\n[증여 예시 k6: 한 번에 vs 10년마다 네 번]")
for r in fixed10.k6()["rows"]:
    print(f"  {r['total_gift']:>11,}원: {r['tax_once_at_30']:>11,} / {r['tax_four_times_0_10_20_30']:>11,}")

e3 = json.loads((BOOK / "values10" / "values10_enrich.json").read_text(encoding="utf-8"))["e3"]
print("\n[보강 값 e3: 증여 총세금 - 상속 총세금, 중앙값]")
for key in ("EU6_low_basis_small_estate", "EU6_low_basis_large_estate", "EU6_loss_stock"):
    v = e3[key]
    print(f"  {key[4:]:<22} 증여 {v['gift']['q50']:>11,.0f}  상속 {v['bequest']['q50']:>11,.0f}"
          f"  차이 {v['diff']['q50']:>11,.0f}")
