# 18_loop_debug.py
# 목표: 의도와 다르게 동작하는 반복문 코드를 디버깅으로 분석·수정한다

# 버그 1: 평균 계산
scores = [78, 65, 92, 45, 70]
total = 0
for s in scores:
    total = s # 버그! = 여야 함

# 버그 2: 무한 루프
i = 10
while i > 0:
    i -= 1 # 버그! -= 여야 함