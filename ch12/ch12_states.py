"""12장: 카드 완성 상태의 점검 규칙을 표준 라이브러리로 다시 쓴다(가상 카드)."""

FIELDS = ("status", "asset", "income", "domestic_law", "treaty", "withholding",
          "final_tax_credit", "reporting", "fx_date", "migration_stage", "sources", "unresolved")
STATES = ("complete", "numbers-with-open-items", "partly-unresolved", "unresolved-card", "design-only")
ALWAYS_OPEN = STATES[2:]


def make(filled, numbers=None, state="complete", open_in_scope=False):
    """통과하면 (True, 범위 안 미해결), 막히면 (False, 까닭)."""
    missing = [f for f in FIELDS if f not in filled]
    if missing:
        return False, "빠진 칸 " + ",".join(missing)
    if state not in STATES:
        return False, "모르는 상태 말"
    if state == "complete" and open_in_scope:
        return False, "미해결이 남았는데 완성이라고 부름"
    if state == "numbers-with-open-items" and not (numbers and open_in_scope):
        return False, "숫자와 미해결이라면서 숫자 또는 미해결 표시가 없음"
    return True, open_in_scope or state in ALWAYS_OPEN


full = dict.fromkeys(FIELDS, "해당 없음")
no_fx = {k: v for k, v in full.items() if k != "fx_date"}
tries = [
    ("설계만, 숫자 없음", full, None, "design-only", False),
    ("설계만을 완성으로", full, None, "complete", True),
    ("완성, 미해결 없음", full, None, "complete", False),
    ("숫자와 미해결, 숫자 없음", full, None, "numbers-with-open-items", True),
    ("숫자와 미해결, 숫자 1개", full, [{"tax": 0}], "numbers-with-open-items", True),
    ("숫자 있으나 미해결 표시 없음", full, [{"tax": 0}], "numbers-with-open-items", False),
    ("일부 미해결", full, None, "partly-unresolved", False),
    ("새 상태 말 만들기", full, None, "almost-done", False),
    ("fx_date 칸 빠짐", no_fx, None, "design-only", False),
]
for name, f, nums, state, op in tries:
    ok, info = make(f, nums, state, op)
    tail = f"범위 안 미해결={info}" if ok else info
    print(f"{'통과' if ok else '막힘'} | {name} | {state}\n     {tail}")
