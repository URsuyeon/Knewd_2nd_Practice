# 06_list_membership_check.py
# 목표: in으로 작업자·카메라·키워드의 등록 여부를 검사한다

registered = ["김안전", "이작업", "박관리"]
active_cams = ["CAM01", "CAM02", "CAM04"]
danger_kw = ["위험감지", "낙상감지", "PPE미착용"]


# 조건
# 1. 이름을 입력받아 등록 명단에 있으면 "✓ 이름: 등록" 없으면 "✗ 이름: 미등록"
name = input("이름을 입력하세요: ").strip()
if name in registered:
    print(f"✓ {name}: 등록")
else:
    print(f"✗ {name}: 미등록")

# 2. CAM03이 활성 카메라 목록에 없으면 "⚠ CAM03 꺼져 있음"
cam = "CAM03"
if cam not in active_cams:
    print(f"⚠ {cam} 꺼져 있음")

# 3. 들어온 이벤트 중 위험 키워드 목록에 있는 것만 "⚠ 이벤트" 출력
incoming_events = ["정상", "낙상감지", "정상", "PPE미착용"]
for event in incoming_events:
    if event in danger_kw:
        print(f"⚠ {event}")


