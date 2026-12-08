# 06_camera_event_dict_counter.py
# 목표: 이벤트에서 카메라별·작업자별 통계를 keys/values/items로 만든다

events = [("CAM01", "김안전", 30),
          ("CAM03", "이작업", 65),
          ("CAM01", "박관리", 78),
          ("CAM02", "김안전", 82)]

print(events)

# 1. (카메라, 이름, 점수) 이벤트에서 카메라별 건수를 센다
counts = {}
for cam, name, score in events:
    counts[cam] = counts.get(cam, 0) + 1
print(counts)

# 2. items()오  "CAMOO: O건" 출력
for cam, cnt in counts.items():
    print(f"{cam}: {cnt}건")

# 3. keys()로 카메라 목록, values()의 합으로 "총: O건"
print(f"카메라 목록: {list(counts.keys())}")
print(f"총: {sum(counts.values())}건")

