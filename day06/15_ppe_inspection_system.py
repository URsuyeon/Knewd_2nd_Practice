# 15_ppe_inspection_system.py
# 목표: 필수 보호구를 집합으로 두고 작업자별·팀별·종류별 미착용을 집계한다
# 문제 - 작업자 4명의 착용 보호구를 필수 보호구와 비교해 점검 결과를 집계하라.
 
# 출력 예시
# ✗ 이작업: ['Shoes', 'vest'] 미착용
# 위험 작업자: ['이작업', '정안전]

# 데이터
REQUIRED = {"helmet", "vest", "shoes"}
workers = {
    "W001": {"name": "김안전", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
    "W002": {"name": "이작업", "team": "B팀", "ppe": {"helmet"}},
    "W003": {"name": "박관리", "team": "A팀", "ppe": {"helmet", "vest"}},
    "W004": {"name": "정안전", "team": "B팀", "ppe": set()},
}

# 1. 작업자 마다 완전 착용 "✓ 이름: 완전 착용" / 아니면 "✗ 이름: [빠진 것] 미착용"
for worker in workers:
    not_wearing = REQUIRED - workers[worker]["ppe"]
    if not_wearing:
        print(f"✗ {workers[worker]['name']}: {sorted(not_wearing)} 미착용")
    else:
        print(f"✓ {workers[worker]['name']}: 완전 착용")
        
# 2. "팀별 미착용: {팀: 인원}" 출력: {'A팀': 1, 'B팀': 2}
team_not_wearing = {}

for worker in workers:
    team = workers[worker]["team"]
    not_wearing = REQUIRED - workers[worker]["ppe"]

    if not_wearing:
        team_not_wearing[team] = team_not_wearing.get(team, 0) + 1
print(f"팀별 미착용: {dict(sorted(team_not_wearing.items()))}")

# 3. "종류별 부족: {보호구: 빠진 사람 수}"
ppe_not_wearing = {}

for worker in workers:
    ppe = REQUIRED - workers[worker]["ppe"]
    for item in ppe:
        ppe_not_wearing[item] = ppe_not_wearing.get(item, 0) + 1
print(f"종류별 부족: {dict(sorted(ppe_not_wearing.items()))}")

# 4. 2개 이상 빠진 사람 "위험 작업자: [...]"
danger_workers = []

for worker in workers:
    not_wearing = REQUIRED - workers[worker]["ppe"]
    if len(not_wearing) >= 2:
        danger_workers.append(workers[worker]["name"])
print(f"위험 작업자: {danger_workers}")

