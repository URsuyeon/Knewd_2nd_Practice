# work_eligibility_checker.py
# 1. 작업자 상태 입력 - PPE 3종, 점수, 시각 입력
has_safety_helmet = True
has_safety_vest = True
has_safety_shoes = True
risk_score = 25
current_hour = 10
MAX_RISK_SCORE = 30
WORK_START_HOUR = 9
WORK_END_HOUR = 18

print()

# 2. 단계별 조건 평가 - all_ppe, any_off. 정힙 판단
def check_work():
    all_ppe = has_safety_helmet and has_safety_vest and has_safety_shoes
    any_off = not has_safety_helmet or not has_safety_vest or not has_safety_shoes
    is_safe_score = risk_score < MAX_RISK_SCORE
    is_work_hour = WORK_START_HOUR <= current_hour and WORK_END_HOUR >= current_hour

    print(f"안전모 착용했는가? - {has_safety_helmet}") 
    print(f"안전쪼끼 착용했는가? - {has_safety_vest}") 
    print(f"안전화 착용했는가? - {has_safety_shoes}")
    print(f"모두 착용했는가? - {all_ppe}")
    print(f"일부 마착용했는가? - {any_off}")
    print(f"위험 점수: {risk_score}")
    print(f"위험 점수가 30 미만인가? - {is_safe_score}") 
    print(f"현재 시간: {current_hour}")
    print(f"작업 시간인가? - {is_work_hour}")

# 3. 시나리오 3개 테스트 - 모두OK / 일부 미착용 / 시간외
# 모두 ok
has_safety_helmet = True
has_safety_vest = True
has_safety_shoes = True
risk_score = 25
current_hour = 10

print("시나리오 1")
check_work()

# 일부 미착용
has_safety_helmet = True
has_safety_vest = False
has_safety_shoes = True
risk_score = 35
current_hour = 10

print(f"\n시나리오 2")
check_work()

# 시간외
has_safety_helmet = True
has_safety_vest = False
has_safety_shoes = True
risk_score = 25
current_hour = 20

print(f"\n시나리오 3")
check_work()
