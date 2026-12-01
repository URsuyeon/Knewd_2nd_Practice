# risk_score_accumulator.py
# 1. 누적 변수 초기화
total_risk = 0
event_count = 0
event_log = ""

# 2. 이벤트 5건 누적
# 3. 메시지 += 패턴: 빈 문자열에 로그 한줄씩 추가

# 이벤트 1
total_risk += 20
event_count += 1
event_log += "안전모 미착용: +20점\n"

# 이벤트 2
total_risk += 15
event_count += 1
event_log += "안전조끼 미착용: +15점\n"

# 이벤트 3
total_risk -= 20
event_count += 1
event_log += "안전모 착용: -20점\n"

# 이벤트 4
total_risk -= 15
event_count += 1
event_log += "안전조끼 착용: -15점\n"

# 이벤트 5
total_risk += 30
event_count += 1
event_log += "작업시간 초과: +30점\n"

print("이벤트 로그")
print(event_log)
print(f"이벤트: {event_count}회")
print(f"위험점수: {total_risk}점")