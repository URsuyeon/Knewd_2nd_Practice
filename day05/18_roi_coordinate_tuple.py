# 18_roi_coordinate_tuple.py
# 목표: ROI 4 꼭짓점을 (x, y) 튜플로 정의하고 다룬다

# 1. ROI 네 꼭짓점을 (x, y) 튜플로 만든다 (왼쪽 위는 (100, 100)) 
top_left = (100, 100)
top_right = (300, 100)
bottom_left = (100, 250)
bottom_right = (300, 250)

# 2. 폭 = 오른쪽 위 x - 왼쪽 위 x, 높이 = 왼쪽 아래 y - 왼쪽 위 y
width = top_right[0] - top_left[0]
height = bottom_left[1] - top_left[1]
print(f"폭: {width}, 높이: {height}\n")

# 3. 꼭짓점 4개를 리스트로 묶어 하나씩 출력
corners = [top_left, top_right, bottom_right, bottom_left]
for c in corners:
    print(c)

print()

# 4. 튜플은 고칠 수 없으니 왼쪽 위를 (0, 100)으로 새로 만든다
top_left = (0, 100)
print(f"왼쪽 위: {top_left}")
