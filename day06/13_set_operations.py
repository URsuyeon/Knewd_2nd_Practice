# 13_set_operations.py
# 목표: 집합 연산으로 중복 제거, 교집합·차집합을 만든다

# 1. 감지 로그 에서 중복을 없애 카메라 종류의 대수 출력

log = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM03"]

cam_set = set(log)
print(F"카메라 {len(cam_set)}대: {sorted(cam_set)}")

# 2. 오전, 오후 작업자로 오늘 정원(합), 종일 근무(교), 오전만(차)
morning = {"김안전", "이작업", "박관리"}
afternoon = {"박관리", "정안전", "최작업"}

print(f"오늘 정원: {sorted(morning | afternoon)}")
print(f"종일 근무: {sorted(morning & afternoon)}")
print(f"오전만: {sorted(morning - afternoon)}")

# 3. 필수 보호구 집합에서 착용한 것을 빼 미착용 목록
required = {"helmet", "vest", "shoes"}
not_worn = {"helmet"}
print(f"미착용: {sorted(required - not_worn)}")
