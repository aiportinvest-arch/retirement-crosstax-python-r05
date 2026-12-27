"""3장: 총수익은 같고 분배율만 다른 펀드 (문턱 없는 14% 단순 모형, 가상 입력)."""
import math

TOTAL, TAX, YEARS = 0.07, 0.14, 30


def after_tax(dist, total=TOTAL, years=YEARS):
    """해마다 100 을 넣는다. 분배는 그해 14% 뗀 뒤 재투자, 남은 평가이익은 끝에 14%."""
    value = basis = 0.0
    for _ in range(years):
        value += 100.0
        basis += 100.0
        cash = value * dist                  # 분배금
        value *= 1.0 + total - dist          # 가격 수익
        net = cash * (1.0 - TAX)
        value += net                         # 세금 뗀 분배금 재투자
        basis += net
    return value - TAX * max(value - basis, 0.0)


def main():
    keep = after_tax(0.0)
    print(f"유보(분배 0%) 세후: {keep:,.0f}")
    for dist in (0.02, 0.04, 0.06):
        got = after_tax(dist)
        d = math.log(got / keep) / YEARS * 100
        print(f"분배 {dist * 100:.0f}%: 세후 {got:,.0f}  d {d:+.3f}%p  30년 {(got / keep - 1) * 100:+.1f}%")
    print("기간을 바꾸면(분배 4%):")
    for years in (10, 20, 30, 40):
        r = after_tax(0.04, years=years) / after_tax(0.0, years=years)
        print(f"  {years}년: d {math.log(r) / years * 100:+.3f}%p, 끝 자산 {(r - 1) * 100:+.1f}%")


if __name__ == "__main__":
    main()
