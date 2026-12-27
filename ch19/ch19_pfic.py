"""19장: 외국 펀드(PFIC) 세 방식의 크기를 다시 계산한다. 표준 라이브러리, 가상 입력.
세율 24%/37%/15%, 이자 7%(대조하지 않은 가정). 한국 세금은 넣지 않는다."""

V0 = 100_000.0


def three_ways(years, growth, interest=0.07, top=0.37, ordinary=0.24):
    gain = V0 * ((1 + growth) ** years - 1)
    per = gain / years
    excess = per * ordinary                              # 올해 몫
    for k in range(1, years):                            # 지난 해 몫: 최고세율에 k년치 이자
        excess += per * top * (1 + interest) ** k
    mtm = sum(V0 * (1 + growth) ** (k - 1) * growth * ordinary for k in range(1, years + 1))
    us_fund = gain * 0.15
    return gain, excess, mtm, us_fund


print("연수  성장   이익      초과분배   시가평가  미국펀드  초과/이익")
for years in (5, 10, 20):
    for growth in (0.05, 0.08):
        g, a, b, c = three_ways(years, growth)
        print(f"{years:3d}년 {growth:4.0%} {g:8,.0f} {a:9,.0f} {b:9,.0f} {c:8,.0f}  {a / g:6.1%}")

print("\n[이자율 가정을 바꾸면 (연 5%)]")
for interest in (0.04, 0.07):
    shares = []
    for years in (5, 10, 20):
        g, a, _, _ = three_ways(years, 0.05, interest=interest)
        shares.append(f"{years}년 {a / g:.0%}")
    print(f"  이자 {interest:.0%}: " + ", ".join(shares))

print("\n[초과분배 비율은 성장률과 무관하다]")
for growth in (0.01, 0.05, 0.15):
    g, a, _, _ = three_ways(10, growth)
    print(f"  성장 {growth:4.0%}: {a / g:.4f}")
