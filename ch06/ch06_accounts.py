"""6장: 납입을 계좌로 나누는 산식을 표준 라이브러리로 다시 쓴 것(가상 입력)."""


def pension_in(g, pay, consume=False):
    """g 만큼 덜 쓸 때 연금저축 납입, 환급, 일반 계좌로 넘치는 돈."""
    rate = 0.15 if pay <= 55_000_000 else 0.12
    c = min(g if consume else g / (1 - rate), 6_000_000)
    spill = g - c if consume else g - (c - rate * c)
    return c, rate * c, max(spill, 0.0)


def isa_in(g, year, paid):
    """ISA: 연 2,000만 원씩 쌓이는 납입 한도와 총 1억 원 한도."""
    annual = 20_000_000 * (1 + min(year, 4)) - paid
    return max(0, min(g, annual, 100_000_000 - paid))


def isa_tax(value, paid, low):
    exempt = 4_000_000 if low else 2_000_000
    return 0.09 * max(value - paid - exempt, 0)


print("첫해 연금저축(만 원): g, 납입, 환급, 넘침")
for name, pay in (("k1", 40e6), ("k2", 70e6), ("k3", 120e6)):
    for tag, use in (("재투자", False), ("소비", True)):
        c, r, s = pension_in(pay * 0.10, pay, use)
        print(f"  {name} {tag}: {pay/1e5:,.0f} {c/1e4:,.1f} "
              f"{r/1e4:,.1f} {s/1e4:,.1f}")
for name, g in (("k1", 4e6), ("k2", 7e6), ("k3", 12e6)):
    paid, year = 0, 0
    while paid < 100_000_000:
        paid += isa_in(g, year, paid)
        year += 1
    print(f"{name} ISA 1억 원 도달: {year}년차(명목 g 고정)")
for low, label in ((False, "일반형"), (True, "서민형")):
    print(f"평가 1.3억·납입 1억 ISA 세금 {label}: "
          f"{isa_tax(130e6, 100e6, low)/1e4:,.0f}만 원")
