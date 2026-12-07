# 22_danger_zone_worker_check.py
# 목표: 튜플 좌표와 리스트 명단으로 위험구역 안 인원을 판정해 관제 노트에 저장한다
# 문제 - 문제 작업자 위치 명단을 돌며 위험구역 안에 있는 사람을 찾고, 구역 안 인원을 요약하라.

# 데이터 
zone = ((100, 100), (300, 100), (300, 250), (100, 250))
positions = [("김안전", 180, 200), ("이작업", 350, 120), ("박관리", 120, 240)]

# 1. 새 작업자 ("정안전", 250, 90)을 명단에 추가
positions.append(("정안전", 250, 90))
print(f"명단: {positions}\n")

# 2. 왼쪽 위 zone[0], 오른쪽 아래 zone[2]를 x1, y1 / x2, y2로 풀기
x1, y1 = zone[0]
x2, y2 = zone[2]
print(f"x1: {x1}, y1: {y1}, x2: {x2}, y2: {y2}\n")

# 3. 작업자마다 x가 x1~x2, y가 y1~y2 사이면 구역 안
# 안: "⚠ 이름 (x, y) 위험구역 안" / 밖: " 이름 (x, y) 구역 밖"
in_zone = []

for name, x, y in positions:
    if x1 <= x <= x2 and y1 <= y <= y2:
        print(f"⚠ {name} ({x}, {y}) 위험구역 안")
        in_zone.append(name)
    else:
        print(f"  {name} ({x}, {y}) 구역 밖")

# 4. 마지막에 "구역 안 ○명: [이름들]" (이름은 가나다순)
in_zone.sort()
print(f"\n구역 안 {len(in_zone)}명: {in_zone}")