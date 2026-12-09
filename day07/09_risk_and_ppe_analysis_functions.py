# 09_risk_and_ppe_analysis_functions.py
# 목표: 4일차 반복문 코드를 리스트를 받는 함수로 감싼다

# 1. count_danger(scores, limit) : limit 이상인 점수의 개수를 돌려준다
def count_danger(scores, limit):
    count = 0
    for s in scores:
        if s >= limit:
            count += 1
    return count

# 2. find_missing(names, helmets) : zip으로 짝지어 헬멧 미착용자 이름 리스트를 돌려준다
def find_missing(names, helmets):
    missing = []
    for name, helmet in zip(names, helmets):
        if not helmet:
            missing.append(name)
    return missing
    
# 3. average(scores) : 평균을 돌려준다
def average(scores):
    return sum(scores) / len(scores)

# 4. 같은 함수를 기준 70, 80으로 두 번 부른다

scores = [78, 65, 92, 45, 70]
names = ["김안전", "이작업", "박관리"]
helmets = [True, False, False]

print(f"70점 이상 {count_danger(scores, 70)}명, 80점 이상 {count_danger(scores, 80)}명")
print(f"헬멧 미착용: {find_missing(names, helmets)}")
print(f"평균 {average(scores):.1f}점")