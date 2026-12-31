"""5장: 같은 매도 이익 1,000만 원이 구조에 따라 얼마의 세금이 되나 (표준 라이브러리, 가상 입력)."""
BRACKETS = [(14e6, 0.06), (50e6, 0.15), (88e6, 0.24), (150e6, 0.35), (300e6, 0.38), (float("inf"), 0.40)]
THR, R14, FS_RATE, FS_DED = 20e6, 0.14, 0.20, 2.5e6


def basic_tax(x):
    tax, lo = 0.0, 0.0
    for up, rate in BRACKETS:
        tax += rate * max(min(x, up) - lo, 0.0)
        lo = up
    return tax


def fin_tax(fin, other):
    if fin <= THR:
        return R14 * fin
    t1 = basic_tax(other + fin - THR) + R14 * THR
    t2 = R14 * fin + basic_tax(other)
    return max(t1, t2) - basic_tax(other)


def sale_tax(kind, gain, other_fin, other):
    """매도 이익 gain 때문에 더 내는 세금."""
    if kind in ("kr_eq", "kr_eq_etf"):        # 소액주주 장내 매매 / 국내 주식 가격만 따르는 ETF
        return 0.0
    if kind == "kr_fund_us":                  # 배당소득: 금융소득에 더한다
        return fin_tax(other_fin + gain, other) - fin_tax(other_fin, other)
    if kind == "us_direct":                   # 해외 주식 양도소득: 금융소득과 따로
        return FS_RATE * max(gain - FS_DED, 0.0)
    raise KeyError(kind)


def main():
    other = 55.25e6                           # 총급여 7,000만의 과세표준(가상 가구)
    kinds = ("kr_eq", "kr_eq_etf", "kr_fund_us", "us_direct")
    for other_fin in (0.0, 15e6, 30e6):
        row = "  ".join(f"{k} {sale_tax(k, 10e6, other_fin, other) / 1e4:>4,.0f}만" for k in kinds)
        print(f"다른 금융소득 {other_fin / 1e4:>5,.0f}만: {row}")
    print("이익 크기를 바꾸면(다른 금융소득 1,500만):")
    for gain in (2e6, 5e6, 10e6, 30e6):
        a = sale_tax("kr_fund_us", gain, 15e6, other)
        b = sale_tax("us_direct", gain, 15e6, other)
        low = "국내 상장" if a < b else "미국 직접" if b < a else "같음"
        print(f"  이익 {gain / 1e4:>5,.0f}만: 국내 상장 {a / 1e4:>4,.0f}만 / 미국 직접 {b / 1e4:>4,.0f}만 → 적은 쪽 {low}")


if __name__ == "__main__":
    main()
