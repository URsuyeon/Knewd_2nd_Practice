# 14_data_structure_selection.py

# 목표: 6가지 현장 상황마다 알맞은 자료구조를 골라 만들고 결과를 출력한다
# 문제 -  6가지 상황마다 자료구조를 직접 골라 만들고, 한 줄씩 결과를 출력하라.

# 출력
# 이벤트 3건, 마지막 09:30 / W002 - 이작업 / CAM02 위치 x=300, y=150
# CAM03 켜짐? False / 카메라별 위험: {'CAM02': 1, 'CAM01': 1} / 종일 근무: {'이작업'}

# 1.  시간 순으로 쌓이는 이벤트 3건 (09:00 CAM01 정상 / 09:15 CAM02 위험 / 09:30 CAM01 위험)
events = [
    {"time": "09:00", "cam": "CAM01", "type": "정상"}
]
events.append({"time": "09:15", "cam": "CAM02", "type": "위험"})
events.append({"time": "09:30", "cam": "CAM01", "type": "위험"})

print(f"이벤트 {len(events)}건, 마지막 {events[-1]['time']}")

# 2. ID로 찾는 작업자 (W001 김안전, W002 이작업)
workers = {
    "W001": "김안전",
    "W002": "이작업",
}
print(f"W002 - {workers['W002']}")

# 3. 바뀌면 안 되는 카메라 좌표 (CAM01(120, 80), CAM02(300, 150))
CAM_POS = {
    "CAM01": (120, 80),
    "CAM02": (300, 150),
}
x, y = CAM_POS["CAM02"]
print(f"CAM02 위치 x={x}, y={y}")

# 4. 켜진 카메라 목록 (CAM01, CAM02)
cam_on = {"CAM01", "CAM02"}
print(f"CAM03 켜짐? {'CAM03' in cam_on}")

# 5. 카메카별 "위험" 건수
danger_count = {cam: 0 for cam in CAM_POS}

for event in events:
    if event["type"] == "위험":
        danger_count[event["cam"]] += 1

print(f"카메라별 위험: {danger_count}")

# 6. 오전(김안전, 이작업)과 오후(이작업, 박관리)에 모두 일한 사람
morning = {"김안전", "이작업"}
afternoon = {"이작업", "박관리"}
print(f"종일 근무: {morning & afternoon}")