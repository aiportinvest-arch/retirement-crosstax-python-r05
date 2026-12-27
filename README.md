# 국경을 넘는 세금, 증거만큼만 따져라 — 파이썬 코드판 (퇴직연금 시리즈 5권)의 코드

지은이 Jason Lee. 책에 실린 실험 스크립트와 실행 결과를 장별로 모은 저장소입니다.

## 구성

| 폴더 | 장 | 스크립트 |
|---|---|---|
| `ch01/` | 1장 무엇을 어떻게 묻나: 국경 사례 지도 | ch01_judge.py, ch01_pair.py |
| `ch02/` | 2장 30년 세금이 깎는 몫 | ch02_engine.py, ch02_fintax.py |
| `ch03/` | 3장 분배하는 펀드, 유보하는 펀드 | ch03_engine.py, ch03_split.py |
| `ch04/` | 4장 손실·이익 수확 | ch04_engine.py, ch04_lots.py |
| `ch05/` | 5장 이름이 아니라 구조가 세금을 정한다 | ch05_engine.py, ch05_struct.py |
| `ch06/` | 6장 혜택 계좌는 얼마나 더 남기나 | ch06_accounts.py, ch06_values.py |
| `ch07/` | 7장 어떤 조건에서 어느 계좌에: 자산 위치 | ch07_engine.py, ch07_location.py |
| `ch08/` | 8장 지금 공제받을까, 나중에 낼까 | ch08_engine.py, ch08_swap.py |
| `ch09/` | 9장 꺼내는 순서: 계좌 사이와 계좌 안 | ch09_engine.py, ch09_solve.py, ch09_values.py |
| `ch10/` | 10장 세금·사회보험료를 반영한 가처분소득: 문턱은 계단이다 | ch10_engine.py, ch10_steps.py |
| `ch11/` | 11장 집을 팔 때·주택연금으로 바꿀 때 | ch11_card.py, ch11_house.py |
| `ch12/` | 12장 다른 부동산 보유 방식의 세후: 임대 실물과 계좌 안 리츠 | ch12_cards.py, ch12_states.py |
| `ch13/` | 13장 가상자산: 시행 중·시행 예정·제안 | ch13_lawchip.py, ch13_rules.py |
| `ch14/` | 14장 두 번 과세되나: 사람·자산·소득·단계·시간 | ch14_engine.py, ch14_flow.py |
| `ch15/` | 15장 같은 지수, 세 갈래 30년 | ch15_engine.py, ch15_judge.py, ch15_sens.py |
| `ch16/` | 16장 환율이 바꾸는 세금 | ch16_card.py, ch16_fx.py |
| `ch17/` | 17장 어떤 지위로 과세되나 | ch17_presence.py, ch17_status.py |
| `ch18/` | 18장 나라를 옮기면 연금은: 미국에서 돌아온 사람의 401(k)·IRA | ch18_card.py, ch18_pension.py |
| `ch19/` | 19장 신고표와 과세표는 다르다 | ch19_check.py, ch19_pfic.py |
| `ch20/` | 20장 국경을 넘는 상속·증여 | ch20_check.py, ch20_estate.py |
| `ch21/` | 21장 미국에 사는 영주권자의 한국 자산 | ch21_card2.py, ch21_limit.py |
| `ch22/` | 22장 ISA를 해부하다 | ch22_isa.py, ch22_values.py |
| `ch23/` | 23장 연금소득 분리과세 선택의 갈림길: 1,500만 원 | ch23_engine.py, ch23_pension.py |
| `ch24/` | 24장 가족 간 이전: 증여공제 주기와 상속 시점 | ch24_gift.py, ch24_k6.py |
| `ch25/` | 25장 동아시아: 거주자·소득·자산 범위와 세제 계좌 자격 | ch25_check.py, ch25_scope.py |
| `ch26/` | 26장 결론: 증거가 말하는 세금, 말하지 못하는 세금 | ch26_filter.py, ch26_map.py |

각 장 폴더의 `out/` 에 저자의 환경에서 실제로 돌려 얻은 출력이 있습니다.

## 실행

환경: Python 3.10 이상. 연구 코드를 읽는 스크립트는 `numpy` 가 필요할 수 있습니다.

```
python -B ch01/ch01_judge.py
```

- 가상 입력을 쓰는 스크립트는 다른 자료 없이 돕니다.
- 연구 코드와 값 파일을 읽는 스크립트는 환경변수 `AIPORT_ROOT`(연구 코드 루트)를 지정해야 돕니다. 이 저장소에는 연구 엔진, 값 파일, 시장 자료, 사이트 소스가 들어 있지 않습니다. 변수가 없으면 안내 한 줄을 찍고 종료 코드 2 로 끝납니다. 이때는 각 `out/` 의 출력을 읽으십시오.
- 교육용 계산이며 투자 권유나 세금 자문이 아닙니다.

## 라이선스

MIT (LICENSE)
