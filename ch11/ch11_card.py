"""11장: 사례 카드 C10 을 엔진에서 불러, 규칙 파일·화면 자료와 맞는지 본다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch11/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(root)
sys.path.insert(0, str(ROOT / "book10_tax" / "engine10"))
import cards10  # noqa: E402

c = cards10.c10()
print("카드:", c["id"], "| 완성 상태:", c["completeness"], "| 범위 안 미해결:", c["open_in_scope"])
print("열두 칸:", len(cards10.FIELDS), "칸 모두 있음" if all(k in c for k in cards10.FIELDS) else "빠짐")
print("[숫자 칸]")
for n in c["numbers"]:
    key = "tax" if "tax" in n else "taxable_gain"
    print(f"  {n['case']}: {key} = {n[key]:,.0f}")

rules = json.loads((ROOT / "book10_tax" / "engine10" / "rules" / "rules10_us.json").read_text(encoding="utf-8"))
r = rules["home_sale_exclusion"]
print("규칙 파일 §121:", r["value"]["single"], r["value"]["joint"], "|", r["value"]["test"], "| 법 상태", r["law_status"])
assert c["numbers"][1]["taxable_gain"] == max(400_000 - r["value"]["joint"], 0)
assert c["numbers"][2]["taxable_gain"] == 400_000 - r["value"]["single"]
print("대조: 카드의 미국 두 숫자 = 규칙 파일 한도로 다시 뺀 값")

screen = json.loads((ROOT / "site" / "data" / "ko" / "crosstax" / "screen.json").read_text(encoding="utf-8"))
q = next(x for x in screen["questions"] if x["id"].startswith("C10"))
card = next(x for x in screen["cards"] if x["name"] == "사는 집을 팔 때")
print("화면 질문:", q["name"], "|", q["out"])
print("화면 숫자 줄:", q["nums"])
print("화면 카드 상태:", card["state"], "|", card["issue"])
