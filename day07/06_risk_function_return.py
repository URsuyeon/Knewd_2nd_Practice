# 06_risk_function_return.py
# 목표: 숫자·문자열·True/False를 반환하고, 결과를 다른 함수에 넘긴다

# 1. add_risk(base, vilation): 기본 + 위반 x 10을 돌려준다
def add_risk(base, vilation):
    return base + vilation * 10

# 2. get_grade(score): 90점 이상 매우 위험 / 70점 이상 위험 / 
# 50점 이상 주의 / 30점 이상 관심 / 나머지 정상
def get_grade(score):
    if score >= 90:
        return "매우 위험"
    elif score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    elif score >= 30:
        return "관심"
    return "정상"

# 3. is_dangerous(score): 70점 이상이면 True
def is_dangerous(score):
    return score >= 70

# 4. add_risk(40, 3)의 결과를 get_grade 에 넘겨 "점수 70 -> 위험, 위험? True" 출력
result = add_risk(40, 3)
print(f"점수 {result} -> {get_grade(result)}, 위험? {is_dangerous(result)}")
print(f"점수 25 -> {get_grade(25)}, 위험? {is_dangerous(25)}")