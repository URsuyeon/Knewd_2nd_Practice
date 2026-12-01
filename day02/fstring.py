name = "김안전"
score = 75

# 방법 1: + 연산자 (str 변환 필요)
msg1 = "이름: " + name + ", 점수: " + str(score)

# 방법 2: f-string (권장)
msg3 = f"이름: {name}, 점수: {score}"

# 형식 지정자 - 소수점 자릿수
average = 72.456
print(f"평균: {average:.2f}") # 72.46