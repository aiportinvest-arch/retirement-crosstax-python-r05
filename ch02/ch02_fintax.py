"""2장: 한 해 금융소득세를 표준 라이브러리로 다시 계산 (가상 입력, 2026 기본세율·명목)."""
BRACKETS = [(14e6, 0.06), (50e6, 0.15), (88e6, 0.24), (150e6, 0.35), (300e6, 0.38),
            (500e6, 0.40), (1000e6, 0.42), (float("inf"), 0.45)]
EARNED = [(5e6, 0.0, 0.70), (15e6, 3.5e6, 0.40), (45e6, 7.5e6, 0.15),
          (100e6, 12e6, 0.05), (float("inf"), 14.75e6, 0.02)]
THR, R14 = 20e6, 0.14


def basic_tax(x):
    tax, lo = 0.0, 0.0
    for up, rate in BRACKETS:
        tax += rate * max(min(x, up) - lo, 0.0)
        lo = up
    return tax


def earned_base(pay):
    """총급여 − 근로소득공제(한도 2,000만) − 기본공제 150만."""
    lo = 0.0
    for up, base, rate in EARNED:
        if lo < pay <= up:
            return max(pay - min(base + rate * (pay - lo), 20e6) - 1.5e6, 0.0)
        lo = up
    return 0.0


def fin_tax(fin, other):
    """금융소득 fin 의 세금. 문턱 이하 14%, 넘으면 두 계산 중 큰 쪽에서 다른 소득 세금을 뺀다."""
    if fin <= THR:
        return R14 * fin
    t1 = basic_tax(other + fin - THR) + R14 * THR
    t2 = R14 * fin + basic_tax(other)
    return max(t1, t2) - basic_tax(other)


def main():
    pays = {"가구1": 40e6, "가구2": 70e6, "가구3": 120e6}
    for name, pay in pays.items():
        print(f"{name} 총급여 {pay / 1e4:,.0f}만 → 다른 소득 과세표준 {earned_base(pay) / 1e4:,.0f}만")
    for fin in (10e6, 20e6, 30e6, 50e6, 100e6):
        cells = []
        for name, pay in pays.items():
            t = fin_tax(fin, earned_base(pay))
            cells.append(f"{name} {t / 1e4:>6,.0f}만({t / fin * 100:4.1f}%)")
        print(f"금융소득 {fin / 1e4:>6,.0f}만: " + "  ".join(cells))


if __name__ == "__main__":
    main()
