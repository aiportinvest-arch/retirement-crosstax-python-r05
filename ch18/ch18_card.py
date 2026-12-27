"""18장: 미해결 카드 c17_card3 를 불러 확인된 칸과 못 한 칸을 나눠 본다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch18/out/ 출력을 읽는다")
    sys.exit(2)
ENG = Path(os.environ["AIPORT_ROOT"]) / "book10_tax" / "engine10"
sys.path.insert(0, str(ENG))

import cards10

c = cards10.c17_card3()
print("상태:", c["completeness"], "/ 범위 안 미해결:", c["open_in_scope"])
print("숫자 목록 길이:", len(c["numbers"]))
print("\n[칸 12개 가운데 '미해결' 또는 '못 찾음'이 적힌 칸]")
for f in cards10.FIELDS:
    if "못 찾" in c[f] or "미해결" in c[f] or f == "unresolved":
        print("  -", f)
print("\n[unresolved 칸의 쟁점]")
for i, item in enumerate(c["unresolved"].split(";"), 1):
    print(f"  {i}. {item.strip()[:40]}")

us = json.loads((ENG / "rules" / "rules10_us.json").read_text(encoding="utf-8"))
print("\n[미국 규칙 파일 " + us["asof"] + "]")
print("  비거주 외국인 원천징수:", us["nra_withholding"]["value"], us["nra_withholding"]["article"])
ew = us["early_withdrawal"]["value"]
print(f"  조기 인출 추가세: {ew['rate']} ({ew['age']}세 전)")
print("  RMD 개시 나이:", us["rmd_age"]["value"].split(";")[0] + ")")
print("  Roth:", us["roth"]["article"])
kr = json.loads((ENG / "rules" / "rules10_kr.json").read_text(encoding="utf-8"))
pp = kr["treaty_us"]["private_pension"]
print("\n[한국 규칙 파일] 사적연금:", pp["value"], "(" + pp["article"] + ")")

for name in ("c15", "c17_card3", "card8", "c11"):
    card = getattr(cards10, name)()
    print(f"  {card['id']:<10} {card['completeness']}")
