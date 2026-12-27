# 22장 (b) 값 파일의 ISA 칸과 엔진의 한도 함수를 대조한다
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch22/out/ 출력을 읽는다")
    sys.exit(2)
tax_dir = Path(os.environ["AIPORT_ROOT"]) / "book10_tax"
sys.path.insert(0, str(tax_dir / "engine10"))
import numpy as np            # noqa: E402
import regime_kr10 as K       # noqa: E402


def load(name):
    d = json.loads((tax_dir / "values10" / f"values10_{name}.json").read_text(encoding="utf-8"))
    return {(r["q"], r["cell"]): r for r in d["rows"] if r["ed"] == "ko"}


base, sens = load("b23v3"), load("b6v3")
word = {1: "맞다", 0: "구분 불가", 2: "의미 있는 차이 없음"}
for q, label in (("C05", "60/40"), ("C14", "지수 펀드만")):
    for k in (1, 2, 3):
        r = base[(q, f"k{k}_isa")]
        none = sens[(q, f"k{k}_isa__ftc_none")]["d_pp_per_year"]
        half = r["c_family"] * r["s_pp"]
        d = r["d_pp_per_year"]
        print(f"{label} 가구{k}: d={d:+.3f} 판정구간 [{d - half:+.3f}, {d + half:+.3f}] 공제없음 {none:+.3f} → {word[r['code']]}")

reg = K.KRRegime(["kr_fund_us"], {"pay": 60_000_000, "nps": 0})
acct = SimpleNamespace(name="isa", extra={"opened": 0}, contrib=np.zeros(1))
for year in range(7):
    inside, _, spill = reg.cap(None, acct, np.array([30_000_000.0]), year)
    acct.contrib = acct.contrib + inside
    print(f"엔진 cap {year}년차: ISA {inside[0] / 1e4:>6,.0f}만 / 남는 돈 {spill[0] / 1e4:>6,.0f}만")
