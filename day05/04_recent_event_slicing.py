# 04_recent_event_slicing.py
# 목표: 슬라이싱으로 다양한 범위의 부분 리스트를 추출한다

events = ["09:05 CAM01 정상", "09:18 CAM03 위험",
          "09:25 CAM02 정상", "09:30 CAM01 PPE미착용",
          "09:45 CAM04 정상", "10:00 CAM02 위험구역"]

# 조건
# 1. 이벤트 6건 중 처음 3건을 first_3에
first_3 = events[:3]
print(f"처음 3건: {first_3}")

# 2. 마지막 5건을 recent_5에 (뒤에서 부터 세는 번호 사용)
recent_5 = events[-5:]
print(f"마지막 5건: {recent_5}")

# 3. 최근 것 부터 거꾸로 정렬된 목록을 reverse_e에
reverse_e = events[::-1]
print(f"최근 것 부터 거꾸로: {reverse_e}")

# 4. 최근 5건은 한 줄에 하나씩, 가장 최근 이벤트는 따로 출력
print("최근 5건:")
for e in recent_5:
    print(f" - {e}")
print(f"가장 최근 이벤트: {recent_5[-1]}")

events.reverse()
print(f"최근 것 부터 거꾸로: {events}")
