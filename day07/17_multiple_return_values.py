# 17_multiple_return_values.py
# 목표: 한 함수에서 여러 값을 함께 돌려주고 언패킹으로 받는다

# 1. calc_stats(scores) : 평균, 최고, 최저를 함께 반환
def calc_stats(scores):
    return sum(scores) / len(scores), max(scores), min(scores)

# 2. avg, high, low로 받아 "평균 70.0, 최고 92, 최저 45" 출력
avg, high, low = calc_stats([78, 65, 92, 45])
print(f"평균 {avg:.1f}, 최고 {high}, 최저 {low}")

# 3. check_score(score) : 0~100이면 (점수, None), 아니면 (None, "범위 밖 점수")
def check_score(score):
    if 0 <= score <= 100:
        return score, None
    else:
        return None, "범위 밖 점수"

for s in [85, 150]:
    value, err = check_score(s)
    if err is not None:
        print(f"{s}: 오류 - {err}")
    else:
        print(f"{s}: 정상 값 {value}")