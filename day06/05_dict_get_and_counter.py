# 05_dict_get_and_counter.py
# 목표: get 메서드의 기본값으로 안전하고 간결한 접근 코드를 만든다

worker = {"name": "김안전", "score": 78}

# 1. 없는 키 "phone"은 get으로 "미등록"이 나오게
print(f"연락처: {worker.get('phone', '미등록')}")
print(f"점수: {worker.get('score', 0)}")

# 2. 카메라 이벤트 목록을 돌며 카메라 별 건수를 센다 (카운트 패턴)
events = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM01"]
counts = {}

for event in events:
    counts[event] = counts.get(event, 0) + 1
print(counts)

# 3. (이름, 점수) 기록으로 이름별 합계와 횜수를 따로 모아
# "김안전 평균 O" 출력 (소수점 첫째 자리)
records = [("김안전", 78), ("이작업", 92), ("김안전", 84)]
total, cnt = {}, {}

for name, s in records:
    total[name] = total.get(name, 0) + s
    cnt[name] = cnt.get(name, 0) + 1
print(f"김안전 평균: {total['김안전'] / cnt['김안전']:.1f}")
