# 17_access_stay_management.py
# 목표: 출입 기록으로 현재 출입자·이동 경로·위험구역 방문자를 함께 관리한다
# 문제 - 출입 기록 7건으로 지금 현장에 있는 사람과, 그중 위험구역에 다녀온 사람을 찾아라.

# 출력 예시)
# "현재 안: [...]" / 사람마다 "이름: 정문 -> 고압설비실" 
# " 위험 구역 방문자: [...]" / "지금 확인할 사람: [...]"

# 데이터 
access_log = [("08:50", "김안전", "입장", "정문"), ("09:10", "김안전", "이동", "고압설비실"),
              ("09:00", "이작업", "입장", "정문"), ("09:30", "이작업", "이동", "A구역"),
              ("09:40", "박관리", "입장", "정문"), ("10:00", "박관리", "이동", "고압설비실"),
              ("10:20", "박관리", "퇴장", "정문")]
danger_zones = {"고압설비실"}

# 관리할 것
# 1. 현재 안에 있는 사람 (입장하면 넣고, 퇴장하면 뺀다) -> 집합
worker_here = set()
for e in access_log:
    time, name, action, zone = e
    if action == "입장":
        worker_here.add(name)
    elif action == "퇴장" and name in worker_here:
        worker_here.remove(name)
print(f"현재 안: {sorted(worker_here)}\n")

# 2. 사람별 이동 경로 [(시간, 구역), ...] -> 딕셔너리 of 리스트
worker_moves = {}
for e in access_log:
    time, name, action, zone = e
    if name not in worker_moves:
        worker_moves[name] = []
    worker_moves[name].append((time, zone))

for name, route in sorted(worker_moves.items()):
    print(f"{name}: {' -> '.join([z for t, z in route])}")
print()

# 3. 구역별 방문자 -> 딕셔너리 of 리스트
zone_visitors = {}

for e in access_log:
    time, name, action, zone = e

    if zone not in zone_visitors:
        zone_visitors[zone] = set()

    zone_visitors[zone].add(name)

for zone, visitors in sorted(zone_visitors.items()):
    print(f"{zone}: {sorted(visitors)}")
print()

# 4. 위험구역 방문자 
danger_visitors = set()
for zone, visitors in zone_visitors.items():
    if zone in danger_zones:
        danger_visitors.update(visitors)
print(f"위험 구역 방문자: {sorted(danger_visitors)}\n")

# 5. 지금 확인할 사람
check_workers = sorted(worker_here & danger_visitors)
print(f"지금 확인할 사람: {check_workers}")
