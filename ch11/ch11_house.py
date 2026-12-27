"""11장: 사는 집 비과세를 표준 라이브러리로 다시 쓴다(가상 입력). 읽지 못한 산식은 계산하지 않는다."""

KR_CAP = 1_200_000_000            # 1세대 1주택 비과세의 양도가액 한도
US_CAP = {"single": 250_000, "joint": 500_000}


def korea(price, gain, hold, live=0, adjusted=False, homes=1, abroad=False):
    """반환: (결과 말, 세금). 세금이 None 이면 이 책이 계산하지 않는 칸이다."""
    if abroad:
        return "국외 주택: 1세대 1주택 비과세 대상 아님", None
    if homes != 1:
        return "1주택 요건 불충족", None
    if hold < 2:
        return "보유 2년 미만", None
    if adjusted and live < 2:
        return "조정지역 취득: 거주 2년 미만", None
    if price > KR_CAP:
        return "12억 초과 고가주택: 안분 산식 미열람", None
    return "비과세", 0


def us_taxable(gain, filing, owned, used, last_excl_years=99):
    """§121: 5년 중 2년 소유·사용, 2년에 1회. 요건 충족이면 (이익 - 한도) 만 과세 이익."""
    ok = owned >= 2 and used >= 2 and last_excl_years >= 2
    excl = US_CAP[filing] if ok else 0
    return max(gain - excl, 0)


print("[한국] 양도가(억) / 이익(억) / 조건 -> 결과")
cases = [(10, 3, dict(hold=3)), (12, 7, dict(hold=2)), (12.1, 0.5, dict(hold=10)),
         (15, 5, dict(hold=10)), (9, 2, dict(hold=1)), (9, 2, dict(hold=4, adjusted=True, live=1)),
         (9, 2, dict(hold=4, homes=2)), (9, 2, dict(hold=4, abroad=True))]
for price, gain, kw in cases:
    word, tax = korea(int(price * 1e8), int(gain * 1e8), **kw)
    cond = ",".join(f"{k}={v}" for k, v in kw.items())
    print(f"  {price}/{gain} {cond}\n      -> {word}" + ("" if tax is None else f" (세금 {tax})"))

print("[미국] 이익 $ -> 과세 이익 $ (단독 / 부부)")
for gain in (200_000, 250_000, 400_000, 500_000, 900_000):
    s = us_taxable(gain, "single", 5, 5)
    j = us_taxable(gain, "joint", 5, 5)
    print(f"  {gain:>8,} -> {s:>8,} / {j:>8,}")

print("[미국] 요건 하나가 빠지면 (부부, 이익 $400,000)")
print("  사용 1년        :", f"{us_taxable(400_000, 'joint', 5, 1):,}")
print("  1년 전에 제외 사용:", f"{us_taxable(400_000, 'joint', 5, 5, 1):,}")
