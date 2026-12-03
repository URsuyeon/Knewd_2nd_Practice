# 19_camera_event_counter.py
# 목표: 이벤트 로그에서 카메라별 발생 횟수를 집계하고 최다 카메라를 찾는다

# 문제 이벤트 로그를 순회하며 카메라별 발생 횟수를 세고, 가장 많이 발생한 카메라를 찾아라.
events = ["CAM01", "CAM02", "CAM01", "CAM03", "CAM01", "CAM02"]

# 출력 세줄
# 1. 카메라별 횟수 "CAM01:O CAM02:O CAM03:O"
# 이벤트 별로 중복 카운트를 하고, 카메라별로 출력
c_count = {}
for event in events:
    c_count[event] = c_count.get(event, 0) + 1
for camera, count in c_count.items():
    print(f"{camera}:{count}", end=" ")

# 2. 최다 발생 카메라 "최다 발생: "
max_camera = max(c_count, key=c_count.get)
print(f"\n최다 발생: {max_camera}")

# 3. 검산 "합계  건/ 이벤트 건"
print(f"합계 {sum(c_count.values())}건/ 이벤트 {len(events)}건")

