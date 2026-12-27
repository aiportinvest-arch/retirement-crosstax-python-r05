# 25장 (a) 과세 범위의 세 갈래만 옮긴 연습 (세율·예외·조약은 넣지 않음)
KIND = {"일본": "world", "중국": "world", "대만": "source", "홍콩": "source", "싱가포르": "exempt"}
TREATY_US = {"일본", "중국"}
TREATY_KR = {"일본": "조약", "중국": "조약", "대만": "약정", "홍콩": "조약", "싱가포르": "조약"}


def in_scope(place, resident, domestic):
    """그 나라 국내 원천이면 언제나 범위 안. 국외 원천은 갈래에 따라 다르다."""
    if domestic:
        return True
    return resident and KIND[place] == "world"


print(f"{'곳':<6}{'거주·국내':<8}{'거주·국외':<8}{'비거주·국내':<9}{'비거주·국외'}")
for place in KIND:
    cells = [in_scope(place, r, d) for r in (True, False) for d in (True, False)]
    print(f"{place:<6}" + "".join(f"{'과세' if c else '밖':<9}" for c in cells))

print("\n가상의 사람: 거주지 X, 소득은 국외 원천 배당")
for place in KIND:
    a = in_scope(place, True, False)
    note = "국외 원천 배당이 범위에 든다" if a else "범위 밖(예외는 따로 확인)"
    print(f" {place}: {note} | 미국 조약 {'있음' if place in TREATY_US else '없음'} | 한국 {TREATY_KR[place]}")

print("\n이 연습에 없는 것")
for item in ("일본 비영주자의 국외 소득 중 국내 지급·송금분", "중국의 외국인 단기 거주 취급", "싱가포르의 수령분 일부 과세",
             "대만의 국외 소득 최저한세(확인하지 못함)"):
    print(" -", item)

print("\n갈래별 묶음")
for kind, label in (("world", "전 세계 소득"), ("source", "원천지"), ("exempt", "국외 소득 대체로 면세")):
    print(f" {label}:", ", ".join(p for p, k in KIND.items() if k == kind))
