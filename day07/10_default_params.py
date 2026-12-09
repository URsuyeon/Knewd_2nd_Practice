# 10_default_params.py
# 매개변수=값으로 기본값을 주면 호출할 때 그 인수를 생략할 수 있다

def is_dangerous(score, limit=70): # limit을 안 주면 70
    return score >= limit

print(is_dangerous(75)) # True (기준 70)
print(is_dangerous(75, 80)) # False (기준 80)

# 기본값 있는 매개변수는 뒤에 : def f(limit=70, score) 는 에러