"""4장: 매입 연도 로트로 이익 수확을 따라가기 (표준 라이브러리, 가상 입력: 해마다 1,000만 원, 연 7%)."""
RATE, DEDUCT, YEARS = 0.20, 2.5e6, 30


def run(harvest, buy=10e6, growth=0.07):
    lots, paid, used = [], 0.0, []                 # lot = [평가액, 원가]
    for year in range(YEARS):
        lots.append([buy, buy])
        for lot in lots:
            lot[0] *= 1.0 + growth
        if harvest and year < YEARS - 1:
            need, moved_v = DEDUCT, 0.0
            for lot in lots:                        # 오래된 로트부터
                gain = lot[0] - lot[1]
                if gain <= 0 or need <= 0:
                    continue
                f = min(1.0, need / gain)
                moved_v += lot[0] * f               # 판 만큼 같은 날 다시 산다
                need -= gain * f
                lot[0] *= 1.0 - f
                lot[1] *= 1.0 - f
            lots.append([moved_v, moved_v])         # 새 원가 = 시가
            used.append(DEDUCT - need)
    value = sum(v for v, _ in lots)
    gain = value - sum(b for _, b in lots)
    paid = RATE * max(gain - DEDUCT, 0.0)           # 마지막 해에 모두 판다(공제 1회)
    return value - paid, paid, used


def main():
    a, tax_a, used = run(True)
    b, tax_b, _ = run(False)
    print(f"그대로 두기: 세금 {tax_b / 1e4:>8,.0f}만  세후 {b / 1e4:>8,.0f}만")
    print(f"이익 수확  : 세금 {tax_a / 1e4:>8,.0f}만  세후 {a / 1e4:>8,.0f}만")
    print(f"차이 {(a - b) / 1e4:,.0f}만 원, 수확한 해 {len(used)}, 실현이익 합 {sum(used) / 1e4:,.0f}만")
    print(f"첫해 쓴 공제 {used[0] / 1e4:,.0f}만, 셋째 해 {used[2] / 1e4:,.0f}만")
    print(f"상한(쓴 공제 합 × 20%) = {sum(used) * RATE / 1e4:,.0f}만")
    for buy in (4e6, 10e6, 40e6):
        x, y = run(True, buy)[0], run(False, buy)[0]
        print(f"해마다 {buy / 1e4:,.0f}만 투자: 끝 자산 {(x / y - 1) * 100:+.2f}%")


if __name__ == "__main__":
    main()
