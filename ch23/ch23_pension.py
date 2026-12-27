# 23장 (a) 1,500만 원 문턱의 두 안을 표준 라이브러리로 다시 쓴다 (가상 입력, 70세 미만 5%)
RATES = [(14_000_000, .06), (50_000_000, .15), (88_000_000, .24), (150_000_000, .35),
         (300_000_000, .38), (500_000_000, .40), (1_000_000_000, .42), (float("inf"), .45)]


def basic_tax(base):
    tax, low = 0.0, 0
    for up, rate in RATES:
        tax += rate * max(min(base, up) - low, 0)
        low = up
    return tax


def deduction(total):
    if total <= 3_500_000:
        return total
    if total <= 7_000_000:
        d = 3_500_000 + .40 * (total - 3_500_000)
    elif total <= 14_000_000:
        d = 4_900_000 + .20 * (total - 7_000_000)
    else:
        d = 6_300_000 + .10 * (total - 14_000_000)
    return min(d, 9_000_000)


def taxable(total):
    return max(total - deduction(total) - 1_500_000, 0)


def options(public, private):
    rate = .05 if private <= 15_000_000 else .15
    separate = rate * private + basic_tax(taxable(public))
    combined = basic_tax(taxable(public + private))
    return separate, combined


def extra(public, private):
    return min(options(public, private)) - basic_tax(taxable(public))


print("연금소득공제:", ", ".join(f"{t // 10_000:,}만→{deduction(t) / 1e4:,.0f}만" for t in (3_500_000, 7_000_000, 14_000_000, 30_000_000, 100_000_000)))
for public in (0, 20_000_000):
    print(f"[공적연금 {public // 10_000:,}만 원] 늘어나는 세금: 분리안 / 종합안 → 고른 값")
    for private in (15_000_000, 15_000_001):
        s, c = options(public, private)
        base = basic_tax(taxable(public))
        print(f" 사적 {private:>11,}: {(s - base) / 1e4:>6.1f}만 / {(c - base) / 1e4:>6.1f}만 → {extra(public, private) / 1e4:.1f}만")
    jump = extra(public, 15_000_001) - extra(public, 15_000_000)
    print(f" 1원 더 꺼낼 때 뛰는 세금: {jump / 1e4:,.1f}만 원")
