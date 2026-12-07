# 19_unpack.py
# 튜플의 각 값을 한 번에 여러 변수로 나눠 받는 기능

# 기본 언패킹
point = (10, 20)
x, y = point

# 변수 교환
x, y = y, x

# 반복문 언패킹 : 좌표 리스트 순회
corners = [(100, 100), (300, 100), (300, 250)]
for x, y in corners:
    print(x, y)
    