# 24장 (a) 증여공제 주기 계산을 다시 쓴다 (가상 입력, 신고세액공제·할증·운용수익 제외)
RATES = [(100_000_000, .10), (500_000_000, .20), (1_000_000_000, .30), (3_000_000_000, .40), (float("inf"), .50)]
MINOR, ADULT = 20_000_000, 50_000_000


def gift_tax(base):
    tax, low = 0.0, 0
    for up, rate in RATES:
        tax += rate * max(min(base, up) - low, 0)
        low = up
    return tax


def plan(total, ages):
    """총액을 나이 목록의 회차에 똑같이 나눈다. 회차 간격이 10년 이상이라고 본다."""
    each = total / len(ages)
    used = [MINOR if age < 19 else ADULT for age in ages]
    return sum(gift_tax(max(each - d, 0)) for d in used), sum(used)


plans = {"30세 한 번": [30], "20·30세 두 번": [20, 30], "10·20·30세 세 번": [10, 20, 30], "0·10·20·30세 네 번": [0, 10, 20, 30]}
for total in (100_000_000, 200_000_000, 400_000_000):
    print(f"[총 {total // 100_000_000}억 원]")
    for name, ages in plans.items():
        tax, used = plan(total, ages)
        print(f" {name:<14} 증여세 {tax / 1e4:>6,.0f}만 원 (공제 합 {used / 1e4:>6,.0f}만)")

print("[나눠 주는 효과를 두 몫으로: 총 4억 원]")
once = gift_tax(400_000_000 - ADULT)
_, used = plan(400_000_000, [0, 10, 20, 30])
same_band = gift_tax(400_000_000 - used)                    # 공제만 늘리고 세율 구간은 합산
split, _ = plan(400_000_000, [0, 10, 20, 30])
print(f" 한 번: {once / 1e4:,.0f}만 → 공제만 늘림: {same_band / 1e4:,.0f}만 → 네 번: {split / 1e4:,.0f}만")
print(f" 공제 몫 {(once - same_band) / 1e4:,.0f}만, 낮은 구간 몫 {(same_band - split) / 1e4:,.0f}만")
