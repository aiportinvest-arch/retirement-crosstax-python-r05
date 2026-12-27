"""8장: 지금 공제와 나중 과세의 맞바꿈을 표준 라이브러리로 계산(가상 입력)."""


def ratio(credit, later, consume=False):
    """가처분소득 1원으로 넣은 돈이 나중에 손에 남는 배수(수익률 같다고 둠)."""
    put = 1.0 if consume else 1.0 / (1.0 - credit)
    return put * (1.0 - later)


avg = (5 * 0.05 + 10 * 0.04 + 10 * 0.03) / 25
print(f"나이별 25년 평균 세율 {avg:.1%}")
print("나중 세율 | 공제 15% | 공제 12% | 환급 소비")
for label, t in (("5%", .05), ("4%", .04), ("3%", .03),
                 ("평균", avg), ("15%", .15)):
    print(f"  {label:4s} {ratio(.15, t):.3f} {ratio(.12, t):.3f} "
          f"{ratio(.15, t, True):.3f}")


def taxable_end(years, ret, div_share, div_tax, exit_tax):
    """일반 계좌: 해마다 분배분에 세금, 끝에 남은 평가차익에 세금."""
    v, basis = 1.0, 1.0
    for _ in range(years):
        dist = v * ret * div_share
        v = v * (1 + ret * (1 - div_share)) + dist * (1 - div_tax)
        basis += dist * (1 - div_tax)
    return v - exit_tax * max(v - basis, 0)


print("30년, 연 6%(그중 분배 1/3) — 1원 줄였을 때 세후 금액")
general = taxable_end(30, 0.06, 1 / 3, 0.14, 0.14)
gross = 1.06 ** 30
for label, c, t, use in (
        ("공제 15%, 나중 3.8%", .15, avg, False),
        ("공제 12%, 나중 3.8%", .12, avg, False),
        ("공제 12%, 나중 15%", .12, .15, False),
        ("환급 소비, 나중 3.8%", .15, avg, True)):
    shelter = ratio(c, t, use) * gross
    print(f"  {label}: {shelter:.2f} (일반 계좌 {general:.2f}, "
          f"배수 {shelter / general:.2f})")
