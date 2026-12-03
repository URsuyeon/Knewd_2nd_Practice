# 12_accumulate.py
# 반복 전에 total = 0 으로 준비하고, 반복 안에서 total += s 로 쌓는다

scores = [78, 65, 92, 45, 70]
total = 0 # 1. 반복 전에 0으로 준비
count = 0

for s in scores:
    total += s # 2. 반복마다 더하기
    if s >= 70:
        count += 1 # 조건 맞을 때만 세기
        
print(f"합계 {total}, 70점 이상 {count}명") # 3. 끝나고 출력
print(f"평균 {total / len(scores):.1f}")