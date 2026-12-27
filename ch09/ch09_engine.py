"""9장: 은퇴기 엔진의 세금·풀이 함수를 가상 입력으로 부른다(고정 수익 한 경로)."""
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch09/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book10_tax" / "engine10"))
import numpy as np  # noqa: E402
import withdraw10v3 as W  # noqa: E402

h = W.RetireeV3("k2", 1)
h.idx = np.ones(1)
print("가구 2 첫해, 사적연금만 꺼낼 때 (만 원): 인출, 세금, 세후")
for x in (10e6, 15e6, 15.01e6, 17e6, 19e6):
    g = {"pension": np.array([x]), "taxable": np.zeros(1)}
    t = float(h.tax(g, 65)[0])
    print(f"  {x/1e4:,.0f} {t/1e4:,.1f} {(x - t)/1e4:,.1f}")


def net(x):
    return x - h.tax({"pension": x, "taxable": np.zeros(1)}, 65)


for need in (13e6, 14e6):
    target = np.array([need])
    brk = h._breaks("pension", {"pension": np.zeros(1),
                                "taxable": np.zeros(1)})
    for up in (30e6, 32e6):
        a = W._bisect_piece(net, np.zeros(1), np.array([up]), target)
        b = W.min_solve(net, np.array([up]), target, brk)
        print(f"세후 {need/1e4:,.0f}, 상한 {up/1e4:,.0f}: "
              f"하나 {a[0]/1e4:,.1f} 구간 {b[0]/1e4:,.1f}")

r = np.full((1, 360), 0.005)        # 가상: 월 0.5% 수익
cpi = np.full((1, 360), 0.002)      # 가상: 월 0.2% 물가
print("가상 한 경로(책의 결과 아님): 순서 | M | 부족 | 70·80·90세 연금 인출")
for s in ("S1", "S2", "S3"):
    m, short = W.simulate_b4("k2", s, r, cpi)
    log = {x["age"]: x for x in W.simulate_b4.last_log}
    pens = " ".join(f"{log[a]['g_pension']/1e4:,.0f}" for a in (70, 80, 90))
    print(f"  {s} {m[0]:.3f} {short[0]:.3f} | {pens}")
