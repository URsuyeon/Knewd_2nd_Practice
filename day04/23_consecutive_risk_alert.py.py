# 23_consecutive_risk_alert.py
# 목표: 연속 카운터 패턴으로 3회 연속 위험일 때만 알림을 발생시킨다
# 문제 - 시간 순서대로 들어온 위험 점수에서 70점 이상이 3회 연속일 때만 알림을 출력하라

# 기준: 70점 이상 / 3회 연속
scores = [30, 45, 80, 85, 90, 60, 75, 88, 92, 95]

# 규칙
# 1. 70점 이상이면 연속 횟수 +1, 70점 미만이면 연속 횟수를 0으로
# 2. 연속 횟수가 딱 3이 되는 순간에만 알림 한 번
count = 0

# 출력
# 매 시점 "TO 점수 O 연속 O"  enumerate(scores,start=1)
for time, score in enumerate(scores, start=1):
    if score >= 70:
        count += 1
    else:
        count = 0
    print(f"T{time} 점수 {score} 연속 {count}")

    # 알림 시점에는 그 앞에 "🚨TO: 3회 연속 위험 - 알림"
    if count == 3:
        print(f"🚨T{time}: 3회 연속 위험 - 알림")
        count = 0


