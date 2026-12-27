"""18장: 미국 쪽에서 확인된 사실만 숫자로 바꿔 본다. 표준 라이브러리, 가상 입력.
한국 쪽 세금은 소득 분류가 미해결이라 계산하지 않는다."""

NRA_RATE = 0.30          # 서류 없는 비거주 외국인 원천징수
EARLY_RATE = 0.10        # 59.5세 전 인출 추가세
EARLY_AGE = 59.5


def us_side(amount, age, periodic, treaty_form, citizen):
    """(원천징수, 추가세, 설명). None 은 '계산하지 않음'."""
    extra = amount * EARLY_RATE if age < EARLY_AGE else 0.0
    if citizen:
        return None, extra, "시민권 유보: 미국 일반 과세(세율은 다른 소득에 달림)"
    if periodic and treaty_form:
        return 0.0, extra, "조약 제23조 + 서류: 원천 0 가능"
    if periodic:
        return amount * NRA_RATE, extra, "서류 없음: 30% 원천"
    return amount * NRA_RATE, extra, "일시금: 조약 문구 없음, 30% 원천 가정"


CASES = [
    ("66세 정기, 서류 있음", 20_000, 66, True, True, False),
    ("66세 정기, 서류 없음", 20_000, 66, True, False, False),
    ("55세 일시금", 100_000, 55, False, False, False),
    ("66세 일시금", 100_000, 66, False, True, False),
    ("66세 미국 시민", 20_000, 66, True, True, True),
]
for name, amt, age, periodic, form, citizen in CASES:
    wh, extra, why = us_side(amt, age, periodic, form, citizen)
    wh_text = "계산 안 함" if wh is None else f"${wh:,.0f}"
    print(f"{name}: 인출 ${amt:,}")
    print(f"  원천 {wh_text}, 추가세 ${extra:,.0f} | {why}")
print("한국 소득 분류: 미해결 -> 한국 세금 계산 없음")

# 같은 인출이라도 생일 하나로 추가세가 갈린다
print("\n[10만 달러 일시금, 나이별 추가세]")
for age in (59, 59.5, 60):
    print(f"  {age}세: ${us_side(100_000, age, False, False, False)[1]:,.0f}")
