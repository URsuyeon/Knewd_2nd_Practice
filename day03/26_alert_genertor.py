# 26_alert_genertor.py
# 목표: 위험 점수에 따라 5단계 메시지·색상·조치를 분기한다

score = int(input("위험 점수(0-100): "))

if not (0 <= score <= 100):
    print(" 0~100 사이로 입력하세요.")
    exit()

else:
    if score >= 90: grade, icon = "매우위험", "🟥"
    elif score >= 70: grade, icon = "위험", "🟧"
    elif score >= 50: grade, icon = "경고", "🟨"
    elif score >= 30: grade, icon = "주의", "🟦"
    else: grade, icon = "정상", "🟩"

    print(f"{icon} {grade} ({score}점)")