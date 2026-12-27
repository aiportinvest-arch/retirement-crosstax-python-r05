"""12장: 엔진의 사례 카드 아홉 장을 불러 완성 상태를 세고, 점검이 실제로 막는지 본다."""
import json
import os
import sys
from collections import Counter
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch12/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(root)
sys.path.insert(0, str(ROOT / "book10_tax" / "engine10"))
import cards10 as C  # noqa: E402

makers = (C.c10, C.c11, C.c12, C.c15, C.c17_card3, C.card2_ext, C.card4, C.card7_ext, C.card8)
cards = [f() for f in makers]
print("[카드 | 상태 | 범위 안 미해결 | 숫자 줄 수]")
for c in cards:
    print(f"  {c['id']:<10} {c['completeness']:<24} {str(c['open_in_scope']):<6} {len(c['numbers'])}")
n = Counter(c["completeness"] for c in cards)
print("상태별:", ", ".join(f"{s}={n[s]}" for s in C.STATES))

c11 = cards[1]
print("C11 미해결 칸 앞부분:", c11["unresolved"][:38] + "…")
fields = {k: c11[k] for k in C.FIELDS}
for label, kw in (("완성으로 바꾸기", dict(completeness="complete", open_in_scope=True)),
                  ("숫자 없이 숫자 상태", dict(completeness="numbers-with-open-items", open_in_scope=True))):
    try:
        C.card("C11", "t", "ko", fields, **kw)
        print(f"  {label}: 통과")
    except AssertionError:
        print(f"  {label}: assert 에 막힘")

screen = json.loads((ROOT / "site" / "data" / "ko" / "crosstax" / "screen.json").read_text(encoding="utf-8"))
m = Counter(x["state"] for x in screen["cards"])
print("화면 자료 카드 상태:", ", ".join(f"{k}={v}" for k, v in m.items()))
print("화면 카드 수:", len(screen["cards"]), "| 엔진 카드 수:", len(cards))
