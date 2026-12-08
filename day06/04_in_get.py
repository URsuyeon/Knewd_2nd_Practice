# 04_in_get.py
# 키 in 딕셔너리로 존재 확인, 딕셔너리.get(키, 기본값)으로 안전 접근

worker = {"name": "김안전", "score": 78}

# in - 키 검사 / 값 검사
print("name" in worker) # True
print(78 in worker.values()) # True

# get - 없어도 에러 X
print(worker.get("age", 0)) # 0 (기본값)

# 카운터 패턴 (한 줄)
counts = {"cam1": 10, "cam2": 5}
counts["cam1"] = counts.get("cam1", 0) + 1
print(counts)