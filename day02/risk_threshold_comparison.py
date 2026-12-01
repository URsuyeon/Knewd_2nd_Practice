# risk_threshold_comparison.py
# 1. 임계값 설정
DANGER=70 
WARN=50
SAFE=30

# 2. 단일 점수 비교 - bool 변수 생성
score = 20

is_danger = score >= DANGER
is_warning = score >= WARN
is_safe = score <= SAFE

print(f'점수: {score}')
print(f'위험 인가? - {is_danger}')
print(f'경고 인가? - {is_warning}')
print(f'안전 인가? - {is_safe}')

# 3. 작업자 3명 비교 
worker1 = 85
worker2 = 55
worker3 = 25
print(f"\n작업자1: {worker1}, 작업자2: {worker2}, 작업자3: {worker3}")
print(f"작업자1 == 작업자2 : {worker1 == worker2}")
print(f"작업자2 != 작업자3 : {worker2 != worker3}")
print(f"작업자1 > 작업자3 : {worker1 > worker3}")
print(f"작업자2 < 작업자3 : {worker2 < worker3}")
print(f"작업자1 >= 작업자2 : {worker1 >= worker2}")
print(f"작업자1 <= 작업자3 : {worker1 <= worker3}")

# 4. 연계 비교 
is_valid_score = 0 <= score <= 100

print(f"\n점수: {score}")
print(f"유효한 점수 범위(0~100): {is_valid_score}")

