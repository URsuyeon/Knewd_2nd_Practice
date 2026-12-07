# 20_tuple_unpacking.py
# 목표: 여러 값을 한 번에 받고, (이름, 점수) 튜플 리스트를 언패킹으로 순회한다

scores = [78, 85, 65, 92]
print(f"점수: {scores}")

# 1. 점수 리스트의 최저·최고를 한 줄로 두 변수에 받는다
min, max = min(scores), max(scores)
print(f"최저: {min}, 최고: {max}\n")

# 2. a, b 두 값을 한 줄로 서로 바꾼다
a, b = "CAM01", "CAM02"
print(f"변경 전 - a: {a}, b: {b}")
a, b = b, a
print(f"변경 후 - a: {a}, b: {b}\n")

# 3. (이름, 점수) 튜플 리스트를 for에서 바로 두 변수로 풀어 "이름: 점수"
worker_data = [("김안전", 78), ("이작업", 85)]
for name, score in worker_data:
    print(f"{name}: {score}")

print()

# 4. 꼭짓점 좌표를 for x, y 로 풀어 "(x, y)" 출력
corners = [(100, 100), (300, 100), (300, 250), (100, 250)]
for x, y in corners:
    print(f"({x}, {y})")