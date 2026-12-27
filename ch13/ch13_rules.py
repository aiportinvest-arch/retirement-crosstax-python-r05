"""13장: 규칙 파일의 가상자산 항목과 카드 두 장(C12·카드 8)을 읽어 법 상태를 대조한다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch13/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(root)
ENGINE = ROOT / "book10_tax" / "engine10"
sys.path.insert(0, str(ENGINE))
import cards10  # noqa: E402


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


kr, us = load(ENGINE / "rules" / "rules10_kr.json"), load(ENGINE / "rules" / "rules10_us.json")
NAME = {1: "시행 중", 2: "시행 예정", 3: "제안", 4: "가정"}
rows = [("KR 과세 시작", kr["crypto"]["income_tax_start"]),
        ("KR 현물 ETF", kr["crypto"]["spot_crypto_etf"]),
        ("KR 해외계좌에 포함", kr["foreign_account_reporting"]["includes_crypto_accounts"]),
        ("US 브로커 보고", us["crypto_reporting"])]
print("규칙 기준일:", kr["asof"], "/", us["asof"])
for label, r in rows:
    print(f"  {label:<14} 값={r['value']} | {NAME[r['law_status']]} | 확인 단계 {r['verify']}")

for c in (cards10.c12(), cards10.card8()):
    print(f"[{c['id']}] {c['completeness']} | 범위 안 미해결 {c['open_in_scope']} | 숫자 {len(c['numbers'])}줄")
    print("  미해결:", c["unresolved"])

screen = load(ROOT / "site" / "data" / "ko" / "crosstax" / "screen.json")
soon = [r for r in screen["rules"] if not r["state"].startswith("시행 중")]
print("화면 규칙 줄:", len(screen["rules"]), "| '시행 중'이 아닌 줄:", len(soon))
for r in soon:
    print(f"  {r['area']}: {r['rule']} ({r['state']})")
