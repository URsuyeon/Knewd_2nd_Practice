# 09_event_serach_statistcs.py
# 목표: index, count로 이벤트 분석 통계를 만든다

events = ["09:00 정상", "09:15 위험",
          "09:30 정상", "09:45 PPE미착용"]

# 1. count는 완전히 같은 값만 센다는 것을 확인 ("정상" -> 0)
print(events.count("정상")) 

# 2. "정상"이 들어 있는 이벤트 수를 for+in 으로 세어 "정상 O건"
nomal = 0
for e in events:
    if "정상" in e:
        nomal += 1
print(f"정상 {nomal}건")

# 3. "09:15 위험"의 첫 위치를 index로 찾아 "첫 위험: O번"
print(f"첫 위험: {events.index('09:15 위험')+1}번")

# 4. 카메라 로그에서 CAM01-03 각각의 등장 횟수를 "CAMOO: O회"
cam_logs = ["CAM01", "CAM03", "CAM01", "CAM02"]
for cam in ["CAM01", "CAM02", "CAM03"]:
    print(f"{cam}: {cam_logs.count(cam)}회")