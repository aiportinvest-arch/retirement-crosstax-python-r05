"""16장: 사례 카드 c15, 한국 규칙 파일의 환산일 칸, 엔진의 vehicle 함수를 직접 부른다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch16/out/ 출력을 읽는다")
    sys.exit(2)
ENG = Path(os.environ["AIPORT_ROOT"]) / "book10_tax" / "engine10"
sys.path.insert(0, str(ENG))

import pandas as pd

import cards10
import q10

card = cards10.c15()
n = card["numbers"][0]
print("카드 상태:", card["completeness"], "/ 범위 안 미해결:", card["open_in_scope"])
print("판 표시  :", card["edition"])
print(f"이익 {n['usd_gain_total']:.0f} = 현지 {n['local_currency_part']:.0f}"
      f" + 환율 {n['fx_part']:.0f} (교차항 {n['cross_term_assigned_to_local']:.0f}은 현지 몫 안)")

rules = json.loads((ENG / "rules" / "rules10_kr.json").read_text(encoding="utf-8"))
fx = rules["foreign_stock_gain"]["fx_conversion_date"]
print("\n[한국 규칙 파일 " + rules["asof"] + "]")
print("  환산일 값    :", fx["value"])
print("  조문         :", fx["article"])
print("  검증 표시    :", fx["verify"])

# 가상 패널 두 달: 달러 가격 +2%, 0% / 배당 0.2% / 환율 +3%, -3%
panel = pd.DataFrame({"P_US_EQ_USD": [0.02, 0.00], "I_US_EQ_USD": [0.002, 0.002],
                      "FX": [0.03, -0.03]})
price, income = q10.vehicle(panel, "us_direct")
print("\n[vehicle: 원화 수익으로 바꾼 값]")
for i in range(len(panel)):
    print(f"  {i + 1}월: 달러 {panel.P_US_EQ_USD[i]:+.2%}, 환율 {panel.FX[i]:+.2%}"
          f" -> 원화 가격 {price[i]:+.3%}, 분배 {income[i]:.3%}")
same = q10.vehicle(panel, "kr_fund_us")[0]
print("국내 펀드와 직접 보유의 가격 수익이 같은가:", bool((same == price).all()))
