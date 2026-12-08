# 07_worker_dict_iteration.py
# 목표: 다양한 반복문 패턴으로 딕셔너리 데이터를 처리한다

workers = {
    "W001": {"name": "김안전", "score": 78},
    "W002": {"name": "이작업", "score": 92},
    "W003": {"name": "박관리", "score": 85},
}
print(workers)

# 1. 작업자 ID -> {name, score} 중첩 딕셔너리를 items()로 돌며
# "Woo1 김안전: 78점" 형식으로 출력
for wid, worker in workers.items():
    print(f"{wid} {worker['name']}: {worker['score']}점")

# 2. 80점 이상만 "우수: 이름" 출력
for wid, worker in workers.items():
    if worker['score'] >= 80:
        print(f"우수: {worker['name']}")
        
# 3. 점수만 모은 리스트로 평균을 소수점 첫째 자리까지
scores = [worker['score'] for worker in workers.values()]
print(f"평균: {sum(scores) / len(scores):.1f}점")
