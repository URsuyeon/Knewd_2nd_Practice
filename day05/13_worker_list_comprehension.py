# 13_worker_list_comprehension.py
# 목표: 컴프리헨션으로 추출·변환·필터링을 모두 구현한다

scores = [78, 85, 65, 92, 70, 60, 95, 55]
# 1. 70점 이상만 고르기: 반복문 버전과 컴프리헨션 버전 결과와 같아야 한다
high_loop = []
for s in scores:
    if s >= 70:
        high_loop.append(s)

high_comp = [s for s in scores if s >= 70]
print(f"원본: {scores}")
print(f"반복문: {high_loop}")
print(f"컴프리헨션: {high_comp}\n")

# 2. 모든 점수에 +5 보너스를 더한 새 리스트
bouns = [s + 5 for s in scores]
print(f"보너스: {bouns}\n")

# 3. 이름 중 "김"으로 시작하는 사람만 고르기 (첫글자 인덱싱)
workers = ["김안전", "박관리", "김작업", "이점검"]
kim = [w for w in workers if w[0] == "김"]
print(f"김씨: {kim}\n")

# 4. 스코어 바꾸기 
# scores 에서 70점이 넘으면 '합격', 미만이면 '불합격'으로 값을 변경
result = [f"합격" if s >= 70 else "불합격" for s in scores]
print(f"결과: {result}")

