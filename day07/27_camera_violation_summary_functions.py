# 27_camera_violation_summary_functions.py
# 목표: 위반 세기·연속 알림·유형 집계를 함수로 만들어 관제 노트에 저장한다
# 문제 - 카메라별 프레임 감지 기록과 이벤트로 일일 요약을 만드는 함수 4개를 작성하라.

# 출력 예시 )
# [CAM03] 위반 7/20프레임 (35%)
# 연속 알림 프레임: [3, 13]
# CAM03 2연속 기준: [2, 12]

# 데이터
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}

# 만들 함수
# 1. count_violations(detections) → X 프레임 수
def count_violations(detections):
    return detections.count("X")

# 2. find_alert_frames(detections, n=3) → X가 n번 연속된 순간의 프레임 번호 리스트
def find_alert_frames(detections, n=3):
    alert_frames = []
    consecutive = 0

    for i, detection in enumerate(detections, start=1):
        if detection == "X":
            consecutive += 1
        else:
            consecutive = 0

        if consecutive == n:
            alert_frames.append(i)

    return alert_frames

# 3. count_by(events, key) → {key 값: 건수}
def count_by(events, key):
    counts = {}

    for event in events:
        value = event[key]
        counts[value] = counts.get(value, 0) + 1

    return counts

# 4. summarize(name, detections, events) → 요약 3줄을 리스트로 반환 (1~3 사용)
def summarize(name, detections, events):
    violations = count_violations(detections)
    alert_frames = find_alert_frames(detections)
    event_counts = count_by(events, "type")

    return [
        f"[{name}] 위반 {violations}/{len(detections)}프레임 ({violations / len(detections):.0%})",
        f"연속 알림 프레임: {alert_frames}",
        f"유형별 집계: {event_counts}"
    ]

# 출력
for name, (detections, events) in cams.items():
    print("\n".join(summarize(name, detections, events)))
    print()

print(f"CAM03 2연속 기준: {find_alert_frames(cams['CAM03'][0], 2)}")