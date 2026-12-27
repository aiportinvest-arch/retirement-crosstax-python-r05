"""15장: 규칙 가정을 바꾼 값 파일(b6v3)에서 d 의 부호와 크기가 어떻게 바뀌는지 본다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch15/out/ 출력을 읽는다")
    sys.exit(2)
VAL = Path(root) / "book10_tax" / "values10"


def load(name):
    return json.loads((VAL / name).read_text(encoding="utf-8"))["rows"]


base = {r["cell"]: r["d_pp_per_year"] for r in load("values10_b23v3.json") if r["q"] == "C14" and r["ed"] == "ko"}
var = {}
for r in load("values10_b6v3.json"):
    if r["q"] == "C14" and r["ed"] == "ko":
        cell, v = r["cell"].split("__")
        var.setdefault(v, {})[cell] = r["d_pp_per_year"]

order = ["ftc_none", "kr_index", "local_tax", "block6", "block24"]
print("칸            기준  공제0   연동   지방   6개월  24개월")
for cell, d in base.items():
    print(f"{cell:<12} {d:+.3f} " + " ".join(f"{var[v][cell]:+.3f}" for v in order))
print("[가정 때문에 부호가 바뀐 칸]")
for v in order:
    flip = [c for c, d in base.items() if d * var[v][c] < 0]
    print(f"  {v:<9} {len(flip)}칸: {', '.join(flip) if flip else '없음'}")
gap = [var["ftc_none"][c] - base[c] for c in base if c.endswith("us_direct")]
print("직접 보유의 '공제 없음 - 기준':", " ".join(f"{g:+.3f}" for g in gap))
