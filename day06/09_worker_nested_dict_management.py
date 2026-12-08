# 09_worker_nested_dict_management.py
# 목표: 작업자별 PPE 상태·위치·시간을 중첩 딕셔너리로 통합 관리한다

workers = {
    "W001": {"name": "김안전", "zone": "A구역", "time": "09:00",
             "ppe": {"helmet": True, "vest": True}},
    "W002": {"name": "이작업", "zone": "B구역", "time": "09:10",
             "ppe": {"helmet": True, "vest": False}},
    "W003": {"name": "박관리", "zone": "B구역", "time": "09:20",
             "ppe": {"helmet": False, "vest": False}},
}
print(workers)

# 1. workers["W002"]["ppe"]["vest"] 처럼 3단계로 꺼내기
print(workers["W002"]["ppe"]["vest"])

# 2. 헬멧, 조끼 중에 하나라도 없으면 "x 이름 (구역 시간)" 출력
for wid, worker in workers.items():
    if not (worker["ppe"]["helmet"] and worker["ppe"]["vest"]):
        print(f"x {worker['name']} ({worker['zone']} {worker['time']})")

# 3. 이 작업이 조끼를 착용 -> 안쪾 값을 True로 바꾸기
workers["W002"]["ppe"]["vest"] = True
print(workers["W002"]["ppe"]["vest"])

# 4. 안전 착용 인원을 세어 "안전 착용 O/3명"
safe = 0
for wid, worker in workers.items():
    if worker["ppe"]["helmet"] and worker["ppe"]["vest"]:
        safe += 1
print(f"안전 착용 {safe}/{len(workers)}명")
