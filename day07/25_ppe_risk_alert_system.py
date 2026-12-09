# 25_ppe_risk_alert_system.py
# 목표: PPE 점검·점수·등급·알림을 함수 4개로 나눠 작업자 3명을 처리한다
# 문제 - 작업자 3명의 보호구·기본 점수·가중치로 알림 문장을 만들어라.

# 출력 예시)
# [정상] 김안전 @ CAM01 | 20점 | 미착용: 없음
# [매우위험] 이작업 @ CAM03 | 105점 | 미착용: 헬멧, 마스크
# [주의] 박관리 @ CAM02 | 54점 | 미착용: 조끼

# 데이터
workers = [("김안전", "CAM01", True, True, True, 20, 1.0),
           ("이작업", "CAM03", False, True, False, 40, 1.5),
           ("박관리", "CAM02", True, False, True, 30, 1.2)]

# 만들 함수
# 1. check_ppe(helmet, vest, mask) → (미착용 개수, 미착용 이름 리스트)
def check_ppe(helmet, vest, mask):
    missing_list = []

    if not helmet:
        missing_list.append("헬멧")
    if not vest:
        missing_list.append("조끼")
    if not mask:
        missing_list.append("마스크")

    return len(missing_list), missing_list

# 2. calc_risk(base, missing_count, factor=1.0) → (기본 + 미착용 × 15) × 가중치
def calc_risk(base, missing_count, factor=1.0):
    return (base + missing_count * 15) * factor

# 3. get_grade(score) → 90↑ 매우위험 / 70↑ 위험 / 50↑ 주의 / 정상
def get_grade(score):
    if score >= 90:
        return "매우위험"
    elif score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    else:
        return "정상"

# 4. make_alert(name, camera, score, grade, missing) → 알림 문자열 반환
def make_alert(name, camera, score, grade, missing):
    missing_text = ", ".join(missing) if missing else "없음"
    return f"[{grade}] {name} @ {camera} | {score:g}점 | 미착용: {missing_text}"

# 출력
for name, camera, helmet, vest, mask, base, factor in workers:
    missing_count, missing_list = check_ppe(helmet, vest, mask)
    score = calc_risk(base, missing_count, factor)
    grade = get_grade(score)
    alert = make_alert(name, camera, score, grade, missing_list)
    print(alert)
