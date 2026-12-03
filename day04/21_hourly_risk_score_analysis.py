# 21_hourly_risk_score_analysis.py
# 목표: 시간별 점수 데이터로 합계·평균·최댓값을 계산하고 위험 시간대를 찾는다

# 문제 - 시간별 위험 점수의 함계, 평균, 최고 점수를 구하고, 70점 이상인 시간대를 출력하라.

times = ["09:00", "10:00", "11:00", "12:00", "13:00"] 
scores = [25, 35, 78, 45, 82]

# 출력
# 1. "합계 O, 평균 O" (평균의 소수점 첫째 자리까지)
total = sum(scores)
print(f"합계 {total}점, 평균 {total / len(scores):.1f}점")

# 2. "최고 O점 (시간)" (최고 점수가 나온 시간도 함께)
max_score = max(scores)
print(f"최고 {max_score}점 ({times[scores.index(max_score)]})")

# 3. 70점 이상인 시간대만 "⚠ 시간 O점" 
for time, score in zip(times, scores):
    if score >= 70:
        print(f"⚠ {time} {score}점")
