# 17_worker_access_zip.py
# 목표: zip으로 두 개 이상 리스트를 동시 순회한다

workers = ["김안전", "이작업", "박관리"]
times = ["09:00", "09:15", "09:30"]
ppe = [True, False, True]

# 1. workers 와 times를 zip으로 짝지어 "시간 이름 입장" 출력
for name, time in zip(workers, times):
    print(f"{time} {name} 입장")
print()

# 2. 세 명단(workers, times, ppe)를 zip 으로 묶어 
# PPE 착용이면 ✓, 아니면 ✕ 를 앞에 붙여 출력
for name, time, ppe in zip(workers, times, ppe):
    if ppe:
        print(f"✓ {time} {name} 입장")
    else:
        print(f"✕ {time} {name} 입장")
print()

# 3. enumerate와 zip을 함께 써서 "1. 이름 시간" 형식으로 출력
for i, (name, time) in enumerate(zip(workers, times), 1):
    print(f"{i}. {name} {time}")