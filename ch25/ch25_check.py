# 25장 (b) 화면 자료와 규칙 파일에서 동아시아가 어디에 있는지 센다
import json
import os
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch25/out/ 출력을 읽는다")
    sys.exit(2)
root = Path(os.environ["AIPORT_ROOT"])
screen = json.loads((root / "site" / "data" / "ko" / "crosstax" / "screen.json").read_text(encoding="utf-8"))
names = ("일본", "중국", "대만", "홍콩", "싱가포르")

card = next(q for q in screen["questions"] if q["id"] == "A1")
print("화면 질문 A1:", card["name"], "| 탭", card["topic"], "| 형태", card["out"], "| 장", card["ch"])
print(" 판정 칸:", len(card["words"]), "| 숫자 지도:", card["map"])
print(" A1을 가리키는 '내 상황':", sum("A1" in s["q"] for s in screen["situations"]), "개")

unver = [u for u in screen["unver"] if any(n in u for n in names + ("한일",))]
print("화면의 '확인하지 못한 것' 중 동아시아:", len(unver), "/", len(screen["unver"]))
for u in unver:
    print(" -", u)

rules = json.loads((root / "book10_tax" / "engine10" / "rules" / "rules10_us.json").read_text(encoding="utf-8"))
listed = rules["treaties_in_force_list"]["value"]
for n in names:
    print(f" 미국 조약 목록에서 {n}: {'있음' if n in listed else '없음'}")

hit = sorted(p.name for p in (root / "book10_tax" / "engine10").glob("*.py")
             if any(n in p.read_text(encoding="utf-8") for n in names[2:] + ("일본",)))
print("연구 파이썬 파일 중 일본·대만·홍콩·싱가포르를 언급한 것:", len(hit), hit)
