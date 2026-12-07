# 07_event_queue_managment.py
# 목표: append로 누적, pop으로 처리하는 큐를 시뮬레이션한다

# 조건
# 1. 빈 큐에 이벤트 2건을 끝에 차례로 추가
queue = []
queue.append("09:05 CAM01 정상")
queue.append("09:15 CAM03 위험")

# 2. "[긴급] 화제감지"는 맨 앞 (0번)에 끼워 넣기
queue.insert(0, "[긴급] 화제감지")

# 3. 다른 카메라 이벤트 2건 묶음을 한번에 이어 붙이기
queue.extend(["09:40 CAM05 정상", "09:42 CAM06 정상"])

# 4. "대기 O건: [...]" 출력
print(f"대기 {len(queue)}건: {queue}")

# 5. 맨 앞 이벤트를 꺼내 "처리: O" 출력 후, "남은 O건"
first = queue.pop(0)
print(f"처리: {first}")
print(f"남은 {len(queue)}건")

