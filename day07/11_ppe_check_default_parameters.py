# 11_ppe_check_default_parameters.py
# 목표: 자주 쓰는 값을 기본값으로 두어 호출이 짧은 점검 함수를 만든다

# 1. is_dangerous(score, limit=70) : 기준을 안 주면 70
def is_dangerous(score, limit=70):
    return score >= limit

# 2. check_ppe(helmet=True, vest=True, mask=True) : 미착용 보호구 이름 리스트를 돌려준다
def check_ppe(helmet=True, vest=True, mask=True):
    missing = []
    if not helmet:
        missing.append("헬멧")
    if not vest:
        missing.append("조끼")
    if not mask:
        missing.append("마스크")
    return missing

# 3. alert(message, level="주의") : "[안전관제] 주의: 점검 시작"
def alert(message, level="주의"):
    print(f"[안전관제] {level}: {message}")


print(is_dangerous(75), is_dangerous(75, 80))
print(check_ppe(), check_ppe(vest=False))
alert("점검 시작")
alert("화재 감지", "위험")