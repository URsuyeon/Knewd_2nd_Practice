# 09_safe_danger_classifier.py

score = int(input("위험 점수: "))

if score >= 70:
    status = "위험"
    action = "즉시 조치 필요"
else:
    status = "안전"
    action = "정상 작동 중"
    
print(f"[{status}] 점수 {score} - {action}")