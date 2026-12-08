# 03_worker_info_update.py
# 목표: 작업자 정보를 업데이트하고 만료된 정보를 안전하게 삭제한다.

worker = {"id": "W2026045", "name": "김안전", "score": 78, "temp_pass": "T-0412"}
print(worker)

# 1. 없는 키 "team"에 "안전팀"을 넣어 추가, 점수는 85로 수정
worker["team"] = "안전팀"
worker["score"] = 85

print(worker)

# 2. update로 grade "A", zone "B구역"을 한 번에 넣기
worker.update({"grade": "A", "zone": "B구역"})

print(worker)

# 3. 만료된 "team_pass"를 pop으로 지우면서 값을 받아 "만료 처리: O"
token = worker.pop("temp_pass")
print(f"만료 처리: {token}")
print(worker)