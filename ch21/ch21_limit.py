# 21장 (a) 미국 외국납부세액공제 한도를 표준 라이브러리만으로 다시 쓴다 (입력은 모두 가상)
STD = 16_100                      # 2026 단독 신고 표준공제(달러)
BRACKETS = [(12_400, 0.10), (50_400, 0.12), (105_700, 0.22), (201_775, 0.24),
            (256_225, 0.32), (640_600, 0.35), (float("inf"), 0.37)]


def us_tax(income):
    """총소득에서 표준공제를 뺀 과세소득에 일반세율표를 적용한다."""
    ti, tax, low = max(income - STD, 0), 0.0, 0
    for up, rate in BRACKETS:
        tax += rate * max(min(ti, up) - low, 0)
        low = up
    return tax


def credit(other, foreign, foreign_tax, by_taxable=False):
    total = other + foreign
    tax = us_tax(total)
    base = max(total - STD, 0) if by_taxable else total      # 분모를 무엇으로 두는가
    limit = tax * min(foreign / base, 1.0) if base else 0.0
    used = min(foreign_tax, limit)
    return tax, limit, used, foreign_tax - used


interest = 7_500.0
withheld = 0.12 * interest
print(f"한국 이자 ${interest:,.0f}, 한국 원천세 ${withheld:,.0f}")
print("[공제를 총소득 비례로 나눔 = 고정 예시의 식]")
for other in (10_000, 20_000, 60_000, 100_000, 150_000):
    tax, limit, used, rest = credit(other, interest, withheld)
    print(f" 다른 소득 ${other:>7,}: 세액 ${tax:>8,.0f} 한도 ${limit:>8,.2f} 사용 ${used:>6,.2f} 남음 ${rest:>6,.2f}")
print("[비교: 분자는 이자 총액, 분모만 과세소득]")
for other in (20_000, 60_000):
    tax, limit, used, rest = credit(other, interest, withheld, by_taxable=True)
    print(f" 다른 소득 ${other:>7,}: 한도 ${limit:>8,.2f} 남음 ${rest:>6,.2f}")

lo, hi = 20_000.0, 150_000.0     # 원천세를 그해 전부 쓰는 최소 다른 소득(이분법)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if credit(mid, interest, withheld)[3] > 1e-9 else (lo, mid)
print(f"남는 몫이 0이 되는 다른 소득: 약 ${hi:,.0f}")
