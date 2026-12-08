# 16_camera_hourly_event_statistics.py
# 목표: 이벤트 데이터를 카메라별·시간대별·카메라㚋유형으로 집계한다
# 문제 - (시간, 카메라, 유형, 점수) 이벤트 6건을 네 가지 기준으로 집계하라.

# 출력 예시)
# 시간대별: {09시: 3, 10시: 2, 11시: 1}
# CAM03: {위험: 2}

# 데이터
events = [("09:05", "CAM01", "정상", 25), ("09:15", "CAM03", "위험", 78),
          ("09:40", "CAM01", "PPE미착용", 60), ("10:20", "CAM01", "위험", 82),
          ("10:45", "CAM02", "정상", 30), ("11:10", "CAM03", "위험", 91)]

# 1. "카메라별: {카메라: 건수}"
cam_count = {}
for e in events:
    cam = e[1]
    cam_count[cam] = cam_count.get(cam, 0) + 1
print(f"카메라별: {dict(sorted(cam_count.items()))}")

# 2. "시간대별: {"09시": 건수, ...}" (시간의 앞 두 글자)
hour_count = {}
for e in events:
    hour = e[0][:2] + "시"
    hour_count[hour] = hour_count.get(hour, 0) + 1
print(f"시간대별: {dict(sorted(hour_count.items()))}")

# 3. 카메라마다 "CAM01: {유형: 건수}" {카메라 -> 유형 -> 건수의 2단계 집계}
type_count = {}
for e in events:
    cam = e[1]
    type = e[2]
    type_count[cam] = type_count.get(cam, {})
    type_count[cam][type] = type_count[cam].get(type, 0) + 1

for cam, counts in sorted(type_count.items()):
    print(f"{cam}: {counts}")

# 4. "카메라별 최고 점수: {카메라 건수}"
max_score = {}
for e in events:
    cam = e[1]
    score = e[3]
    max_score[cam] = max(max_score.get(cam, 0), score)
print(f"카메라별 최고 점수: {dict(sorted(max_score.items()))}")

