"""7장: 엔진의 v3 목표 함수를 가상 가계에 직접 부르고, 값 파일의 C06 을 읽는다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch07/out/ 출력을 읽는다")
    sys.exit(2)
BASE = Path(root) / "book10_tax"
sys.path.insert(0, str(BASE / "engine10"))
import numpy as np  # noqa: E402
import house10v3 as H  # noqa: E402
import q10v3  # noqa: E402
from regime10 import ToyRegime  # noqa: E402

acc = {"taxable": H.Account("taxable", "taxable", 2, 3, 1),
       "pension": H.Account("pension", "wrapper", 2, 3, 1)}
house = H.HouseholdV3(ToyRegime(), acc, ["fund", "bond"], 1, 1, {})


class S:
    extra = {"sheltered": "pension", "first_kind": 1, "w_first": 0.4}


planned = {"pension": np.array([350.0]), "taxable": np.array([350.0])}
tg = q10v3._location_post(S, house, planned)
print("빈 계좌 + 납입 350/350, 채권 먼저 목표[주식, 채권]")
for name, w in tg.items():
    print(f"  {name}: {w[0].round(3).tolist()}")


def load(name):
    d = json.loads((BASE / "values10" / name).read_text(encoding="utf-8"))
    return {r["cell"]: r for r in d["rows"]
            if r["ed"] == "ko" and r["q"] == "C06"}


old, new = load("values10_b23.json"), load("values10_b23v3.json")
sens = load("values10_b6v3.json")
print("가구 | v1 d | v3 d | 판정 구간(v3) | 처음 3년 주식 비중 A, B")
for k, r in new.items():
    c, s, d = r["c_family"], r["s_pp"], r["d_pp_per_year"]
    a = [round(x["equity_share_mean"] * 100, 2)
         for x in r["flags"]["exposure_A"]]
    b = [round(x["equity_share_mean"] * 100, 2)
         for x in r["flags"]["exposure_B"]]
    print(f"{k} {old[k]['d_pp_per_year']:+.3f} {d:+.3f} "
          f"[{d - c * s:+.3f}, {d + c * s:+.3f}]")
    print(f"   A {a}  B {b}")
print("가정 바꾸기(v3, d 연 %p)")
tags = ["kr_index", "local_tax", "refund_consumed", "ftc_none",
        "block6", "block24"]
for k in new:
    line = " ".join(f"{t}={sens[k + '__' + t]['d_pp_per_year']:+.3f}"
                    for t in tags[:3])
    line2 = " ".join(f"{t}={sens[k + '__' + t]['d_pp_per_year']:+.3f}"
                     for t in tags[3:])
    print(f"{k}: {line}\n    {line2}")
