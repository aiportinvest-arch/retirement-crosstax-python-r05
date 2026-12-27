"""7장: 자산 위치 목표 비중을 다시 쓴 것 — 납입 전 잔액 기준과 납입 뒤 기준."""


def targets(vd, vt, w_first):
    """vd 혜택 계좌, vt 일반 계좌 금액. 첫째 수단의 전체 목표 w_first."""
    need = (vd + vt) * w_first
    in_d = min(vd, need)
    wd = in_d / vd if vd > 0 else 1.0
    wt = min(max((need - in_d) / vt, 0), 1) if vt > 0 else w_first
    return wd, wt


def equity(vd, vt, first, wd, wt):
    """first='bond' 면 wd·wt 는 채권 비중, 'eq' 면 주식 비중."""
    eq = vd * wd + vt * wt
    if first == "bond":
        eq = (vd + vt) - eq
    return eq / (vd + vt)


print("잔액(연금/일반) | 전략 | 연금 안, 일반 안(첫째 수단) | 전체 주식")
for vd, vt in ((3000, 7000), (5000, 5000), (7000, 3000)):
    for first, w in (("bond", 0.4), ("eq", 0.6)):
        wd, wt = targets(vd, vt, w)
        print(f"  {vd}/{vt} {first:4s} {wd:6.1%} {wt:6.1%} "
              f"{equity(vd, vt, first, wd, wt):.1%}")

print("첫해: 잔액 0에 납입 반반(350/350)을 넣을 때")
for first, w in (("bond", 0.4), ("eq", 0.6)):
    # 납입 전 잔액(0, 0)으로 정한 목표
    wd, wt = targets(0, 0, w)
    old = equity(350, 350, first, wd, wt)
    # 납입 뒤 잔액(350, 350)으로 정한 목표
    wd, wt = targets(350, 350, w)
    new = equity(350, 350, first, wd, wt)
    print(f"  {first:4s} 먼저: 납입 전 기준 주식 {old:.1%} / "
          f"납입 뒤 기준 {new:.1%}")
