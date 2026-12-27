"""17장: 미국 실질 체류 시험 문장을 식으로 옮겨 본다. 표준 라이브러리만, 가상 입력."""
from fractions import Fraction


def weighted(cur, prev1, prev2):
    """당해 + 전년/3 + 전전년/6 (분수로 계산해 183 경계에서 반올림 오차를 없앤다)"""
    return cur + Fraction(prev1, 3) + Fraction(prev2, 6)


def passes(cur, prev1, prev2):
    """당해 31일 이상이고 가중 합이 183일 이상. 예외와 조약은 보지 않는다."""
    return cur >= 31 and weighted(cur, prev1, prev2) >= 183


CASES = [
    ("해마다 120일", 120, 120, 120),
    ("해마다 122일", 122, 122, 122),
    ("150·90·60", 150, 90, 60),
    ("당해 30일", 30, 365, 365),
    ("당해 31일", 31, 365, 365),
    ("올해 첫 입국", 183, 0, 0),
    ("첫 입국 182일", 182, 0, 0),
]
print(f"{'경우':<12}{'가중 합':>9}  판정")
for name, a, b, c in CASES:
    w = float(weighted(a, b, c))
    print(f"{name:<12}{w:>9.1f}  {'충족' if passes(a, b, c) else '미충족'}")

# 해마다 같은 일수를 머물 때, 충족이 시작되는 가장 작은 일수
first = next(d for d in range(1, 366) if passes(d, d, d))
print(f"\n해마다 같은 일수면 {first}일부터 충족 (가중 {float(weighted(first, first, first)):.1f})")

# 당해 일수가 주어졌을 때, 전년·전전년이 같은 일수라면 필요한 최소 일수
print("\n[당해 일수별로 필요한 지난 두 해의 일수(두 해 같다고 둠)]")
for cur in (31, 90, 120, 150, 182):
    need = next((p for p in range(0, 366) if passes(cur, p, p)), None)
    print(f"  당해 {cur:3d}일 -> {'불가' if need is None else str(need) + '일 이상'}")
