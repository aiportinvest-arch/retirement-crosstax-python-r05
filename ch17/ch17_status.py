"""17장: 지위 사실표 c16_status 와 두 나라 규칙 파일의 지위 항목을 읽어 대조한다."""
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch17/out/ 출력을 읽는다")
    sys.exit(2)
ENG = Path(os.environ["AIPORT_ROOT"]) / "book10_tax" / "engine10"
sys.path.insert(0, str(ENG))

import fixed10b

res = fixed10b.c16_status()
print("출력 종류:", res["output"], "/ 법 상태:", res["law_status"], "/ 행 수:", len(res["rows"]))
for r in res["rows"]:
    print(f"  {r['status']:<14} -> {r['used_for']}")

groups = {r["status"].split("(")[0] for r in res["rows"]}
print("괄호를 뺀 지위 이름 수:", len(groups))

us = json.loads((ENG / "rules" / "rules10_us.json").read_text(encoding="utf-8"))
kr = json.loads((ENG / "rules" / "rules10_kr.json").read_text(encoding="utf-8"))
print("\n[미국 규칙 파일 " + us["asof"] + "] residency 검증 표시:", us["residency"]["verify"])

tb = kr["treaty_us"]["tiebreak"]
print("[한국 규칙 파일 " + kr["asof"] + "] 조약 거주 결정 순서(" + tb["article"] + ")")
for i, step in enumerate(tb["value"], 1):
    print(f"  {i}. {step}")
print("사실표 문장 안에 같은 순서가 있는가:",
      all(s.split()[-1] in res["rows"][2]["basis"] for s in tb["value"]))

sc = kr["treaty_us"]["saving_clause"]
print("\n시민권 유보:", sc["article"], "/", sc["value"])
for key in ("inheritance_scope", "gift_scope"):
    item = kr["inheritance_gift"][key]
    print(f"{key}: {item['article']} - {item['value']}")
