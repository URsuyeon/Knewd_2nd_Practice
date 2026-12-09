# 04_risk_score_calculation_function.py
# 목표: 매개변수 3개를 받아 위험 점수를 계산하고 출력한다

# 1. caic_risk(base, violation, factor)
#  (기본 점수 + 위반점수*10) * 가중치 출력

def caic_risk(base, violation, factor):
    return (base + violation * 10) * factor

print(f"최종 위험 점수: {caic_risk(20, 2, 1.5)}점")
print()

# 2. caic_risk_detail(...): 계산 과정을 4줄로 출력
# 기본 점수: 20 / PPE 위반: 2건 x 10점 / 
# 가중 점 점수: 20+20 = 40 / 최종 위험 점수: 40 x 1.5 = 60.0

def calc_risk_detail(base, violation, factor):
    penalty = violation * 10
    score = base + penalty
    final = score * factor

    print(f"기본 점수: {base}")
    print(f"PPE 위반: {violation}건 x 10점 = {penalty}")
    print(f"가중 전 점수: {base} + {penalty} = {score}")
    print(f"최종 위험 점수: {score} x {factor} = {final}")
    
calc_risk_detail(20, 2, 1.5)
print()

# 3. ppe_penaity(helmet, vest, mask) : 
# 미착용(False)마다 헬멧 30, 조끼 20, 마스크 10을 더해서 출력

def ppe_penaity(helmet, vest, mask):
    return (not helmet) * 30 + (not vest) * 20 + (not mask) * 10

print(f"PPE 위반 점수: {ppe_penaity(False, True, True)}점")
print()