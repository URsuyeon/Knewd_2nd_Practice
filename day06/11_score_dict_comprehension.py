# 11_score_dict_comprehension.py
# 목표: 딕셔너리 컴프리헨션으로 변환·필터링·뒤집기를 익힌다

names = ["김안전", "이작업", "박관리", "정안전"]
scores = [78, 85, 65, 92]

# 1. 이름 리스트와 점수 리스트를 zip으로 묶어 {이름: 정수}
name_score = {n: s for n, s in zip(names, scores)}
print(name_score)

# 2. 모든 점수에 +5 힌 세 딕셔너리
plus_score = {n: s + 5 for n, s in name_score.items()}
print(plus_score)

# 3. 80점 이상만 남긴 딕셔너리
high_score = {n: s for n, s in name_score.items() if s >= 80}
print(high_score)

# 4. 키와 값을 뒤집어 {점수: 이름}을 만들고 92점인 사람 출력
score_name = {v: k for k, v in name_score.items()}
print(score_name)
print(score_name[92])

