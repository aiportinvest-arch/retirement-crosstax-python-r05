"""20장: 누진 구간표로 잠정세를 내고 세액공제를 빼 본다. 표준 라이브러리.
구간표는 2026년 기준 §2001(c), 세액공제 $13,000, 신고 문턱 $60,000."""

BANDS = [(10_000, .18), (20_000, .20), (40_000, .22), (60_000, .24), (80_000, .26),
         (100_000, .28), (150_000, .30), (250_000, .32), (500_000, .34),
         (750_000, .37), (1_000_000, .39), (float("inf"), .40)]
CREDIT, FILING = 13_000, 60_000


def tentative(x):
    tax, low = 0.0, 0.0
    for high, rate in BANDS:
        tax += rate * max(min(x, high) - low, 0)
        low = high
    return tax


def estate_tax(x):
    return max(tentative(x) - CREDIT, 0)


print("     재산    잠정세    상속세   평균  신고")
for v in (50_000, 60_000, 100_000, 300_000, 1_000_000, 3_000_000):
    t = estate_tax(v)
    print(f"{v:>9,} {tentative(v):>9,.0f} {t:>9,.0f} {t / v:6.1%}  {'필요' if v > FILING else '불요'}")

print("\n[손계산: $100,000 을 구간별로]")
low, running = 0, 0.0
for high, rate in BANDS:
    part = max(min(100_000, high) - low, 0)
    if part:
        running += part * rate
        print(f"  {low:>7,} ~ {high:>7,}: {part:>6,} x {rate:.0%} = {part * rate:>6,.0f} (누계 {running:>6,.0f})")
    low = high

print("\n[문턱 바로 위의 한계 부담]")
for v in (60_000, 60_001, 61_000, 70_000):
    print(f"  ${v:,}: 상속세 ${estate_tax(v):,.2f}")
