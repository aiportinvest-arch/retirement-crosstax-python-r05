"""1장: 같은 시장 경로로 A·B 를 짝지으면 무엇이 달라지나 (표준 라이브러리, 가상 입력)."""
import math
import random
import statistics

MONTHS, YEARS, BLOCK, K = 360, 30, 12, 400


def block_index(n, total, block, rng):
    out, pos = [], rng.randrange(total)
    for _ in range(n):
        out.append(pos)
        pos = rng.randrange(total) if rng.random() < 1.0 / block else (pos + 1) % total
    return out

def wealth(ret, drag, monthly=100.0):
    """매달 monthly 를 넣고, 해마다 평가액에서 drag 비율을 세금으로 뗀다."""
    v = 0.0
    for m, r in enumerate(ret):
        v = (v + monthly) * (1.0 + r)
        if m % 12 == 11:
            v *= 1.0 - drag
    return v

def main():
    rng = random.Random(1)
    sample = [rng.gauss(0.006, 0.045) for _ in range(300)]      # 가상의 월 수익 25년
    paired, unpaired = [], []
    for _ in range(K):
        ia = block_index(MONTHS, len(sample), BLOCK, rng)
        ib = block_index(MONTHS, len(sample), BLOCK, rng)       # 따로 뽑은 경로
        a = wealth([sample[i] for i in ia], 0.004)              # A: 해마다 0.4% 세금
        b_same = wealth([sample[i] for i in ia], 0.0)           # B: 같은 경로, 세금 없음
        b_other = wealth([sample[i] for i in ib], 0.0)          # B: 다른 경로
        paired.append((math.log(a) - math.log(b_same)) / YEARS * 100)
        unpaired.append((math.log(a) - math.log(b_other)) / YEARS * 100)
    for name, x in (("같은 경로", paired), ("다른 경로", unpaired)):
        m, s = statistics.fmean(x), statistics.stdev(x)
        print(f"{name}: 평균 d {m:+.3f}%p  표준편차 {s:.3f}%p  평균의 표준오차 {s / math.sqrt(K):.4f}%p")
    print(f"표준편차 비율(다른/같은): {statistics.stdev(unpaired) / statistics.stdev(paired):.0f}배")


if __name__ == "__main__":
    main()
