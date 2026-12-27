# 22장 (a) ISA의 납입 한도와 만기 정산을 다시 쓴다 (가상 입력, 금액 단위 원)
ANNUAL, TOTAL = 20_000_000, 100_000_000
EXEMPT = {"일반": 2_000_000, "서민": 4_000_000}


def deposit(want, year, paid):
    """year 는 가입한 해를 0 으로 센다. 올해 넣을 수 있는 금액을 돌려준다."""
    room_year = ANNUAL * (1 + min(year, 4)) - paid     # 안 쓴 한도는 다음 해로 쌓인다
    return max(min(want, room_year, TOTAL - paid), 0)


def schedule(wants):
    paid, rows = 0, []
    for year, want in enumerate(wants):
        c = deposit(want, year, paid)
        paid += c
        rows.append((year, want, c, want - c, paid))
    return rows


print("[해마다 3,000만 원을 넣으려 할 때]")
for year, want, c, spill, paid in schedule([30_000_000] * 7):
    print(f" {year}년차: ISA {c // 10_000:>5,}만 일반계좌 {spill // 10_000:>5,}만 누적 {paid // 10_000:>6,}만")

print("[3년 쉬었다가 한꺼번에]")
for year, want, c, spill, paid in schedule([0, 0, 0, 100_000_000]):
    if want:
        print(f" {year}년차에 {want // 10_000:,}만 원 시도 → ISA {c // 10_000:,}만")


def isa_tax(gain, low=False):
    return 0.09 * max(gain - EXEMPT["서민" if low else "일반"], 0)


print("[해지 때 이익에 대한 세금: 일반계좌 14% / ISA 일반형 / 서민형]")
for gain in (2_000_000, 4_000_000, 10_000_000, 30_000_000, 100_000_000):
    g = 0.14 * gain
    print(f" 이익 {gain // 10_000:>6,}만: {g / 1e4:>6,.0f}만 / {isa_tax(gain) / 1e4:>5,.0f}만 / {isa_tax(gain, True) / 1e4:>5,.0f}만"
          f" | 아낀 비율 {(g - isa_tax(gain)) / gain:.1%}")

print("[손익 통산: 펀드 A +1,000만, 펀드 B -600만]")
print(f" 각각 과세(이익만 14%): {0.14 * 10_000_000 / 1e4:.0f}만 원")
print(f" 계좌 안에서 합산 뒤 ISA: {isa_tax(10_000_000 - 6_000_000) / 1e4:.0f}만 원")
