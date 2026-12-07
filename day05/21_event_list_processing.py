# 21_event_list_processing.py
# 목표: 오늘 배운 리스트 메서드로 이벤트 추가·정렬·검색·삭제·통계를 한 흐름으로 처리한다
# 문제 - 이벤트 목록에 새 이벤트를 넣고, 시간 순으로 정리한 뒤 검색·삭제·통계를 차례로 출력하라.

# 데이터 events = ["09:15 CAM03 위험", "09:00 CAM01 정상"]
events = ["09:15 CAM03 위험", "09:00 CAM01 정상"]

# 처리 순서
# 1. "10:15 CAM02 정상", "09:40 CAM01 위험"을 끝에 추가
events.append("10:15 CAM02 정상")
events.append("09:40 CAM01 위험")
print(f"이벤트 목록: {events}\n")

# 2. 시간 순으로 정렬해 "시간 순: [...]" 출력
events.sort()
print(f"시간 순: {events}\n")

# 3. "위험"이 들어간 것만 골라 "위험: [...]" 출력
danger = [e for e in events if "위험" in e]
print(f"위험: {danger}\n")

# 4. "정상"이 들어간 것을 빼고 "정상 제외: [...]" 출력
normal = [e for e in events if "정상" not in e]
print(f"정상 제외: {normal}\n")

# 5. "남은 ○건 중 CAM01 ○건" 출력
cam01 = [e for e in events if "CAM01" in e]
print(f"남은 {len(events)}건 중 CAM01 {len(cam01)}건")
