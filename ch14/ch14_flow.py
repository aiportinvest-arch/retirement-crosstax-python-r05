"""14장: 배당 100(세전)이 두 길로 올 때의 세금을 다시 쓴다(가상 입력, 분리과세 해)."""

US_RATE, KR_RATE = 0.15, 0.14
COEF = [(14_000_000, 1.0), (50_000_000, 0.99), (88_000_000, 0.88), (150_000_000, 0.76),
        (300_000_000, 0.72), (500_000_000, 0.70), (1_000_000_000, 0.67), (None, 0.64)]


def direct(gross):
    """미국이 15% 를 떼고, 한국 원천징수 14% 에서 빼 주되 남으면 버린다."""
    us = gross * US_RATE
    kr = max(gross * KR_RATE - us, 0)
    return us, kr, max(us - gross * KR_RATE, 0)


def fund(gross, carry=0.0, ftc=True):
    """펀드가 미국에 15% 를 내고 나머지를 지급. 투자자 공제 = min(외국세+이월, 지급액×14%)."""
    ftax = gross * US_RATE
    paid = gross - ftax
    withheld = paid * KR_RATE
    use = min(ftax + carry, withheld) if ftc else 0.0
    return ftax, withheld - use, ftax + carry - use if ftc else 0.0


def coef(base):
    return next(v for up, v in COEF if up is None or base <= up)


us, kr, lost = direct(100)
print(f"직접 보유: 미국 {us:.2f} + 한국 {kr:.2f} = {us + kr:.2f} (그해 못 쓴 외국세 {lost:.2f})")
for ftc, label in ((True, "방향 근사"), (False, "공제 없음")):
    ftax, kr, carry = fund(100, ftc=ftc)
    print(f"국내 펀드({label}): 펀드 단계 {ftax:.2f} + 투자자 {kr:.2f} = {ftax + kr:.2f} (이월 {carry:.2f})")

print("[같은 배당 100 이 3년 이어질 때 이월 잔액]")
carry = 0.0
for year in (1, 2, 3):
    _, kr, carry = fund(100, carry)
    print(f"  {year}년차 투자자 세금 {kr:.2f} | 이월 {carry:.2f}")

print("[종합과세 해: 공제 11.90 에 조정계수]")
for base in (10_000_000, 40_000_000, 70_000_000, 120_000_000, 2_000_000_000):
    c = coef(base)
    print(f"  기준소득 {base / 1e4:>9,.0f}만 -> 계수 {c:.2f}, 공제 {11.9 * c:.2f}")
