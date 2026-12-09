# 24_pure_function_refactoring.py
# 목표: 전역 변수를 바꾸는 함수를, 값을 받고 돌려주는 순수 함수로 고친다
# 문제 - 전역 변수를 바꾸는 add_event_old를 순수 함수로 다시 만들어라.
# 출력 - 이벤트 4건, 합계 284, 평균 71.0 / 빈 기록 평균: 0

# 데이터 before: 전역 변수를 바꾸는 함수
total_score = 0
event_count = 0
def add_event_old(score):
    global total_score, event_count
    total_score += score
    event_count += 1

scores = [45, 82, 67, 90]

# 만들 함수
# 1. add_event(score, total, count) → (새 합계, 새 건수)
def add_event(score, total, count):
    return total + score, count + 1

# 2. average(total, count) → 평균, 건수가 0이면 0
def average(total, count):
    return total / count if count > 0 else 0

# 3. show_status(total, count) → 출력만 담당
# 출력 - 이벤트 4건, 합계 284, 평균 71.0 / 빈 기록 평균: 0
def show_status(total, count):
    print(f"이벤트 {count}건, 합계 {total}, 평균 {average(total, count)}")


total, count = 0, 0

for score in scores:
    total, count = add_event(score, total, count)

show_status(total, count)
print(f"빈 기록 평균: {average(0, 0)}")