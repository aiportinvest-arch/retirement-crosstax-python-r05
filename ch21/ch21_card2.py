# 21장 (b) 연구 코드의 고정 예시와 사례 카드 2를 직접 불러 확인한다
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch21/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(os.environ["AIPORT_ROOT"]) / "book10_tax" / "engine10"))

import cards10            # noqa: E402
import fixed10v3 as F     # noqa: E402

res = F.card2_interest()
print("예시 id:", res["id"], "/", res["version"])
for r in res["rows"]:
    print(f" 다른 소득 ${r['other_us_income']:>9,.0f} | 미국 세액 ${r['us_tax_total']:>8,.0f} | 한도 ${r['s904_limit']:>8,.2f}"
          f" | 사용 ${r['credit_used']:>7,.2f} | 이월 ${r['unused_this_year_carryable']:>7,.2f}")

print("가상 입력: 다른 소득 $20,000, 이자만 바꿈")
for inc in (3_000.0, 7_500.0, 30_000.0):
    tax, lim, used, rest = F._us_ftc(20_000.0, inc, 0.12 * inc)
    print(f" 이자 ${inc:>7,.0f}: 원천세 ${0.12 * inc:>6,.0f} 한도 ${lim:>8,.2f} 이월 ${rest:>7,.2f}")

card = cards10.card2_ext()
print("카드:", card["id"], "| 완성 상태:", card["completeness"], "| 범위 안 미해결:", card["open_in_scope"])
print("숫자 예시 칸 수:", len(card["numbers"]))
for i, item in enumerate(card["unresolved"].split(", "), 1):
    print(f" 미해결 {i}: {item.split('(')[0]}")
