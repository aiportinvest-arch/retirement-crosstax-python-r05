"""10장: 금융소득 계단을 다시 쓴 것 — 피부양자 탈락과 보험료(소득분만)."""
RATE = 0.0719        # 지역·보수 외 소득 보험료율(소득분)
LIMIT = 20_000_000   # 피부양자 소득 요건, 초과분 기준


def retiree_premium(fin, pension):
    total = fin + pension
    return RATE * total if total > LIMIT else 0.0


def employee_premium(fin):
    return RATE * max(fin - LIMIT, 0)


print("국민연금별 피부양자를 지키는 금융소득 최대값(만 원)")
for pension in (0, 6e6, 12e6, 18e6, 20e6):
    room = max(LIMIT - pension, 0)
    jump = retiree_premium(room + 100_000, pension)
    print(f"  연금 {pension/1e4:5,.0f}: {room/1e4:5,.0f}까지 0원, "
          f"10만 원 더하면 {jump/1e4:,.1f}만 원")

print("금융소득 F → 근로자 추가 보험료 / 은퇴자(연금 1,200만) 보험료")
for f in (8e6, 8.1e6, 20e6, 20.1e6, 40e6):
    print(f"  {f/1e4:5,.0f}: {employee_premium(f)/1e4:6.1f} / "
          f"{retiree_premium(f, 12e6)/1e4:6.1f}")

print("은퇴자가 금융소득을 800만에서 1,000만으로 늘릴 때")
extra = 2e6
cost = retiree_premium(10e6, 12e6) - retiree_premium(8e6, 12e6)
income_tax = 0.14 * extra
left = extra - income_tax - cost
print(f"  추가 소득 {extra/1e4:,.0f}, 소득세 {income_tax/1e4:,.0f}, "
      f"보험료 {cost/1e4:,.1f}, 남는 돈 {left/1e4:,.1f}")
need = retiree_premium(8.1e6, 12e6) / (1 - 0.14 - RATE)
print(f"  800만을 넘긴 뒤 세후로 본전이 되는 추가 금액 약 {need/1e4:,.0f}만")
