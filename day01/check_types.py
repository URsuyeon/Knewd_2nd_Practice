# check_types.py
print(type(75))     # int
print(type(75.0))   # float
print(type("75"))   # str

# 연산 결과의 자료형
print(type(10 + 5.0))   # float (자동 승격)
print(type(10 / 5))     # float (나눗셈은 float)
print(type(10 // 5))    # int (정수 나눗셈)