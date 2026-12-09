# 01_function_basic.py
# def 이름(매게변수): 다음 줄 부터 들여쓴 코드가 분몬, 이름(값)으로 호출

# def 이름(매개변수): → 들여쓴 줄이 함수 본문
def greet(name):
    print(f"{name}님, 안전 점검을 시작합니다")

greet("김안전") # 호출 : 이름 + 괄호
greet("이작업")

def add(a, b):
    return a + b # 결과를 돌려준다
    
total = add(30, 45)
print(total) # 75