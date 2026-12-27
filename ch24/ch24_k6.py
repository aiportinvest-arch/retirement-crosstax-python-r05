# 24장 (b) 고정 예시 K6과 규칙 파일의 공제·세율을 직접 읽는다
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
if "AIPORT_ROOT" not in os.environ:
    print("연구 코드가 없으면 ch24/out/ 출력을 읽는다")
    sys.exit(2)
root = Path(os.environ["AIPORT_ROOT"])
sys.path.insert(0, str(root / "book10_tax" / "engine10"))
import fixed10 as F1        # noqa: E402

rules = json.loads((root / "book10_tax" / "engine10" / "rules" / "rules10_kr.json").read_text(encoding="utf-8"))
ded = rules["inheritance_gift"]["gift_deduction_10y"]
print("공제 근거:", ded["article"], "| 법 상태", ded["law_status"])
for who, v in ded["value"].items():
    print(f" {who}: {v / 1e4:,.0f}만 원")
for key in ("inheritance_scope", "gift_scope"):
    item = rules["inheritance_gift"][key]
    print(f"{item['article']}: {item['value']}")

law = json.loads((root / "book5" / "data" / "statutes" / "ko_tax_2026-07-01.json").read_text(encoding="utf-8"))
print("세율표:", " / ".join(f"{'초과' if u is None else format(u // 100_000_000, ',') + '억 이하'} {r:.0%}" for u, r in law["inheritance_gift"]["rates"]))

res = F1.k6()
for r in res["rows"]:
    once, four = r["tax_once_at_30"], r["tax_four_times_0_10_20_30"]
    print(f"총 {r['total_gift'] // 100_000_000}억: 한 번 {once / 1e4:,.0f}만 / 네 번 {four / 1e4:,.0f}만 / 차이 {(once - four) / 1e4:,.0f}만 ({(once - four) / once:.0%} 감소)")
print("뺀 것:", res["simplification"])
