"""9장: 값 파일(b4v3)의 한국판 여섯 비교를 읽어 판정 구간을 다시 만든다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch09/out/ 출력을 읽는다")
    sys.exit(2)
path = Path(root) / "book10_tax" / "values10" / "values10_b4v3.json"
rows = [r for r in json.loads(path.read_text(encoding="utf-8"))["rows"]
        if r["ed"] == "ko"]
print("칸 | d(시작 자산 %) | 판정 구간 | 부족 경로 A, B")
for r in rows:
    d, s, c = r["d_pct_of_W0"], r["s_pp"], r["c_family"]
    lo, hi = d - c * s, d + c * s
    ok = "맞다" if abs(d) - c * s >= 2.0 else "구분 불가"
    assert r["label"].startswith(ok)
    f = r["flags"]
    print(f"{r['cell']:6s} {d:5.1f} [{lo:+5.1f}, {hi:+5.1f}] "
          f"{f['short_share_A']:.1%} {f['short_share_B']:.1%}")
print("감도(차이, 시작 자산 %): 기준 / 외국세 공제 없음 / 상속인 3%")
for r in rows:
    f = r["flags"]
    print(f"{r['cell']:6s} {r['d_pct_of_W0']:5.1f} / "
          f"{f['d_ftc_none']*100:5.1f} / "
          f"{f['d_heir_sensitivity']['heir_0.03']*100:5.1f}")
assert all(r["d_pct_of_W0"] > 0 for r in rows)    # 여섯 칸 모두 점추정 양수
print(f"가족 배수 c = {rows[0]['c_family']:.2f}, 잣대 = 시작 자산의 2%")
