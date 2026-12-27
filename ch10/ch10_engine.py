"""10장: 고정 예시 K3·K2 함수를 직접 불러 계단과 문턱을 확인한다."""
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch10/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book10_tax" / "engine10"))
import fixed10b  # noqa: E402
import fixed10v3  # noqa: E402

rows = fixed10b.k3()["rows"]
print("K3 (만 원): 금융소득 | 근로자 세금·추가 보험료 | 은퇴자 보험료")
for r in rows:
    print(f"  {r['financial_income']/1e4:6,.0f} "
          f"{r['tax_employee_pay70m']/1e4:6.1f} "
          f"{r['health_extra_employee']/1e4:6.1f} "
          f"{r['health_retiree_income_part']/1e4:6.1f}")
print("구간별 1원당 늘어난 소득세(근로자)")
for a, b in zip(rows, rows[1:]):
    df = b["financial_income"] - a["financial_income"]
    dt = b["tax_employee_pay70m"] - a["tax_employee_pay70m"]
    print(f"  {a['financial_income']/1e4:6,.0f}→"
          f"{b['financial_income']/1e4:6,.0f}: {dt/df:.1%}")
print("K2 v3 (만 원): 국민연금, 사적연금 | 고른 세금 | 분리만")
for r in fixed10v3.k2()["rows"]:
    p = r["private_pension"]
    tag = "1,500만+1원" if p == 15_000_001 else f"{p/1e4:,.0f}"
    print(f"  {r['public_pension']/1e4:5,.0f} {tag:>10s} | "
          f"{r['tax_increment_chosen']/1e4:6.1f} | "
          f"{r['separate_option_alone']/1e4:6.1f}")
