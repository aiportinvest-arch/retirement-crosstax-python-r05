"""15장: 값 파일의 d·s·c 로 30년 환산과 판정을 다시 계산해 라벨을 대조한다."""
import json
import math
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch15/out/ 출력을 읽는다")
    sys.exit(2)
VAL = Path(root) / "book10_tax" / "values10"
MEE = 0.10                                   # 잣대(%p/년)
NAME = {"us_direct": "직접 보유", "isa": "ISA", "pension": "연금저축"}
CODE = {1: "맞다(A)", -1: "맞다(B)", 2: "차이 없음", 0: "구분 불가"}


def judge(d, s, c):
    low, high = abs(d) - c * s, abs(d) + c * s
    if low >= MEE:
        return 1 if d > 0 else -1
    return 2 if high < MEE else 0


rows = [r for r in json.loads((VAL / "values10_b23v3.json").read_text(encoding="utf-8"))["rows"]
        if r["q"] == "C14" and r["ed"] == "ko"]
print("칸 | d | 30년 환산 | 판정 구간 | 판정")
for r in rows:
    hk, kind = r["cell"].split("_", 1)
    d, s, c = r["d_pp_per_year"], r["s_pp"], r["c_family"]
    ratio = (math.exp(30 * d / 100) - 1) * 100
    assert abs(ratio - r["geomean_terminal_ratio_pct"]) < 1e-6
    code = judge(d, s, c)
    assert code == r["code"]
    print(f"{hk} {NAME[kind]}|{d:+.3f}|{ratio:+.1f}%|[{d - c * s:+.3f},{d + c * s:+.3f}]|{CODE[code]}")
print("가족 기준 c:", round(rows[0]["c_family"], 3), "| 칸 수:", len(rows))
print("대조: 30년 환산 9칸과 판정 9칸이 값 파일과 같다")
