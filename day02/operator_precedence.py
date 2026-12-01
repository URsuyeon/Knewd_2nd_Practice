# operator_precedence.py
# 함정 1. 평균 계산 s1+s2+s3/3 ≠ (s1+s2+s3)/3
from turtle import Turtle


s1 = 3
s2 = 9
s3 = 12
print(f"s1+s2+s3/3 = {(s1+s2+s3/3)}")
print(f"(s1+s2+s3)/3 = {(s1+s2+s3)/3}")

# 함정 2. 비교 + 논리 - not 위치에 따라 결과 차이
bule = False
green = True
print(f"\nbule - {bule}, green - {green}")
print(f"not bule and green = {not bule and green}")
print(f"not (bule and green) = {not (bule and green)}")

# 함정 3. 거듭제곱과 음수 - -2**4=-16, (-2)**4=16
print(f"\n-2**4 = {-2**4}")
print(f"(-2)**4 = {(-2)**4}")