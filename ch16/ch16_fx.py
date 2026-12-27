"""16장: 환율 몫을 손으로 나누어 본다. 표준 라이브러리만 쓰고, 숫자는 모두 가상 입력이다."""

# 현지통화 100 에 사서 120 에 판다. 환율은 '현지통화 1단위가 몇 달러인가'.
BUY, SELL = 100.0, 120.0
E_BUY, E_SELL = 1.00, 1.10


def split(buy, sell, e_buy, e_sell):
    """달러 환산 이익 = 현지통화 몫 + 환율 몫 + 교차항"""
    local = (sell - buy) * e_buy
    fx = buy * (e_sell - e_buy)
    cross = (sell - buy) * (e_sell - e_buy)
    total = sell * e_sell - buy * e_buy
    assert abs(local + fx + cross - total) < 1e-9
    return total, local, fx, cross


total, local, fx, cross = split(BUY, SELL, E_BUY, E_SELL)
print(f"달러 이익 {total:.1f} = 현지 {local:.1f} + 환율 {fx:.1f} + 교차 {cross:.1f}")

print("\n[매도 때 환율만 바꾼다]")
for e in (0.80, 0.90, 1.00, 1.10, 1.20):
    t, l, f, c = split(BUY, SELL, E_BUY, e)
    print(f"  환율 {e:.2f}: 이익 {t:6.1f} (현지 {l:.0f}, 환율 {f:+.0f}, 교차 {c:+.1f})")

print("\n[현지 가격은 그대로, 환율만 움직인다]")
for e in (0.90, 1.10):
    t = split(BUY, BUY, E_BUY, e)[0]
    print(f"  환율 {e:.2f}: 현지 이익 0, 달러 이익 {t:+.1f}")

# 환산 방식 두 가지를 나란히 놓는다.
each_date = SELL * E_SELL - BUY * E_BUY        # 취득일·처분일 환율로 각각
sale_only = (SELL - BUY) * E_SELL              # 현지통화 이익을 처분일 환율 하나로
print("\n[환산 방식 비교]")
print(f"  각각 환산     : {each_date:.1f}")
print(f"  처분일만 환산 : {sale_only:.1f}")
print(f"  차이          : {each_date - sale_only:.1f} (= 매수금액 x 환율 변화)")

# 신고 문턱(월말 원화 합계 5억 원 초과)은 달러 잔액이 그대로여도 환율로 넘는다.
BALANCE_USD = 360_000
print("\n[달러 잔액 360,000 을 원화로]")
for krw_per_usd in (1_300, 1_380, 1_400, 1_500):
    krw = BALANCE_USD * krw_per_usd
    mark = "문턱 초과" if krw > 500_000_000 else "문턱 이하"
    print(f"  1달러 {krw_per_usd:,}원: {krw / 1e8:.3f}억 원 -> {mark}")
