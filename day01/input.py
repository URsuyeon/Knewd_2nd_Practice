# 1. 결과는 항상 문자열
name = input("이름: ")
age_text = input("나이: ")
print(type(age_text)) # <class 'str'>

# 2. 즉시 형변환
age = int(input("나이: "))
print(type(age)) # <class 'int'>

# 3. 여러 입력 받기
worker_name = input("작업자 이름: ")
worker_age = int(input("나이: "))
print(f"{worker_name} ({worker_age}세)")