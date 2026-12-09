# 05_return.py
# return 값은 결과를 부른 자리로 돌려주고, 그 순간 함수를 끝낸다
def get_grade(score):
    if score >= 70:
        return "위험" # return을 만나면 함수가 바로 끝난다
    return "정상"

g = get_grade(85) # 돌려받은 값을 변수에 담는다
print(g) # 위험
print(get_grade(40)) # 정상

def no_return():
    print("출력만 하는 함수")

result = no_return()
print(result) # None : return이 없으면 None
