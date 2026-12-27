# 23장 (b) 엔진의 incremental_tax 를 불러 문턱의 모양을 훑는다
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch23/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(os.environ["AIPORT_ROOT"]) / "book10_tax" / "engine10"))
import numpy as np                 # noqa: E402
import fixed10v3 as F              # noqa: E402
import regime_kr10v3 as KR3        # noqa: E402
import regime_kr10 as K0           # noqa: E402


def extra(public, private, fin=0.0, rate=0.05):
    a = lambda x: np.array([float(x)])      # noqa: E731
    return float(KR3.incremental_tax(a(public), a(private), a(fin), rate)[0])


rows = F.k2()["rows"]
print("고정 예시 K2 행 수:", len(rows))
for r in rows:
    if r["private_pension"] in (15_000_000, 15_000_001, 36_000_000):
        print(f" 공적 {r['public_pension'] // 10_000:>5,}만 사적 {r['private_pension']:>11,}: 고른 {r['tax_increment_chosen'] / 1e4:>6.1f}만 / 분리만 {r['separate_option_alone'] / 1e4:>6.1f}만")

print("[공적연금 크기에 따른 1원 절벽]")
for public in (0, 5_000_000, 10_000_000, 15_000_000, 20_000_000, 30_000_000):
    jump = extra(public, 15_000_001) - extra(public, 15_000_000)
    print(f" 공적 {public // 10_000:>5,}만: 절벽 {jump / 1e4:>6.1f}만 원")

print("[나이별 원천 율을 바꾸면: 공적 2,000만, 사적 1,500만 / 1,500만 1원]")
for rate in (0.05, 0.04, 0.03):
    print(f" 율 {rate:.0%}: {extra(20_000_000, 15_000_000, rate=rate) / 1e4:.1f}만 / {extra(20_000_000, 15_000_001, rate=rate) / 1e4:.1f}만")

print("[금융소득 3,000만 원이 함께 있을 때: 공적 0]")
for private in (15_000_000, 15_000_001):
    print(f" 사적 {private:,}: 늘어난 세금 {extra(0, private, fin=30_000_000) / 1e4:,.1f}만 원")

print("[앞 판(연금소득공제 없음)의 연금 세금: 다른 소득 0]")
old = K0.KRRegime(["kr_fund_us"], {"pay": 0, "nps": 0})
for private in (15_000_000, 15_000_001):
    print(f" 사적 {private:,}: {float(old._pension_tax(np.array([float(private)]), np.zeros(1))[0]) / 1e4:,.1f}만 원")
