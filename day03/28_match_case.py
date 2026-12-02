# 28_match_case.py
# 목표: match-case로 이벤트 종류·등급·구역 분기를 작성한다

event = input("감지 이벤트: ").strip()
zone = input("감지 구역: ").strip()

match event:
    case "안전모 미착용":
        action, grade = "안전모 착용 권고", "중"
    case "화재 감지" | "가스 누출":
        action, grade = "작업 중지 및 대피", "상"
    case "제한구역 침입":
        action, grade = "즉시 퇴거", "상"
    case "위험구역 접근":
        action, grade = "안전거리 확보", "중"
    case "정상":
        action, grade = "정상 모니터링", "하"
    case _:
        action, grade = "관리자 확인 필요", "미정"

match grade:
    case "상": icon = "🟥"
    case "중": icon = "🟨"
    case "하": icon = "🟩"
    case _: icon = "⬜"

match zone:
    case "작업장": manager = "현장 관리자"
    case "출입구" | "제한구역": manager = "경비팀"
    case _: manager = "통합 관리자"

print(f"{icon} [{zone}] {event}")
print(f"위험 등급: {grade}")
print(f"대응 조치: {action}")
print(f"담당자: {manager}")