# 24_frame_violation_counter.py
# 목표: 프레임별 안전모 감지 결과를 순회하며 위반 횟수·비율을 구하고 연속 위반을 알린다

# 문제 - 프레임별 감지 결과 문자열을 순회하며 안전모 위반을 집계하라.

detections = "OOOXOOXXXOOOOXXOOOOO" # (O 착용, X 미착용, 1글자 㚬 프레임 1장)

# 출력
# 1. X인 프레임마다 "프레임 OO: 안전모 미착용" (프레임 번호는 1부터, 두 자리)
for i, detection in enumerate(detections):
    if detection == "X":
        print(f"프레임 {i+1:02d}: 안전모 미착용")

# 2. "전체 O프라임 중 위반 O회 (O%)" (비율은 정수로)
count = detections.count("X")
print(f"전체 {len(detections)}프레임 중 위반 {count}회 ({count / len(detections) * 100:.0f}%)")

# 3. X가 3프레임 연속되는 순간에만 "🚨 프레임 OO: 3프레임 연속 미착용 - 알림"
for i in range(len(detections) - 2):
    if detections[i:i+3] == "XXX":
        print(f"🚨 프레임 {i+1:02d}: 3프레임 연속 미착용 - 알림")
 