# safety_score_calculator.py

# 1. 점수 변수 준비 - 5개 항목 변수 선언
ppe_score = 100
education_score = 85
equipment_score = 90
environment_score = 75
procedure_score = 95

# 2. 종합 점수 계산
# 합계
total_score = ppe_score + education_score + equipment_score + environment_score + procedure_score

# 평균
average_score = total_score / 5

# 백분율
percentage_score = (total_score / 500) * 100

# 3. 가중치 적용
# PPE 1.5배
weighted_ppe_score = ppe_score * 1.5

# 교육 1.2배
weighted_education_score = education_score * 1.2

# 가중치 적용 종합 점수
weighted_total_score = weighted_ppe_score + weighted_education_score + equipment_score + environment_score + procedure_score

# 가중치 적용 평균
weighted_average_score = weighted_total_score / 5.7

# 4. 위반 감점
# 위반 횟수 * 감점액
violation_penalty = 10
violation_count = 3
violation_score = violation_penalty * violation_count

# 최종 안전 점수
final_score = weighted_total_score - violation_score

# 최종 안전 점수 백분율
final_percentage_score = (final_score / 570) * 100

# 5. 결과 출력
print(f'PPE 점수: {ppe_score}')
print(f'교육 점수: {education_score}')
print(f'장비 점수: {equipment_score}')
print(f'환경 점수: {environment_score}')
print(f'절차 점수: {procedure_score}')

print(f'\n합계: {total_score}')
print(f'평균: {average_score:.2f}')
print(f'백분율: {percentage_score:.2f}%')

print(f'\nPPE 가중치 점수: {weighted_ppe_score}')
print(f'교육 가중치 점수: {weighted_education_score}')

print(f'\n위반 횟수: {violation_count}회')
print(f'위반 감점: {violation_score}점')
print(f'최종 안전 점수: {final_score} / 570점')
print(f'최종 백분율: {final_percentage_score:.2f}%')