# 12_comp.py
# [표현식 for 항목 in 리스트 if 조건] - 반복문을 한 줄로 압축

scores = [78, 85, 65, 92, 70]

# 기본
doubled = [s * 2 for s in scores]

# 조건 추가
high = [s for s in scores if s >= 70]

# 표현식 + 조건 + 문자열
bonus = [s + 5 for s in scores if s >= 70]
ids = [f"W{i:03d}" for i in range(1, 6)]