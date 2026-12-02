# 22_ternary.py

score = int(input("점수: "))
has_helmet = True

# 단순 변환
status = "위험" if score >= 70 else "정상"
print(f"상태: {status}")

# f-string 안에서
print(f"헬멧: {'✓' if has_helmet else '✗'}")