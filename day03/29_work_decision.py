# 29_work_decision.py
# 목표: 시간대·PPE·점수를 고려한 다단계 분기 판정 시스템

hour = int(input("시각(0~23): "))
helmet = input("안전모? (y/n): ").strip().lower() == "y"
vest = input("안전조끼? (y/n): ").strip().lower() == "y"
risk = int(input("위험 점수(0~100): "))

if 9 <= hour < 18: 
    factor = 1.0
elif 6 <= hour < 22: 
    factor = 1.2
else: 
    factor = 1.5

adjusted = risk * factor

if not (helmet and vest):
    print("🟥 거부: PPE 미착용")
elif adjusted >= 80:
    print(f"🟥 거부: 위험 점수 초과 ({adjusted:.0f}점)")
elif adjusted >= 50:
    print(f"🟨 조건부 허가: 관리자 승인 필요 ({adjusted:.0f}점)")
else:
    print(f"🟩 허가 ({adjusted:.0f}점)")

