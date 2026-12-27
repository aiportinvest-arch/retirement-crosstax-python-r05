# 26장 (a) 화면의 '내 상황' 거르기를 파이썬으로 다시 쓴다 (상황·꼬리표는 화면 파일에서 읽음)
import json
import os
import re
import sys
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch26/out/ 출력을 읽는다")
    sys.exit(2)
site = Path(os.environ["AIPORT_ROOT"]) / "site"
screen = json.loads((site / "data" / "ko" / "crosstax" / "screen.json").read_text(encoding="utf-8"))
js = (site / "lab" / "crosstax.js").read_text(encoding="utf-8")
block = js[js.index("var TAGS"):]
block = block[block.index("ko:") + 3:block.index("en:")].strip().rstrip(",")
TAGS = json.loads(block)                       # 한국어판 꼬리표 표
KEYS = ("w", "s", "a")


def keep(tags, picked):
    for i, key in enumerate(KEYS):
        want = picked.get(key, "all")
        if want != "all" and tags[i] and want not in tags[i] and "any" not in tags[i]:
            return False
    return True


def filtered(picked):
    return [i for i in range(len(screen["situations"])) if keep(TAGS[i], picked)]


def questions(idx, picked):
    if not picked:                       # 아무것도 고르지 않으면 화면은 거르지 않는다
        return [q["id"] for q in screen["questions"]]
    return sorted({q for i in idx for q in screen["situations"][i]["q"]})


print("상황 수:", len(screen["situations"]), "| 질문 수:", len(screen["questions"]))
for picked in ({}, {"w": "kr"}, {"w": "kr", "a": "retire"}, {"w": "us"}, {"s": "uscit"}, {"a": "crypto"}):
    idx = filtered(picked)
    label = " ".join(f"{k}={v}" for k, v in picked.items()) or "(고르지 않음)"
    print(f"{label:<18} 상황 {len(idx)}개 {idx} → 질문 {len(questions(idx, picked))}개")
linked = {q for s in screen["situations"] for q in s["q"]}
never = [q["id"] for q in screen["questions"] if q["id"] not in linked]
print("어느 상황에도 안 걸리는 질문:", never)
