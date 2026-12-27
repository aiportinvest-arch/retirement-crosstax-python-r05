"""1장: 값 파일의 한국판 판정 칸에 규칙을 다시 적용하고 합성 검증 값을 읽는다."""
import json
import os
import sys
from collections import Counter
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch01/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"

NAMES = {1: "맞다", -1: "맞다(−)", 2: "의미 있는 차이 없음", 0: "구분 불가"}
MEE = 0.10                                               # %p/년

def rule(d, c, s, mee=MEE):
    if abs(d) - c * s >= mee:
        return 1 if d > 0 else -1
    if abs(d) + c * s < mee:
        return 2
    return 0

rows = json.loads((ROOT / "values10" / "values10_b23v3.json").read_text(encoding="utf-8"))["rows"]
ko = [r for r in rows if r["ed"] == "ko" and r["code"] is not None]
same = sum(rule(r["d_pp_per_year"], r["c_family"], r["s_pp"]) == r["code"] for r in ko)
print(f"한국판 판정 칸 {len(ko)}개, 저장된 판정과 일치 {same}개")
for code, n in sorted(Counter(r["code"] for r in ko).items()):
    print(f"  {NAMES[code]}: {n}칸")
for mee in (0.05, 0.10, 0.20):
    cnt = Counter(rule(r["d_pp_per_year"], r["c_family"], r["s_pp"], mee) for r in ko)
    print(f"잣대 {mee:.2f}%p → 맞다 {cnt[1] + cnt[-1]}, 차이 없음 {cnt[2]}, 구분 불가 {cnt[0]}")

b8 = json.loads((ROOT / "values10" / "values10_b8.json").read_text(encoding="utf-8"))["levels"]
for lv in ("lo", "mid", "hi"):
    x = b8[lv]
    print(f"합성 검증 {lv}: {x['R']}세계 중 거짓 '맞다' {x['family_false_yes'][0]}, "
          f"방향 틀림 {x['wrong_direction'][0]}, 거짓 '차이 없음' {x['false_no_meaningful'][0]}")
