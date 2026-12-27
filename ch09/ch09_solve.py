"""9장: 최소 인출액 찾기 — 이분법 하나와 구간을 나눈 이분법(가상 세율)."""


def tax(x, limit=15e6):
    """1,500만 원 이하 5%, 넘으면 전액 15% 라고 둔 단순 함수."""
    return 0.05 * x if x <= limit else 0.15 * x


def net(x):
    return x - tax(x)


def bisect(f, lo, hi, target):
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) < target:
            lo = mid
        else:
            hi = mid
    return hi


def min_solve(f, upper, target, breaks):
    """경계점 사이를 앞에서부터 훑어 처음 목표에 닿는 구간에서 푼다."""
    lo = 0.0
    for edge in sorted(b for b in breaks if 0 < b < upper) + [upper]:
        top = edge if edge == upper else edge * (1 - 1e-6)
        if f(top) >= target:
            return bisect(f, lo, top, target)
        lo = edge
    return upper


print("필요한 세후 금액 → 인출액(세금), 만 원")
for need in (10e6, 13e6, 14e6, 14.2e6, 14.3e6, 14.5e6):
    one = bisect(net, 0.0, 32e6, need)
    two = min_solve(net, 32e6, need, [15e6])
    print(f"  {need/1e4:,.0f}: 하나 {one/1e4:,.1f}({tax(one)/1e4:,.1f}) "
          f"구간 {two/1e4:,.1f}({tax(two)/1e4:,.1f})")
print(f"문턱 바로 아래 최대 세후 {net(15e6)/1e4:,.0f}만, "
      f"바로 위 {net(15e6 + 1)/1e4:,.0f}만")
cross = bisect(net, 15e6 + 1, 32e6, net(15e6))
print(f"문턱 아래 최대 세후를 다시 얻는 인출액 {cross/1e4:,.1f}만")
