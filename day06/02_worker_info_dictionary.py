# 02_worker_info_dictionary.py
# 목표: 작업자 정보를 딕셔너리로 정의하고 다양한 방식으로 접근한다.

# 1. 작업자 한명을 딕셔너리로: id, name, team, score
worker = {"id": "W2026045", "name": "김안전", "team": "안전팀", "score": 78}

# 2. 키로 꺼내 "ID: OOO, 이름: O" / "팀: O, 점수: O" 출력
print(f"ID: {worker['id']}, 이름: {worker['name']}")
print(f"팀: {worker['team']}, 점수: {worker['score']}")

# 3. 키 "ppe"에 리스트 ["helmet", "vest"]를 넣고 "보호구 O개: [...]" 출력
worker["ppe"] = ["helmet", "vest"]
print(f"보호구 {len(worker['ppe'])}개: {worker['ppe']}")

# 4. 튜블 {200, 300}을 키로 써서 위험도 "높음"을 꺼낸다
danger_zone = {(50, 100): "중간", (200, 300): "높음"}
print(f"위험도: {danger_zone[(200,300)]}")
