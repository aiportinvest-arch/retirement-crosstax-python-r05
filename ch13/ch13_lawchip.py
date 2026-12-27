"""13장: 화면의 법 상태 색 규칙을 옮기고, 날짜 판단을 덧붙인다(날짜 판단은 사이트에 없다)."""
import re
from datetime import date

INFORCE = re.compile(r"^(시행 중|In force|En vigor)")
START = date(2027, 1, 1)          # 가상자산소득 과세: 이 날 이후 양도·대여분


def lawchip_class(word):
    return "cx-law" + ("" if INFORCE.match(word) else " soon")


def kr_crypto_state(sold):
    return "시행 중" if sold >= START else "시행 예정"


print("[화면 색 규칙]")
for w in ("시행 중", "In force", "En vigor", "시행 중(비율식 미확인)", "시행 중(일부)",
          "시행 예정", "제안", "가정", "  시행 중"):
    print(f"  {w!r:<20} -> {lawchip_class(w)}")

print("[파는 날에 따라]")
for d in (date(2026, 10, 13), date(2026, 12, 31), date(2027, 1, 1), date(2027, 6, 30)):
    w = kr_crypto_state(d)
    print(f"  {d}  {w:<5} -> {lawchip_class(w)}")


def overseas_report(month_end_balances, threshold=500_000_000):
    """해외금융계좌: 그해 매월 말일 중 하루라도 합계가 기준을 넘으면 다음 해 6월 신고."""
    peak = max(month_end_balances)
    return peak > threshold, peak


print("[해외금융계좌 신고, 가상의 월말 잔액 합계(억 원)]")
for label, bal in (("늘 4억", [4] * 12), ("7월 하루만 6억", [4] * 6 + [6] + [4] * 5),
                   ("딱 5억", [5] * 12), ("연말에 0, 3월에 9억", [1, 2, 9] + [0] * 9)):
    need, peak = overseas_report([b * 100_000_000 for b in bal])
    print(f"  {label:<16} 최고 {peak / 1e8:.0f}억 -> {'신고' if need else '대상 아님'}")
