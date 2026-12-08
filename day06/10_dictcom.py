# 10_dictcom.py
# {키: 값 for 항목 in 원본 if 조건} - 새 딕셔너리를 한줄에

# zip + 컴프리헨션
names = ["김안전", "이작업"]
scores = [78, 85]
result = {n: s for n, s in zip(names, scores)}

# 변환 / 필터링 / 뒤집기
boosted = {n: s + 5 for n, s in result.items()}
high = {n: s for n, s in result.items() if s >= 70}
flipped = {v: k for k, v in result.items()}