# 11_if_elif.py

score = 55

if score >= 70:
    print("위험")
elif score >= 50:
    print("주의")
elif score >= 30:
    print("관찰")
else:
    print("정상")
    
# 위에서 아래로 검사, 첫 True만 실행