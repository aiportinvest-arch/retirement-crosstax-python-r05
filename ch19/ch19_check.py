"""19장: 신고표 c18_report, PFIC 예시 c18_pfic, 임대주택 card4, 보강 값 e2 를 읽는다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch19/out/ 출력을 읽는다")
    sys.exit(2)
BOOK = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"
sys.path.insert(0, str(BOOK / "engine10"))

import cards10
import fixed10
import fixed10b

for r in fixed10b.c18_report()["rows"]:
    print(f"{r['rule']:<14} 세금과 연결: {r['taxes_income']}")

rows = {(r["years"], r["growth"]): r for r in fixed10.c18_pfic()["rows"]}
for y in (5, 10, 20):
    r = rows[(y, 0.05)]
    print(f"{y:2d}년 5%: 초과분배 ${r['tax_excess_distribution']:,}"
          f" ({r['excess_dist_share_of_gain']:.0%}), 시가평가 ${r['tax_mark_to_market_undiscounted']:,},"
          f" 미국펀드 ${r['tax_us_fund_ltcg15']:,}")

c4 = cards10.card4()
print("card4:", c4["completeness"], f"-> {c4['numbers'][0]['korean_tax']:,}원")

vals = json.loads((BOOK / "values10" / "values10_enrich.json").read_text(encoding="utf-8"))["e2"]
print("\n[보강 값 e2: 세금 몫 중앙값, 배당 2%]")
names = [("etf", "미국 상장 ETF"), ("1291_i0.07", "1291(이자 7%)"),
         ("1291_i0.04", "1291(이자 4%)"), ("1296", "시가평가 1296"), ("qef", "QEF")]
for prof, label in (("mid", "중간 소득"), ("high", "높은 소득")):
    cells = []
    for key, name in names:
        share = vals[f"EU4_y0.02_{prof}_{key}"]["tax_share"]
        cells.append(f"  {name}: {share['q50']:.1%} (평균 {share['mean']:.1%})")
    print(label)
    print("\n".join(cells))
print("\n경로 수:", vals["EU4_y0.02_mid_etf"]["tax_share"]["n"])
