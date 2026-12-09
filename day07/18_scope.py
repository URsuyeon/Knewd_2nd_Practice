# 18_scope.py
# 함수 안에서 만든 변수는 안에서만 쓰고, 밖의 변수는 안에서 읽을 수만 있다

THRESHOLD = 70 # 전역 변수 (상수는 대문자)

def check(score):
    result = score >= THRESHOLD # 전역 변수는 읽을 수 있다
    return result # result는 지역 변수
    
print(check(80)) # True
# print(result) # 함수 밖에서는 NameError