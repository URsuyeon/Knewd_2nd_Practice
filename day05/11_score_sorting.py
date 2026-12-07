# 11_score_sorting.py
# 목표: sort와 sorted로 점수 데이터를 다양한 방식으로 정렬한다

scores = [78, 85, 65, 92, 70, 88, 73]
# 1. sorted로 오름차순 asc, 내림차순 desc를 새로 만든다
asc = sorted(scores)
desc = sorted(scores, reverse=True)

# 2. 원본 scores가 그대로인지 출력해서 확인
print(f"원본: {scores}")
print(f"오름차순: {asc}")
print(f"내림차순: {desc}\n")

# 3. 내림차순에서 상위 3개 top_3를 슬라이싱으로
print(f"상위 3개: {desc[:3]}")
print(f"하위 3개: {desc[-3:]}\n")

# 4. 평균을 소수점 첫째 자리까지 출력
print(f"평균: {sum(scores) / len(scores):.1f}\n")

# 5. 이름 명단은 sort로 원본을 직접 정렬
names = ["정안전", "김안전", "박관리"]
names.sort()
print(f"{names}")
