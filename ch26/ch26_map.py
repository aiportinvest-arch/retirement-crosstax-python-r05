# 26장 (b) 값 파일의 판정 코드로 27칸 지도를 다시 센다
import json
import os
import sys
from collections import Counter
from pathlib import Path

if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch26/out/ 출력을 읽는다")
    sys.exit(2)
values = Path(os.environ["AIPORT_ROOT"]) / "book10_tax" / "values10"


def load(name):
    d = json.loads((values / f"values10_{name}.json").read_text(encoding="utf-8"))
    return d, {(r["q"], r["cell"]): r for r in d["rows"] if r["ed"] == "ko"}


(m23, b23), (m4, b4) = load("b23v3"), load("b4v3")
ROWS = [("이익 수확", b23, "C03", "k{}"), ("연금저축(6장)", b23, "C05", "k{}_pension"), ("ISA(6장)", b23, "C05", "k{}_isa"),
        ("자산 위치", b23, "C06", "k{}"), ("연금 먼저", b4, "C08", "k{}_S3"), ("비례 인출", b4, "C08", "k{}_S2"),
        ("직접 보유", b23, "C14", "k{}_us_direct"), ("ISA(15장)", b23, "C14", "k{}_isa"), ("연금저축(15장)", b23, "C14", "k{}_pension")]
WORD = {1: "맞다", -1: "맞다(작음)", 0: "불가", 2: "차이없음"}
total = Counter()
for name, table, q, cell in ROWS:
    codes = [table[(q, cell.format(k))]["code"] for k in (1, 2, 3)]
    total.update(codes)
    print(f"{name:<9} " + " | ".join(f"{WORD[c]}" for c in codes))
print("합계:", {WORD[c]: n for c, n in sorted(total.items())}, "=", sum(total.values()), "칸")

big = [(q, c, r) for (q, c), r in b23.items() if r.get("code") == 0 and abs(r["d_pp_per_year"]) >= 0.10]
print(f"'구분 불가'인데 점추정 |d| 가 잣대 0.10 이상인 칸(b23v3): {len(big)}개")
for q, c, r in sorted(big, key=lambda x: -x[2]["d_pp_per_year"])[:4]:
    print(f"  {q} {c}: d={r['d_pp_per_year']:+.3f}")
for m in (m23, m4):
    print(m["study"], "| 봉인 해시 앞 12자", m["seal_sha256"][:12], "| 봉인 시각", m["sealed_utc"])

_, var = load("b6v3")
print("[연금저축(6장) d: 기준값과 가정 변형의 최솟값~최댓값, 판정은 기준만]")
for k in (1, 2, 3):
    ds = {c.split("__")[1]: r["d_pp_per_year"] for (q, c), r in var.items() if q == "C05" and c.startswith(f"k{k}_pension__")}
    lo, hi = min(ds, key=ds.get), max(ds, key=ds.get)
    print(f" 가구{k}: 기준 {b23[('C05', f'k{k}_pension')]['d_pp_per_year']:+.3f} | {ds[lo]:+.3f}({lo}) ~ {ds[hi]:+.3f}({hi})")
