# 08_risk_detection_break.py
# 목표: break를 사용해 위험 감지 시 반복을 즉시 종료한다

# 1. 이벤트 목록을 차례로 "검사: O"  출력
event_list = ["정상 작동", "이상 없음","치명적 결함", "치명적 오류", "정상 작동"]
print("이벤트 목록:", event_list)
print()

#2. 이벤트에 "치명적"이 포함되어 있으면 "🟥즉시 중단 - 관제길 호출" 출혓후 반복을 바로 끝낸다
for event in event_list:
    print(f"검사: {event}")
    if "치명적" in event:
        print("🟥즉시 중단 - 관제길 호출")
        break

print()

#3. 점수 목록에서 80이상 첫 점수를 만나면 
# "첫 위험 점수 O 발견" 출력 후 멈춘다. 
# 그 전 점수는 "O점 정상"
scores = [70, 65, 80, 75, 90]
print("점수 목록:", scores)
for score in scores:
    if score >= 80:
        print(f"첫 위험 점수 {score} 발견")
        break
    print(f"{score}점 정상")

