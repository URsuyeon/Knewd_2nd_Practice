# 01_dict.py
# 중괄호 {} 에 키:값 쌍을 쉼표로 나열, 딕셔너리 [키]로 값 접근

# 생성
worker = {"name": "김안전", "score": 78, "grade": "B"}
empty = {} # dict()도 가능

# 접근
print(worker["name"]) # 김안전
# print(worker["age"]) # KeyError!

# 키는 불변(문자열·숫자·튜플)만 가능
d = {(0, 0): "원점"} # 튜플 키 OK
