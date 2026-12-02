# 30_access_full_judge.py
# 목표: 오늘 배운 모든 조건문 패턴을 종합한 출입 판정 시스템

allowed = ["김안전", "이작업", "박관리"]

name = input("이름: ").strip()
hour = int(input("시각(0~23): "))
has_id_card = input("출입증? (y/n): ").strip().lower() == "y"
helmet = input("안전모? (y/n): ").strip().lower() == "y"
vest = input("안전조끼? (y/n): ").strip().lower() == "y"
risk_score = int(input("위험 점수(0~100): "))

if not (0 <= hour <= 23 and 0 <= risk_score <= 100):
    print("입력 범위 오류: 0~23시간, 0~100점")
    exit()

denial = ""

if name not in allowed:
    denial += "미등록 / "
if not (6 <= hour < 22): 
    denial += "야간 금지 / "
if not has_id_card: 
    denial += "출입증 없음 / "
if not (helmet and vest): 
    denial += "PPE 미착용 / "
if risk_score >= 80: 
    denial += "고위험 / "

print(f"🟥 거부: {denial[:-3]}" if denial else "🟩 출입 허가")

